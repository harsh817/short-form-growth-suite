# Video Formats handoff

**Input** — Viewer and job, premise or starting point, what the creator can show, production limits, and relevant references when available. Use the [readiness checks](../SKILL.md#readiness) to resolve consequential gaps.

**Standalone output** — Give a readable brief with the fields below. Name what demonstrates the point, the filming dependencies, which alternative was considered, and the tradeoff. Label assumptions and mock material. For multiple videos, provide one choice per video and explain the mix or repetition. Include a v1 JSON packet per video when a downstream skill will consume it or the user asks for it. See the [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json).

**Channel output** — Save to videos/<ID>/brief.md · Creative choices. Use the project's IDs and conventions and preserve unrelated work and recorded state.

## Ready packet fields

- `format`
- `viewer_job`
- `beat_order`
- `treatment`
- `tradeoff`

Include version 1, kind formats, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Use the [readiness checks](../SKILL.md#readiness) for the editorial decision. Downstream recipient is idea development.

Validate a saved packet with:

```powershell
python scripts/check_handoff.py "<packet-path>" --kind formats --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines field names and types. The validator checks packet structure and linked IDs.
