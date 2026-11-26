# Video Hooks handoff

**Input** — Audience, selected premise, body payoff, and available proof or opening footage. Existing hook copy, format, and references are optional. Distinguish supplied proof, observations, assumptions, and simulations.

**Readable output** — Give the exact spoken line, first-frame action, on-screen text, body promise, and what to show as proof. Add a sound cue only if it helps, and record any material assumption or check still pending. If comparing openings, explain the selected one and keep any variant in the readable brief. See the [readiness checks](../SKILL.md#readiness).

**Packet and project output** — Include a v1 JSON packet when a downstream skill will consume it or on request. Put only the selected opening in the packet. In a channel project, use videos/<ID>/hooks.json and the opening choices in brief.md. Preserve the project's IDs and recorded state. Carry forward the idea ID. Use a new hook ID if the selected wording, promise, or proof materially changes. Scriptwriting reads both idea.json and hooks.json.

## Ready packet fields

- `idea_id`
- `hook_id`
- `spoken_hook`
- `visual_hook`
- `text_hook`
- `promise`
- `proof_use`
- `evidence_ids`

Include version 1, kind hooks, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. See the [template](../assets/handoff.json).

```powershell
python scripts/check_handoff.py "<packet-path>" --kind hooks --require-ready --upstream "<idea.json>"
```

Run from the installed skill folder or use an absolute script path. The upstream argument checks the linked idea and proof IDs when an idea packet is available. The validator checks the packet structure and links. Review the substance against the readiness checks.
