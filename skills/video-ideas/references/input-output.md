# Video Ideas handoff

**Input** — A topic, problem, observation, premise, or proof can start the conversation. Use the [readiness checks](../SKILL.md#readiness) for what a finished idea requires. Reference links, past winners, and a chosen format are optional.

**Readable brief** — Give the viewer and situation, topic, one-line premise, central angle, supporting substance, payoff, and evidence notes. Name the anchor visual or specific example when it carries the payoff. State what the material shows and any limit that constrains the hook. If requested, compare shortlisted candidates by payoff, angle, strength of supporting material, and source of audience-interest evidence.

**Packet** — Include a v1 JSON packet when a downstream skill will consume it or the user asks for it. Put only the selected idea in the packet. Use `audience` for the viewer and situation, `substance` for the supporting material and central angle, and `proof_notes` for evidence details and limits. See the [template](../assets/handoff.json).

**Channel output** — Use videos/<ID>/idea.json and the Goal and Evidence sections of brief.md. Keep the project's IDs and conventions and preserve unrelated work. Keep an idea ID stable while the premise and proof remain equivalent. If they materially change, issue a new idea ID. The hooks skill reads idea.json and carries forward the idea ID and relevant evidence IDs.

## Ready packet fields

- `idea_id`
- `audience`
- `topic`
- `premise`
- `substance`
- `payoff`
- `evidence_ids`
- `proof_notes`

Include version 1, kind ideas, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind ideas --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines field names and types. The validator checks structure and linked IDs. Use the readiness checks to judge the promise and evidence.
