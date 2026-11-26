# Video Production Systems handoff

**Input** — Use goal, capacity, current bottleneck or batch results, and available people and assets. Distinguish observed evidence, user-supplied information, assumptions, and examples. If a missing fact only changes a reversible choice, state the assumption. If it prevents a credible deliverable, describe the exact missing input in next_action.

**Standalone output** — Give a readable result with the fields below. Include a JSON packet when a downstream skill will consume it or the user asks for it. The [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json) show the transport format.

**Channel output** — Use batches/<ID>/plan.md or the agreed editor handoff. Keep the channel’s existing IDs and format. Write only the parts relevant to the request. Return the requested deliverable with the limits and next action explicit. Use the existing project’s identifiers and conventions.

## Ready packet fields

- `objective` names the channel goal and the decision or change this handoff supports.
- `slots_or_assignments` identifies the work and its owners. Give the full assignment details in the readable handoff.
- `dependencies` identifies required inputs and summarizes timing or capacity constraints.
- `measurement` captures the batch decision rule, workflow success measure, or editor trial review point.
- `acceptance` records what the approver can observe to accept the work.

Include version 1, kind production-systems, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Ready means this skill’s handoff is usable for its stated purpose. Downstream recipient is production owner and contributors.

Validate a saved packet with:

```powershell
python scripts/check_handoff.py "<packet-path>" --kind production-systems --require-ready
```

Run from the installed skill folder or use an absolute script path. Use the [bundled contract registry](contracts.json) for field names and data types. Apply the editorial checks to the substance and report missing facts. The validator checks structure and linked IDs.
