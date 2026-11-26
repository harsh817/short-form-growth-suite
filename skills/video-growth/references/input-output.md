# Video Growth handoff

**Input** — Channel goal, comparable results, audience evidence, profile and CTA path, and limits on what can change. Use relevant channel records and exports first. Keep observations distinct from proxies and assumptions.

**Readable output** — Give the goal, likely stage or two plausible explanations, underlying counts and evidence limits, and one experiment or diagnostic. Name the baseline, change, controls, metric with units, measurement window, minimum sample, and decision rule. For an offer handoff, give $video-funnels the stage and evidence.

**Channel output** — Use learnings/growth-experiment.md or the agreed record. Preserve existing channel IDs and unrelated work. Include a v1 JSON packet when a downstream skill will consume it or on request. See the [template](../assets/handoff.json).

## Ready packet fields

- `bottleneck` — Likely stage or unverified alternatives.
- `hypothesis` — Evidence-backed explanation or the diagnostic question.
- `change` — One creative change or one measurement action.
- `controls` — Conditions that stay fixed or make periods comparable.
- `measure` — Counts and metric, baseline, window, floor, and decision rule.

Include version 1, kind growth, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Downstream recipients are analytics and production, or funnels when the evidence shows a downstream offer bottleneck.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind growth --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines the existing fields. The validator checks structure. Use the [readiness checks](../SKILL.md#readiness) for the editorial decision.
