# Video Recording handoff

**Input** — Script or timed beats, the intended layout, gear and time, and any media to review. Distinguish assumptions, creator descriptions, and inspected evidence.

**Readable output** — Give the setup, ordered must-have shots with the beat and proof each serves, optional coverage, test and retest criteria, and footage status. For review, name inspected files and tracks, scope of inspection, usable source ranges, audio pairing and sync evidence, and pending pickups with action or line, framing, and placement. Separate shoot readiness from edit readiness. Use the [editorial review](quality-checks.md).

**Channel output** — Use videos/<ID>/production.md · Setup, Shot list, and observed Footage. Keep the project's IDs and conventions. Preserve unrelated work and recorded state.

Include a v1 JSON packet in either mode when a downstream skill will consume it or the user asks. See the [template](../assets/handoff.json).

## Ready packet fields

- `setup`
- `shots`
- `footage_status`
- `review`

Include version 1, kind recording, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Use footage_status to distinguish a plan ready to shoot from media ready to edit. The downstream recipient is editing.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled contract registry](contracts.json) for structural validation.
