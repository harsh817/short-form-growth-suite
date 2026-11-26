import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).resolve().parents[1] / "scripts" / "workflow.py"
HEADER = ("video_id", "platform", "published_at", "observed_at", "views",
          "outcomes", "metric", "mode", "source")


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        self.sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(self.sandbox.cleanup)
        self.project = Path(self.sandbox.name) / "project"

    def run_cli(self, *arguments: str, ok: bool = True) -> str:
        result = subprocess.run(
            [sys.executable, str(CLI), *map(str, arguments)],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def project_cli(self, command: str, *arguments: str, ok: bool = True) -> str:
        return self.run_cli(command, self.project, *arguments, ok=ok)

    def prepare_channel(self) -> None:
        self.project_cli("init", "--mode", "simulation")
        self.fill("channel.md", ("Positioning", "Audience", "Outcome",
                                "Platform", "Measurement", "Resources"))

    def fill(self, relative: str, headings: tuple[str, ...]) -> None:
        path = self.project / relative
        path.write_text(
            "".join(f"## {heading}\n\nExample value for {heading}.\n\n"
                    for heading in headings), encoding="utf-8"
        )

    def test_starter_orders_dependencies_and_preserves_existing_files(self):
        self.project_cli("init")
        original = (self.project / "channel.md").read_bytes()
        self.assertIn("setup", self.project_cli("next"))
        self.assertIn("Positioning", self.project_cli("complete", "setup", ok=False))
        self.project_cli("init", ok=False)
        self.assertEqual((self.project / "channel.md").read_bytes(), original)
        self.project_cli("batch", "batch-001", ok=False)

    def test_waiting_task_resumes_and_other_work_can_progress(self):
        self.prepare_channel()
        self.project_cli("complete", "setup")
        self.project_cli("wait", "research", "Need relevant reference links")
        self.assertIn("Need relevant reference links", self.project_cli("next"))
        self.project_cli("resume", "research")
        self.assertIn("research", self.project_cli("next"))
        self.fill("research/summary.md", ("Watchlist", "References", "Evidence limits"))
        self.project_cli("complete", "research")
        self.project_cli("complete", "R001:recording", ok=False)
        self.assertIn("R001:creative", self.project_cli("next"))
        self.project_cli("wait", "R001:creative", "Need case study")
        self.assertIn("R002:creative", self.project_cli("next"))

    def fixture(self, name: str, rows: list[tuple]) -> Path:
        path = self.project.parent / name
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(HEADER)
            writer.writerows(rows)
        return path

    def test_revised_script_reopens_its_handoffs(self) -> None:
        self.prepare_channel()
        self.project_cli("complete", "setup")
        self.fill("research/summary.md", ("Watchlist", "References", "Evidence limits"))
        self.project_cli("complete", "research")
        prefix = "videos/R001/"
        self.fill(prefix + "brief.md", ("Goal", "Evidence", "Creative choices", "Hypothesis"))
        self.fill(prefix + "script.md", ("Timeline", "Payoff", "CTA"))
        self.fill(prefix + "production.md", ("Setup", "Shot list", "Edit direction"))
        self.project_cli("complete", "R001:creative")
        with (self.project / (prefix + "production.md")).open("a", encoding="utf-8") as file:
            file.write("## Footage\n\nSIMULATED: observed labeled takes.\n")
        self.project_cli("complete", "R001:recording")
        self.assertNotIn("stale", self.project_cli("status"))
        with (self.project / (prefix + "script.md")).open("a", encoding="utf-8") as file:
            file.write("Revised proof beat.\n")
        self.assertIn("stale", self.project_cli("status"))
        self.assertIn("R001:creative", self.project_cli("next"))
        self.project_cli("complete", "R001:creative")
        self.assertIn("R001:recording", self.project_cli("next"))

    def test_small_batches_allocate_unique_ids(self) -> None:
        self.prepare_channel()
        path = self.project / "state.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        next(task for task in state["tasks"] if task["id"] == "first-reps:reflect")["status"] = "done"
        path.write_text(json.dumps(state), encoding="utf-8")
        self.project_cli("batch", "batch-001", "--size", "3")
        state = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(state["batches"]["batch-001"], ["V001", "V002", "V003"])
        next(task for task in state["tasks"] if task["id"] == "batch-001:review")["status"] = "done"
        path.write_text(json.dumps(state), encoding="utf-8")
        self.project_cli("batch", "batch-002", "--size", "2")
        state = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(state["batches"]["batch-002"], ["V004", "V005"])

    def test_publish_gate_requires_actual_live_time(self) -> None:
        self.project_cli("init")
        path = self.project / "state.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        next(task for task in state["tasks"] if task["id"] == "first-reps:reflect")["status"] = "done"
        path.write_text(json.dumps(state), encoding="utf-8")
        self.project_cli("batch", "batch-001", "--size", "1")
        publish = self.project / "videos/V001/publish.md"
        package = "## Package\n\nReady.\n\n## Destination\n\nNone.\n\n## Published\n\n"
        publish.write_text(package + "Status: scheduled\nScheduled at: 2026-11-01T09:00:00Z\n",
                           encoding="utf-8")
        self.assertIn("live", self.project_cli("validate", "V001:publish", ok=False))
        publish.write_text(package + "URL: https://example.com/post\n", encoding="utf-8")
        self.assertIn("actual", self.project_cli("validate", "V001:publish", ok=False))
        publish.write_text(package + "Platform: instagram\nStatus: scheduled\n"
                           "Platform: linkedin\nStatus: live\nURL: https://example.com/post\n"
                           "Published at: 2026-11-01T11:12:00+05:30\n", encoding="utf-8")
        self.project_cli("validate", "V001:publish")
        scheduled = self.fixture("scheduled.csv", [self.row("V001", 1000, 2, mode="live")])
        self.assertIn("actual publication time",
                      self.project_cli("import-metrics", scheduled, ok=False))
        row = self.row("V001", 1000, 2, mode="live")
        actual = self.fixture("actual.csv", [row[:2] + ("2026-11-01T05:42:00Z",) + row[3:]])
        self.assertIn("Imported 1", self.project_cli("import-metrics", actual))

    def row(self, video: str, views: int, outcomes: int, *, day: int = 8,
            mode: str = "simulation", metric: str = "signups") -> tuple:
        return (video, "linkedin", "2026-11-01T10:00:00Z",
                f"2026-11-{day:02}T10:00:00Z", views, outcomes,
                metric, mode, "fixture")

    def test_import_is_idempotent_validates_before_writing_and_filters(self):
        self.prepare_channel()
        fixture = self.fixture("metrics.csv", [
            self.row("R001", 1000, 2), self.row("R002", 1000, 20),
            self.row("R003", 30, 1), self.row("R002", 2500, 45, day=9),
            self.row("R001", 1000, 99, metric="other"),
        ])
        self.project_cli("import-metrics", fixture)
        metrics = self.project / "analytics" / "metrics.csv"
        original = metrics.read_bytes()
        self.project_cli("import-metrics", fixture)
        self.assertEqual(metrics.read_bytes(), original)
        bad = self.fixture("bad.csv", [
            self.row("R001", 2000, 4, day=10),
            self.row("R002", 100, 1, day=10, mode="live"),
        ])
        self.project_cli("import-metrics", bad, ok=False)
        self.assertEqual(metrics.read_bytes(), original)
        revised = self.fixture("revised.csv", [self.row("R001", 1000, 3)])
        self.project_cli("import-metrics", revised, ok=False)
        self.project_cli("import-metrics", revised, "--replace")
        result = self.project_cli(
            "score", "first-reps", "--platform", "linkedin",
            "--metric", "signups", "--age-hours", "168",
            "--tolerance-hours", "24", "--min-views", "100",
        )
        self.assertIn("R002,1000,20,20.000", result)
        self.assertIn("R001,1000,3,3.000", result)
        self.assertNotIn("R003,", result)

    def test_zero_baseline_reports_no_multiplier(self):
        self.prepare_channel()
        self.project_cli("import-metrics", self.fixture("zero.csv", [
            self.row("R001", 500, 0), self.row("R002", 500, 0),
            self.row("R003", 500, 1),
        ]))
        result = self.project_cli(
            "score", "first-reps", "--platform", "linkedin",
            "--metric", "signups", "--age-hours", "168",
        )
        self.assertIn("baseline=0.000", result)
        self.assertIn("R003,500,1,2.000,NA", result)

    def test_live_recording_requires_a_local_artifact(self):
        self.project_cli("init")
        self.fill("channel.md", ("Positioning", "Audience", "Outcome", "Platform",
                                "Measurement", "Resources"))
        self.project_cli("complete", "setup")
        self.fill("research/summary.md", ("Watchlist", "References", "Evidence limits"))
        self.project_cli("complete", "research")
        prefix = "videos/R001/"
        self.fill(prefix + "brief.md", ("Goal", "Evidence", "Creative choices", "Hypothesis"))
        self.fill(prefix + "script.md", ("Timeline", "Payoff", "CTA"))
        self.fill(prefix + "production.md", ("Setup", "Shot list", "Edit direction", "Footage"))
        self.project_cli("complete", "R001:creative")
        self.assertIn("Footage", self.project_cli("complete", "R001:recording", ok=False))
        (self.project / (prefix + "assets/camera.mp4")).write_bytes(b"fixture")
        production = self.project / (prefix + "production.md")
        content = production.read_text(encoding="utf-8")
        production.write_text(content.replace("Example value for Footage.",
                                              "Path: assets/camera.mp4"), encoding="utf-8")
        self.project_cli("complete", "R001:recording")


if __name__ == "__main__":
    unittest.main()
