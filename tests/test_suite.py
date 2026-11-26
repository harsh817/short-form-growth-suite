"""Acceptance tests for packaging and the B2B creative handoff."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from bundle import MANIFEST, build, digest
from check_handoff import main as check_cli, validate

SKILLS = {
    "video-positioning", "video-outlier-research", "video-formats", "video-ideas",
    "video-hooks", "video-scriptwriting", "video-recording", "video-editing",
    "video-publishing", "video-analytics", "video-growth", "video-funnels",
    "video-production-systems",
}


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class SuiteTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.output = Path(self.tmp.name) / "packages"

    def test_selected_skill_runs_in_isolation(self) -> None:
        build(ROOT, self.output, ["video-hooks"])
        self.assertEqual([item.name for item in self.output.iterdir()], ["video-hooks"])
        skill = self.output / "video-hooks"
        result = subprocess.run(
            [sys.executable, str(skill / "scripts/check_handoff.py"),
             str(skill / "examples/b2b-qa.json")],
            cwd=self.tmp.name, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_writing_methods_ship_without_archived_material(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting", "short-form-growth"])
        writer = self.output / "video-scriptwriting" / "references"
        fallback = self.output / "short-form-growth/references/specialists/video-scriptwriting/references"
        for name in ("method.md", "worked-examples.md", "formats.md", "line-editing.md",
                     "quality-checks.md", "editorial-calibration.md",
                     "viewer-psychology.md", "idea-and-angle.md", "story-structures.md",
                     "hook-library.md", "writing-principles.md", "voice-and-style.md",
                     "cta-library.md", "example-scripts.md", "quality-checklist.md",
                     "output-templates.md"):
            with self.subTest(reference=name):
                self.assertEqual((fallback / name).read_bytes(), (writer / name).read_bytes())
        self.assertFalse((writer / "source-guide.md").exists())
        self.assertFalse((writer / "source/module-09-full-text.txt").exists())

    def test_upgrade_retires_only_unchanged_managed_files(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting"])
        package = self.output / "video-scriptwriting"
        retired = package / "references/source-guide.md"
        retired.write_text("managed old version", encoding="utf-8")
        manifest = read(package / MANIFEST)
        manifest["references/source-guide.md"] = digest(retired)
        (package / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        retired.write_text("locally edited", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "local changes"):
            build(ROOT, self.output, ["video-scriptwriting"])
        self.assertEqual(retired.read_text(encoding="utf-8"), "locally edited")
        retired.write_text("managed old version", encoding="utf-8")
        build(ROOT, self.output, ["video-scriptwriting"])
        self.assertFalse(retired.exists())

    def test_all_skills_bundle_owned_resources_and_validate_examples(self) -> None:
        build(ROOT, self.output, [])
        self.assertEqual({path.name for path in self.output.iterdir()},
                         SKILLS | {"short-form-growth"})
        fallbacks = self.output / "short-form-growth/references/specialists"
        for name in SKILLS:
            with self.subTest(name=name):
                package = self.output / name
                for path in ("SKILL.md", "agents/openai.yaml", "references/method.md",
                             "references/input-output.md", "references/quality-checks.md",
                             "assets/prompts.md", "assets/handoff.json",
                             "examples/b2b-qa.md", "examples/second-niche.md"):
                    self.assertTrue((package / path).is_file(), path)
                validate(read(package / "examples/b2b-qa.json"),
                         read(package / "references/contracts.json"))
                for path in ("SKILL.md", "references/method.md", "references/input-output.md"):
                    self.assertEqual((fallbacks / name / path).read_bytes(),
                                     (package / path).read_bytes())
        for path in list(self.output.rglob("*.md")) + list(self.output.rglob("*.yaml")):
            self.assertNotRegex(path.read_text(encoding="utf-8-sig"), re.compile(
                r"\bmodules?\s+\d|course-index\.md|source-guide\.md|\bpp?\.\s*\d", re.I
            ), str(path))

    def test_chain_accepts_example_and_rejects_stale_or_missing_proof(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting"])
        package = self.output / "video-scriptwriting"
        registry = read(package / "references/contracts.json")
        examples = ROOT / "examples" / "b2b-qa-services" / "creative-chain"
        idea, hook, script = [read(examples / f"{stage}.json")
                              for stage in ("idea", "hook", "script")]
        validate(idea, registry)
        validate(hook, registry, [idea])
        validate(script, registry, [idea, hook])
        first_beat = script["timeline"][0]
        script["timeline"][0] = "0–5 s: This proves every refund was lost."
        with self.assertRaisesRegex(ValueError, "first timeline beat"):
            validate(script, registry, [idea, hook])
        script["timeline"][0] = first_beat
        script["spoken_hook"] = "Every refund was lost."
        script["timeline"][0] = "0–5 s: Every refund was lost."
        with self.assertRaisesRegex(ValueError, "spoken_hook"):
            validate(script, registry, [idea, hook])
        script["spoken_hook"] = hook["spoken_hook"]
        script["timeline"][0] = first_beat
        with self.assertRaisesRegex(ValueError, "required upstream"):
            validate(script, registry, [hook])
        hook["idea_id"] = "idea-revised"
        with self.assertRaisesRegex(ValueError, "idea_id"):
            validate(script, registry, [idea, hook])
        hook["idea_id"] = idea["idea_id"]
        script["evidence_ids"] = ["unknown-proof"]
        with self.assertRaisesRegex(ValueError, "unknown-proof"):
            validate(script, registry, [idea, hook])
        script["evidence_ids"] = idea["evidence_ids"]
        script["mode"] = "live"
        with self.assertRaisesRegex(ValueError, "mode"):
            validate(script, registry, [idea, hook])

    def test_bundle_is_repeatable_and_preserves_unmanaged_skills(self) -> None:
        build(ROOT, self.output, ["video-hooks"])
        unrelated = self.output / "personal-skill"
        unrelated.mkdir()
        (unrelated / "SKILL.md").write_text("keep", encoding="utf-8")
        build(ROOT, self.output, ["video-hooks"])
        self.assertEqual((unrelated / "SKILL.md").read_text(), "keep")
        with self.assertRaisesRegex(ValueError, "Unknown skill"):
            build(ROOT, self.output, ["missing"])

        edited = self.output / "video-hooks/SKILL.md"
        edited.write_text("local edit", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Local changes"):
            build(ROOT, self.output, ["video-hooks"])
        self.assertEqual(edited.read_text(), "local edit")

    def test_adopt_coordinator_checks_legacy_files_before_overwriting(self) -> None:
        legacy = Path(self.tmp.name) / "legacy"
        existing = self.output / "short-form-growth"
        for path in (legacy, existing):
            path.mkdir(parents=True)
            (path / "SKILL.md").write_text("old coordinator", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unmanaged"):
            build(ROOT, self.output, ["short-form-growth"])
        (existing / "local-notes.md").write_text("keep", encoding="utf-8")
        (existing / "SKILL.md").write_text("my coordinator", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Local changes"):
            build(ROOT, self.output, ["short-form-growth"], legacy=legacy)
        (existing / "SKILL.md").write_text("old coordinator", encoding="utf-8")
        build(ROOT, self.output, ["short-form-growth"], legacy=legacy)
        self.assertEqual((existing / "local-notes.md").read_text(), "keep")
        build(ROOT, self.output, ["short-form-growth"])

    def test_draft_handoffs_need_a_real_next_action(self) -> None:
        build(ROOT, self.output, ["video-hooks"])
        package = self.output / "video-hooks"
        registry = read(package / "references/contracts.json")
        packet = read(package / "examples/b2b-qa.json")
        packet["status"] = "needs_input"
        with self.assertRaisesRegex(ValueError, "requires next_action"):
            validate(packet, registry)
        packet["next_action"] = "Supply the blank ledger proof card."
        validate(packet, registry)
        with self.assertRaisesRegex(ValueError, "blank ledger proof card"):
            validate(packet, registry, require_ready=True)

    def test_cli_reports_wrong_kind_and_valid_output(self) -> None:
        build(ROOT, self.output, ["video-hooks"])
        package = self.output / "video-hooks"
        packet = str(package / "examples/b2b-qa.json")
        registry = str(package / "references/contracts.json")
        result = StringIO()
        with redirect_stdout(result):
            check_cli([packet, "--registry", registry, "--kind", "hooks"])
        self.assertIn("hooks V004: ready", result.getvalue())

        error = StringIO()
        with redirect_stderr(error), self.assertRaises(SystemExit) as rejected:
            check_cli([packet, "--registry", registry, "--kind", "ideas"])
        self.assertEqual(rejected.exception.code, 1)
        self.assertIn("Expected ideas, received hooks", error.getvalue())

    def test_packet_validation_rejects_unusable_evidence_and_schema(self) -> None:
        build(ROOT, self.output, ["video-hooks"])
        package = self.output / "video-hooks"
        registry = read(package / "references/contracts.json")
        original = read(package / "examples/b2b-qa.json")
        for fields, message in (
            ({"version": 2}, "version"),
            ({"kind": "invalid"}, "kind"),
            ({"subject_id": "TBD"}, "subject_id"),
            ({"mode": "unknown"}, "mode"),
            ({"status": "done"}, "status"),
            ({"evidence_ids": []}, "evidence_ids"),
            ({"evidence_ids": ["proof", "proof"]}, "duplicate"),
        ):
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, message):
                validate(original | fields, registry)

    def test_coordinator_checks_packets_for_existing_creative_task(self) -> None:
        build(ROOT, self.output, ["short-form-growth"])
        package = self.output / "short-form-growth"
        example = package / "examples/b2b-qa-services"
        video = example / "videos/V004"
        cli = package / "scripts/workflow.py"

        def check() -> subprocess.CompletedProcess[str]:
            return subprocess.run(
                [sys.executable, str(cli), "validate", str(example), "V004:creative"],
                capture_output=True, text=True, check=False,
            )

        self.assertEqual(check().returncode, 0)
        shutil.copyfile(example / "creative-chain/idea.json", video / "idea.json")
        self.assertIn("complete packet chain", check().stderr)
        shutil.copyfile(example / "creative-chain/hook.json", video / "hooks.json")
        shutil.copyfile(example / "creative-chain/script.json", video / "script.json")
        self.assertEqual(check().returncode, 0)
        packet = read(video / "script.json")
        packet["subject_id"] = "V999"
        (video / "script.json").write_text(json.dumps(packet), encoding="utf-8")
        self.assertIn("project video ID and mode", check().stderr)
