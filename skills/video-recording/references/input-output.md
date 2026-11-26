# Video Recording handoff

**Input** — Script or timed beats, the intended layout, gear and time, and any media to review. Distinguish assumptions, creator descriptions, and inspected evidence.

**Readable output** — Give the setup, ordered must-have shots with the beat each serves, optional coverage, and footage status. For review, name inspected files and tracks, usable source ranges, any matching audio, and pending pickups with action or line, framing, and placement. Say explicitly whether the plan is shoot-ready and whether the footage is edit-ready when relevant. Use the [readiness checks](../SKILL.md#readiness).

**Channel output** — Use videos/<ID>/production.md · Setup, Shot list, and observed Footage. Keep the project's IDs and conventions. Preserve unrelated work and recorded state.

Include a v1 JSON packet in either mode when a downstream skill will consume it or the user asks. See the [template](../assets/handoff.json).

## Ready packet fields

- `setup`
- `shots`
- `footage_status`
- `review`

Include version 1, kind recording, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Use footage_status to distinguish a plan ready to shoot from media ready to edit. The downstream recipient is editing.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind recording --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines field names and types. The validator checks packet structure. Apply the editorial checks to the shoot plan and inspected footage.
