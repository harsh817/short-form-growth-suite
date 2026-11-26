# Video Analytics handoff

**Input** — Channel goal, platform, batch or post IDs, metric definition and denominator, dated observations, and creative briefs. Use available project and publishing records first. Separate observed data, user-supplied detail, assumptions, and examples.

**Readable output** — State the goal, comparison metric, age/tolerance, exposure floor, eligible posts, raw counts, ranking or individual scores, baseline, and exclusions. Trace the candidate to supporting and contrary post IDs and explain evidence limits. The next test names the change, controls, reps, observation age, exposure floor, and success threshold. Use the [readiness checks](../SKILL.md#readiness) to decide what stays provisional.

**Channel output** — Use batches/<ID>/review.md and learnings/patterns.md. Preserve channel IDs, existing headings, and unrelated observations. Distinguish a retest candidate from a repeated result in pattern records. Include the existing v1 JSON packet if requested or needed for next-batch planning. See the [template](../assets/handoff.json).

## Ready packet fields

- `cohort`
- `score`
- `interpretation`
- `next_test`
- `limits`

Include version 1, kind analytics, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. A ready packet supports its stated decision.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind analytics --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines field names and types. The validator checks structure. Use the editorial method to determine comparability and confidence.
