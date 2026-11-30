import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]
CLI = SKILL / "scripts" / "workflow.py"
EXAMPLE = SKILL / "examples" / "b2b-qa-services"


def replay(target: Path) -> str:
    def invoke(*args: str) -> str:
        reply = subprocess.run(
            [sys.executable, str(CLI), args[0], str(target), *args[1:]],
            capture_output=True, text=True, encoding="utf-8", check=True,
        )
        return reply.stdout

    def copy(relative: str) -> None:
        shutil.copyfile(EXAMPLE / relative, target / relative)

    def done(task: str) -> None:
        next_task = invoke("next").split(" | ", 1)[0].strip()
        if task != next_task:
            raise AssertionError(f"Scheduler selected {next_task} before {task}.")
        invoke("complete", task)

    def finish_video(video_id: str, practice: bool = False) -> None:
        for name in ("brief.md", "script.md", "production.md", "publish.md"):
            copy(f"videos/{video_id}/{name}")
        if video_id == "V004":
            for source, name in (("idea.json", "idea.json"), ("hook.json", "hooks.json"),
                                 ("script.json", "script.json")):
                shutil.copyfile(EXAMPLE / "creative-chain" / source, target / "videos" / video_id / name)
        for stage in ("creative", "recording", "edit"):
            done(f"{video_id}:{stage}")
        if not practice:
            done(f"{video_id}:publish")

    invoke("init", "--mode", "simulation")
    copy("channel.md")
    copy("AGENTS.md")
    done("setup")
    for name in ("summary.md", "watchlist.csv", "first-reps.md"):
        copy(f"research/{name}")
    done("research")
    for number in range(1, 4):
        finish_video(f"R{number:03}", practice=True)
    done("first-reps:reflect")
    invoke("batch", "batch-001")
    copy("batches/batch-001/plan.md")
    done("batch-001:plan")
    for number in range(1, 11):
        finish_video(f"V{number:03}")
    invoke("import-metrics", str(EXAMPLE / "analytics" / "metrics-input.csv"))
    results = invoke("score", "batch-001", "--platform", "linkedin",
                     "--metric", "qualified_signups", "--age-hours", "168",
                     "--tolerance-hours", "24", "--min-views", "500")
    copy("batches/batch-001/review.md")
    copy("learnings/patterns.md")
    done("batch-001:review")
    invoke("batch", "batch-002")
    copy("batches/batch-002/plan.md")
    done("batch-002:plan")
    if not invoke("next").startswith("V011:creative"):
        raise AssertionError("The first production task for batch two was not ready.")
    return results


class ExampleTest(unittest.TestCase):
    def test_full_replay(self) -> None:
        with tempfile.TemporaryDirectory() as sandbox:
            target = Path(sandbox) / "replay"
            result = replay(target)
            self.assertIn("eligible=10 of 10 baseline=2.000", result)
            self.assertIn("V004,1200,30,25.000,12.500,168.0", result)
            self.assertIn("V005,12000,8,0.667", result)
            self.assertIn("batch-002", (target / "state.json").read_text())

            folder = target / "videos" / "V004"
            publication = folder / "publish.md"
            approved_publication = publication.read_bytes()
            state_file = target / "state.json"
            approved_state = state_file.read_bytes()
            hook_file = folder / "hooks.json"
            hook = json.loads(hook_file.read_text(encoding="utf-8"))
            hook["hook_id"] += "-revision"
            hook_file.write_text(json.dumps(hook), encoding="utf-8")

            def inspect(command: str) -> str:
                return subprocess.run(
                    [sys.executable, str(CLI), command, str(target)],
                    capture_output=True, text=True, encoding="utf-8", check=True,
                ).stdout

            status = inspect("status")
            self.assertIn("stale   V004:creative", status)
            self.assertIn("stale   V004:edit", status)
            self.assertIn("done    V004:publish", status)
            self.assertTrue(inspect("next").startswith("V011:creative"))
            self.assertEqual(publication.read_bytes(), approved_publication)
            self.assertEqual(state_file.read_bytes(), approved_state)


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] != "-v":
        print(replay(Path(sys.argv[1]).resolve()))
    else:
        unittest.main()
