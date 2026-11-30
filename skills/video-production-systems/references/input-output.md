# Video Production Systems handoff

**Input** — Use goal, capacity, current bottleneck or batch results, and available people and assets. Distinguish observed evidence, user-supplied information, assumptions, and examples. If a missing fact only changes a reversible choice, state the assumption. If it prevents a credible deliverable, describe the exact missing input in next_action.

## From Analytics

Use the review for the same channel and mode. Record its batch ID, supporting and contrary post IDs, evidence limits, primary retest, adjacent hypotheses, and controls. Copy the required reps, metric and denominator where applicable, observation window and tolerance, exposure floor, and decision rule. For a first batch without internal evidence, link relevant references and label the proposed test.

## To production and Analytics

**Standalone output** — Give a readable result with the fields below. Include a JSON packet when a downstream skill will consume it or the user asks for it. The [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json) show the transport format.

**Channel output** — Use batches/<ID>/plan.md with **Objective**, **Pillars**, **Slots**, and **Measurement**, or the agreed editor handoff. Keep the project's existing IDs and conventions. Name each slot's group, controls, source, status and outstanding dependency. Keep deferred slots visible and identify which comparisons can be judged. Give Analytics the group and pair mapping, the owners for logging actual publication and collecting comparable snapshots, and the preserved decision rule.

## Ready packet fields

- `objective` names the channel goal and the decision or change this handoff supports.
- `slots_or_assignments` identifies the work and its owners. Give the full assignment details in the readable handoff.
- `dependencies` identifies required inputs and summarizes timing or capacity constraints.
- `measurement` captures the batch decision rule, workflow success measure, or editor trial review point.
- `acceptance` records what the approver can observe to accept the work.

Include version 1, kind production-systems, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Ready means this skill’s handoff is usable for its stated purpose. Downstream recipient is production owner and contributors.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled registry](contracts.json) to verify the v1 packet. Check the evidence and assignments separately.
