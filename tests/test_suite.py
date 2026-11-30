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
    "video-channel-strategy", "video-positioning", "video-outlier-research", "video-formats", "video-ideas", "video-hooks",
    "video-scriptwriting", "video-recording", "video-editing",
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

    def test_channel_intake_routes_and_rejects_invalid_state(self) -> None:
        build(ROOT, self.output, ["short-form-growth"])
        package = self.output / "short-form-growth"
        helper = package / "scripts/route_channel.py"
        guide = (package / "references/channel-intake.md").read_text(encoding="utf-8")
        cases = (
            (["--intent", "grow", "--channel-state", "unpublished"], "new-channel"),
            (["--intent", "grow", "--channel-state", "published"], "existing-channel"),
            (["--intent", "grow", "--has-project", "--channel-state", "published"], "ongoing-growth"),
            (["--intent", "resume", "--has-project"], "ongoing-growth"),
            (["--intent", "stalled", "--has-project"], "stalled-growth"),
            (["--intent", "stalled", "--channel-state", "unpublished"], "new-channel"),
            (["--intent", "ideas", "--channel-state", "published"], "ideas-only"),
            (["--intent", "ideas", "--has-project"], "ideas-only"),
            (["--intent", "grow"], "inspect-channel"),
            (["--intent", "new-channel"], "new-channel"),
        )
        for arguments, route in cases:
            with self.subTest(arguments=arguments):
                result = subprocess.run([sys.executable, str(helper), *arguments],
                                        capture_output=True, text=True, check=False)
                self.assertEqual((result.returncode, result.stdout.strip()), (0, route), result.stderr)
                self.assertIn(f"## {route}", guide)
        invalid = subprocess.run(
            [sys.executable, str(helper), "--intent", "grow", "--channel-state", "private"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(invalid.returncode, 2)
        self.assertIn("invalid choice", invalid.stderr)
        self.assertEqual(invalid.stdout, "")

    def test_channel_strategy_bundle_and_handoff_contract(self) -> None:
        build(ROOT, self.output, ["video-channel-strategy", "short-form-growth"])
        expert = self.output / "video-channel-strategy"
        coordinator = self.output / "short-form-growth"
        fallback = coordinator / "references/specialists/video-channel-strategy"
        for relative in ("SKILL.md", "references/method.md", "assets/handoff.json"):
            self.assertEqual((expert / relative).read_bytes(), (fallback / relative).read_bytes())
        for package in (expert, fallback):
            registry = read(package / "references/contracts.json")
            ready = read(package / "examples/b2b-qa.json")
            validate(ready, registry, require_ready=True)
            for fixture, diagnostic in (
                ("invalid-game.json", "channel-strategy.content_game must be one of"),
                ("invalid-metric.json", "channel-strategy.primary_metric requires a nonempty string"),
            ):
                with self.subTest(package=package.name, fixture=fixture):
                    with self.assertRaisesRegex(ValueError, diagnostic):
                        validate(read(package / "examples" / fixture), registry, require_ready=True)
        invalid = read(expert / "examples/invalid-game.json")
        invalid.update(status="draft", next_action="Check the goal.")
        with self.assertRaisesRegex(ValueError, "content_game must be one of"):
            validate(invalid, read(expert / "references/contracts.json"))
        routes = (coordinator / "assets/prompts/commands.md").read_text(encoding="utf-8")
        self.assertIn("`plan-strategy` | [Channel Strategy]", routes)
        launch = next(line for line in routes.splitlines() if "`start-channel`" in line)
        self.assertLess(launch.index("video-channel-strategy"), launch.index("video-positioning"))
        ideas = next(line for line in routes.splitlines() if "`develop-idea`" in line)
        self.assertIn("video-ideas", ideas)
        self.assertNotIn("video-channel-strategy", ideas)

    def test_positioning_accepts_optional_strategy_and_rejects_conflicts(self) -> None:
        build(ROOT, self.output, ["video-positioning", "short-form-growth"])
        positioning = self.output / "video-positioning"
        fallback = self.output / "short-form-growth/references/specialists/video-positioning"
        for package in (positioning, fallback):
            registry = read(package / "references/contracts.json")
            examples = package / "examples"
            strategy = read(examples / "hr-strategy.json")
            packet = read(examples / "hr-positioning.json")
            validate(read(examples / "b2b-qa.json"), registry, require_ready=True)
            validate(packet, registry, [], require_ready=True)
            validate(packet, registry, [strategy], require_ready=True)
            with self.assertRaisesRegex(ValueError, "primary_metric differs from upstream channel-strategy"):
                validate(read(examples / "invalid-strategy-metric.json"), registry, [strategy], require_ready=True)
            for override, message in (
                ({"subject_id": "another-channel"}, "subject_id differs"),
                ({"mode": "live"}, "mode differs"),
                ({"status": "draft", "next_action": "Confirm the goal."}, "Upstream channel-strategy is draft"),
            ):
                with self.subTest(package=package, override=override):
                    amended = strategy | override
                    with self.assertRaisesRegex(ValueError, message):
                        validate(packet, registry, [amended], require_ready=True)
            draft = packet | {"status": "draft", "next_action": "Confirm the viewer."}
            validate(draft, registry, [strategy | {"status": "draft", "next_action": "Confirm the goal."}])
        for path in ("SKILL.md", "references/input-output.md", "examples/hr-positioning.md"):
            self.assertEqual((positioning / path).read_bytes(), (fallback / path).read_bytes())

    def test_outlier_research_accepts_optional_positioning_and_rejects_conflicts(self) -> None:
        build(ROOT, self.output, ["video-outlier-research", "short-form-growth"])
        research = self.output / "video-outlier-research"
        fallback = self.output / "short-form-growth/references/specialists/video-outlier-research"
        for package in (research, fallback):
            registry = read(package / "references/contracts.json")
            examples = package / "examples"
            positioning = read(examples / "hr-positioning.json")
            packet = read(examples / "hr-research.json")
            validate(read(examples / "b2b-qa.json"), registry, require_ready=True)
            validate(packet, registry, [positioning], require_ready=True)
            with self.assertRaisesRegex(ValueError, "outlier-research.baseline requires"):
                validate(read(examples / "invalid-missing-baseline.json"), registry,
                         [positioning], require_ready=True)
            for override, diagnostic in (
                ({"subject_id": "another-channel"}, "subject_id differs"),
                ({"mode": "live"}, "mode differs"),
                ({"status": "draft", "next_action": "Confirm the viewer."}, "Upstream positioning is draft"),
            ):
                with self.subTest(package=package, override=override):
                    with self.assertRaisesRegex(ValueError, diagnostic):
                        validate(packet, registry, [positioning | override], require_ready=True)
        for name in ("SKILL.md", "examples/hr-research.md", "examples/hr-positioning.json"):
            self.assertEqual((research / name).read_bytes(), (fallback / name).read_bytes())
        self.assertEqual((research / "examples/hr-positioning.json").read_bytes(),
                         (ROOT / "skills/video-positioning/examples/hr-positioning.json").read_bytes())

    def test_ideas_link_optional_format_and_handoff_to_hooks(self) -> None:
        build(ROOT, self.output, ["video-ideas", "short-form-growth"])
        ideas = self.output / "video-ideas"
        fallback = self.output / "short-form-growth/references/specialists/video-ideas"
        for package in (ideas, fallback):
            registry = read(package / "references/contracts.json")
            examples = package / "examples"
            format_packet = read(examples / "hr-format.json")
            idea = read(examples / "hr-idea.json")
            validate(read(examples / "b2b-qa.json"), registry, require_ready=True)
            validate(idea, registry, [format_packet], require_ready=True)
            with self.assertRaisesRegex(ValueError, "ideas.payoff requires"):
                validate(read(examples / "invalid-idea-missing-payoff.json"), registry,
                         require_ready=True)
            for patch, message in (
                ({"subject_id": "another-video"}, "subject_id differs"),
                ({"mode": "live"}, "mode differs"),
                ({"status": "draft", "next_action": "Confirm the crop."}, "Upstream formats is draft"),
            ):
                with self.subTest(package=package, patch=patch):
                    with self.assertRaisesRegex(ValueError, message):
                        validate(idea, registry, [format_packet | patch], require_ready=True)
        full = read(fallback / "references/contracts.json")
        hook = read(ideas / "examples/hr-hook.json")
        validate(hook, full, [read(ideas / "examples/hr-idea.json")], require_ready=True)
        self.assertEqual((ideas / "examples/hr-format.json").read_bytes(),
                         (ROOT / "skills/video-formats/examples/hr-format.json").read_bytes())
        commands = (self.output / "short-form-growth/assets/prompts/commands.md").read_text(encoding="utf-8")
        route = next(line for line in commands.splitlines() if "`develop-idea`" in line)
        self.assertIn("specialists/video-ideas/SKILL.md", route)
        self.assertNotIn("video-formats", route)

    def test_selected_skill_runs_in_isolation(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting"])
        self.assertEqual([item.name for item in self.output.iterdir()], ["video-scriptwriting"])
        skill = self.output / "video-scriptwriting"
        result = subprocess.run(
            [sys.executable, str(skill / "scripts/check_handoff.py"),
             str(skill / "examples/hook-b2b-qa.json")],
            cwd=self.tmp.name, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_formats_and_ideas_have_separate_routes_and_contracts(self) -> None:
        build(ROOT, self.output, ["video-formats", "video-ideas", "short-form-growth"])
        formats = self.output / "video-formats"
        ideas = self.output / "video-ideas"
        coordinator = self.output / "short-form-growth"
        fallback = coordinator / "references/specialists/video-formats"
        commands = (coordinator / "assets/prompts/commands.md").read_text(encoding="utf-8")
        for command, skill in (("choose-format", "video-formats"), ("develop-idea", "video-ideas")):
            route = next(line for line in commands.splitlines() if f"`{command}`" in line)
            self.assertIn(f"specialists/{skill}/SKILL.md", route)
        for path in ("SKILL.md", "references/method.md", "examples/hr-format.md"):
            self.assertEqual((formats / path).read_bytes(), (fallback / path).read_bytes())
        for package in (formats, fallback):
            registry = read(package / "references/contracts.json")
            validate(read(package / "examples/b2b-qa.json"), registry, require_ready=True)
            validate(read(package / "examples/hr-format.json"), registry, require_ready=True)
            with self.assertRaisesRegex(ValueError, "formats.beat_order requires"):
                validate(read(package / "examples/invalid-format-missing-beat-order.json"),
                         registry, require_ready=True)
        idea_registry = read(ideas / "references/contracts.json")
        self.assertIn("formats", idea_registry["contracts"])
        validate(read(ideas / "examples/b2b-qa.json"), idea_registry, require_ready=True)

    def test_formats_split_retires_only_unchanged_ideas_duplicates(self) -> None:
        build(ROOT, self.output, ["video-formats", "video-ideas", "short-form-growth"])
        ideas = self.output / "video-ideas"
        coordinator = self.output / "short-form-growth"
        duplicates = (
            (ideas, "references/format-selection.md"),
            (coordinator, "references/specialists/video-ideas/references/format-selection.md"),
        )
        for package, relative in duplicates:
            prior = package / relative
            prior.write_text("old managed format library", encoding="utf-8")
            manifest = read(package / MANIFEST)
            manifest[relative] = digest(prior)
            (package / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        edited = coordinator / duplicates[1][1]
        edited.write_text("local edits", encoding="utf-8")
        names = ["video-formats", "video-ideas", "short-form-growth"]
        with self.assertRaisesRegex(ValueError, "local changes"):
            build(ROOT, self.output, names)
        self.assertEqual(edited.read_text(encoding="utf-8"), "local edits")
        self.assertTrue((ideas / duplicates[0][1]).exists())
        edited.write_text("old managed format library", encoding="utf-8")
        build(ROOT, self.output, names)
        for package, relative in duplicates:
            self.assertFalse((package / relative).exists())
        self.assertTrue((coordinator / "references/specialists/video-formats/SKILL.md").exists())

    def test_growth_split_routes_each_command_and_verifies_its_packet(self) -> None:
        build(ROOT, self.output, ["video-analytics", "video-growth", "short-form-growth"])
        coordinator = self.output / "short-form-growth"
        commands = (coordinator / "assets/prompts/commands.md").read_text(encoding="utf-8")
        cases = (
            ("review-results", "analytics", "invalid-analytics-missing-next-test.json", r"analytics\.next_test"),
            ("diagnose-growth", "growth", "invalid-growth-missing-measure.json", r"growth\.measure"),
        )
        for command, kind, bad, message in cases:
            with self.subTest(kind=kind):
                specialist = f"video-{kind}"
                standalone = self.output / specialist
                fallback = coordinator / "references/specialists" / specialist
                route = next(line for line in commands.splitlines() if f"`{command}`" in line)
                self.assertIn(f"specialists/{specialist}/SKILL.md", route)
                for path in ("SKILL.md", "references/method.md", "scripts/check_handoff.py"):
                    self.assertEqual((standalone / path).read_bytes(), (fallback / path).read_bytes())
                self.assertEqual(set(read(standalone / "references/contracts.json")["contracts"]), {kind})
                for package in (standalone, fallback):
                    registry = read(package / "references/contracts.json")
                    validate(read(package / "examples/b2b-qa.json"), registry, require_ready=True)
                    with self.assertRaisesRegex(ValueError, message):
                        validate(read(package / "examples" / bad), registry, require_ready=True)
        for path in ("references/channel-intake.md", "references/playbooks/11-growth.md"):
            self.assertIn("specialists/video-growth/SKILL.md",
                          (coordinator / path).read_text(encoding="utf-8"))
        self.assertIn("$video-growth", (coordinator / "references/specialists/video-funnels/SKILL.md")
                      .read_text(encoding="utf-8"))

    def test_growth_split_preserves_locally_edited_merged_material(self) -> None:
        names = ["video-growth", "video-analytics", "short-form-growth"]
        build(ROOT, self.output, names)
        analytics = self.output / "video-analytics"
        coordinator = self.output / "short-form-growth"
        retired_paths = (
            (analytics, "references/growth-method.md"),
            (coordinator, "references/specialists/video-analytics/references/growth-method.md"),
        )
        original = "Old managed growth reference"
        for package, relative in retired_paths:
            prior = package / relative
            prior.write_text(original, encoding="utf-8")
            manifest = read(package / MANIFEST)
            manifest[relative] = digest(prior)
            (package / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        edited = coordinator / retired_paths[1][1]
        edited.write_text("Local revision", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Retired file has local changes"):
            build(ROOT, self.output, names)
        self.assertEqual(edited.read_text(encoding="utf-8"), "Local revision")
        self.assertTrue((analytics / retired_paths[0][1]).is_file())
        edited.write_text(original, encoding="utf-8")
        build(ROOT, self.output, names)
        for package, relative in retired_paths:
            self.assertFalse((package / relative).exists())
        self.assertTrue((coordinator / "references/specialists/video-growth/SKILL.md").is_file())

    def test_writing_methods_ship_without_archived_material(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting", "short-form-growth"])
        writer = self.output / "video-scriptwriting" / "references"
        fallback = self.output / "short-form-growth/references/specialists/video-scriptwriting/references"
        for name in ("method.md", "worked-examples.md", "formats.md", "line-editing.md",
                     "quality-checks.md", "editorial-calibration.md",
                     "viewer-psychology.md", "idea-and-angle.md", "story-structures.md",
                     "writing-principles.md", "voice-and-style.md",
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
        routes = (fallbacks.parent.parent / "assets/prompts/commands.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"specialists/(video-[a-z-]+)/SKILL\.md", routes)), SKILLS)
        for name in SKILLS:
            with self.subTest(name=name):
                package = self.output / name
                for path in ("SKILL.md", "agents/openai.yaml", "references/method.md",
                             "references/input-output.md", "references/quality-checks.md",
                             "assets/prompts.md", "assets/handoff.json",
                             "examples/b2b-qa.md", "examples/second-niche.md"):
                    self.assertTrue((package / path).is_file(), path)
                registry = read(package / "references/contracts.json")
                validate(read(package / "examples/b2b-qa.json"), registry, require_ready=True)
                for fixture in sorted((package / "examples").glob("invalid-*.json")):
                    packet = read(fixture)
                    upstream = None
                    reason = rf"^{re.escape(packet['kind'])}\."
                    if fixture.name == "invalid-strategy-metric.json":
                        upstream = [read(fixture.with_name("hr-strategy.json"))]
                        reason = "primary_metric differs from upstream channel-strategy"
                    with self.assertRaisesRegex(ValueError, reason, msg=fixture.name):
                        validate(packet, registry, upstream, require_ready=True)
                for path in ("SKILL.md", "references/method.md", "references/input-output.md"):
                    self.assertEqual((fallbacks / name / path).read_bytes(),
                                     (package / path).read_bytes())
        for path in list(self.output.rglob("*.md")) + list(self.output.rglob("*.yaml")):
            self.assertNotRegex(path.read_text(encoding="utf-8-sig"), re.compile(
                r"\bmodules?\s+\d|course-index\.md|source-guide\.md|\bpp?\.\s*\d", re.I
            ), str(path))

    def test_existing_channel_uses_growth_for_stage_diagnosis(self) -> None:
        intake = (ROOT / "skills/short-form-growth/references/channel-intake.md").read_text(
            encoding="utf-8",
        )
        existing = intake.split("## existing-channel\n", 1)[1].split("\n## ", 1)[0]
        self.assertIn("[Growth Diagnosis](specialists/video-growth/SKILL.md)", existing)
        self.assertNotIn("supports a diagnosis, use Analytics", existing)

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
        build(ROOT, self.output, ["video-scriptwriting"])
        unrelated = self.output / "personal-skill"
        unrelated.mkdir()
        (unrelated / "SKILL.md").write_text("keep", encoding="utf-8")
        build(ROOT, self.output, ["video-scriptwriting"])
        self.assertEqual((unrelated / "SKILL.md").read_text(), "keep")
        with self.assertRaisesRegex(ValueError, "Unknown skill"):
            build(ROOT, self.output, ["missing"])

        edited = self.output / "video-scriptwriting/SKILL.md"
        edited.write_text("local edit", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Local changes"):
            build(ROOT, self.output, ["video-scriptwriting"])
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
        build(ROOT, self.output, ["video-scriptwriting"])
        package = self.output / "video-scriptwriting"
        registry = read(package / "references/contracts.json")
        packet = read(package / "examples/hook-b2b-qa.json")
        packet["status"] = "needs_input"
        with self.assertRaisesRegex(ValueError, "requires next_action"):
            validate(packet, registry)
        packet["next_action"] = "Supply the blank ledger proof card."
        validate(packet, registry)
        with self.assertRaisesRegex(ValueError, "blank ledger proof card"):
            validate(packet, registry, require_ready=True)

    def test_cli_reports_wrong_kind_and_valid_output(self) -> None:
        build(ROOT, self.output, ["video-scriptwriting"])
        package = self.output / "video-scriptwriting"
        packet = str(package / "examples/hook-b2b-qa.json")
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
        build(ROOT, self.output, ["video-scriptwriting"])
        package = self.output / "video-scriptwriting"
        registry = read(package / "references/contracts.json")
        original = read(package / "examples/hook-b2b-qa.json")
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

    def test_hooks_split_preserves_chain_and_routes(self) -> None:
        names = ["video-hooks", "video-scriptwriting", "short-form-growth"]
        build(ROOT, self.output, names)
        writer = self.output / "video-scriptwriting"
        hooks = self.output / "video-hooks"
        coordinator = self.output / "short-form-growth"
        fallback = coordinator / "references/specialists/video-hooks"
        commands = (coordinator / "assets/prompts/commands.md").read_text(encoding="utf-8")
        for command, specialist in (("write-hooks", "video-hooks"), ("write-script", "video-scriptwriting")):
            route = next(line for line in commands.splitlines() if f"`{command}`" in line)
            self.assertIn(f"specialists/{specialist}/SKILL.md", route)
        for path in ("SKILL.md", "references/method.md", "references/hook-library.md", "examples/hr-hook.json"):
            self.assertEqual((hooks / path).read_bytes(), (fallback / path).read_bytes())
        for package in (hooks, fallback):
            registry = read(package / "references/contracts.json")
            idea = read(package / "examples/hr-idea.json")
            hook = read(package / "examples/hr-hook.json")
            validate(hook, registry, [idea], require_ready=True)
            with self.assertRaisesRegex(ValueError, "idea_id differs"):
                validate(hook | {"idea_id": "wrong-idea"}, registry, [idea], require_ready=True)
            with self.assertRaisesRegex(ValueError, "evidence_ids contains IDs missing"):
                validate(hook | {"evidence_ids": ["other"]}, registry, [idea], require_ready=True)
            with self.assertRaisesRegex(ValueError, "hooks.visual_hook requires"):
                validate(read(package / "examples/invalid-hook-missing-visual.json"),
                         registry, require_ready=True)
        registry = read(writer / "references/contracts.json")
        idea = read(writer / "examples/idea-b2b-qa.json")
        hook = read(writer / "examples/hook-b2b-qa.json")
        script = read(writer / "examples/b2b-qa.json")
        validate(script, registry, [idea, hook], require_ready=True)
        revised = hook | {"spoken_hook": "The wording changed after approval."}
        with self.assertRaisesRegex(ValueError, "spoken_hook differs from upstream hooks"):
            validate(script, registry, [idea, revised], require_ready=True)

        relative = "references/scriptwriting/opening-design.md"
        duplicate = coordinator / relative
        duplicate.write_text("old managed hook text", encoding="utf-8")
        manifest = read(coordinator / MANIFEST)
        manifest[relative] = digest(duplicate)
        (coordinator / MANIFEST).write_text(json.dumps(manifest), encoding="utf-8")
        duplicate.write_text("local advice", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "local changes"):
            build(ROOT, self.output, names)
        self.assertEqual(duplicate.read_text(encoding="utf-8"), "local advice")
        duplicate.write_text("old managed hook text", encoding="utf-8")
        build(ROOT, self.output, names)
        self.assertFalse(duplicate.exists())
        self.assertTrue((fallback / "SKILL.md").exists())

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
        hook_path = video / "hooks.json"
        original = read(hook_path)
        revised = original | {"hook_id": "H004-revised", "spoken_hook": "Why is the ledger blank?"}
        hook_path.write_text(json.dumps(revised), encoding="utf-8")
        self.assertIn("hook_id differs from upstream hooks", check().stderr)
        hook_path.write_text(json.dumps(original), encoding="utf-8")
        self.assertEqual(check().returncode, 0)
        packet = read(video / "script.json")
        packet["subject_id"] = "V999"
        (video / "script.json").write_text(json.dumps(packet), encoding="utf-8")
        self.assertIn("project video ID and mode", check().stderr)
