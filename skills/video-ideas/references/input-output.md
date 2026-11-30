# Video Ideas handoff

**Input** — A topic, problem, observation, premise, or proof can start the conversation. Use the [readiness checks](../SKILL.md#readiness) for what a finished idea requires. Reference links, past winners, and a chosen format are optional.

**Readable brief** — Give the viewer and situation, topic, one-line premise, central angle, supporting substance, exact payoff, and evidence notes. Use the [pre-script research brief](method.md#develop-the-selected-seed) for a developed idea. Name the decisive beat and anchor visual when applicable. State what the material shows and what the hook can promise. Label material available for the first frame separately from proposed pickups. For a shortlist, give specific seeds and the grounds for keeping or deferring them.

**Packet** — Include a v1 JSON packet when a downstream skill will consume it or the user asks for it. Put only the selected idea in the packet. Use `audience` for the viewer and situation, `substance` for the supporting material and central angle, and `proof_notes` for evidence details and limits. See the [template](../assets/handoff.json).

**Channel output** — Use videos/<ID>/idea.json and the Goal and Evidence sections of brief.md. Keep the project's IDs and conventions and preserve unrelated work. Keep an idea ID stable while the premise and proof remain equivalent. If they materially change, issue a new idea ID. The hooks skill reads idea.json and carries forward the idea ID and relevant evidence IDs.

## Idea packet fields

- `idea_id`
- `audience`
- `topic`
- `premise`
- `substance`
- `payoff`
- `evidence_ids` — a nonempty list of unique strings for a ready packet. Use IDs that locate the material carrying the proof.
- `proof_notes` — a nonempty list of strings for a ready packet. State what those records establish, their limits, and any visual availability that matters.

Include version 1, kind ideas, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action.

## When a format has been selected

Read the approved format, viewer job, beat order, treatment, and any dependencies from Creative choices or the supplied Format Designer handoff. Check the same video ID and mode when a packet is supplied. Name the beat that has to carry the proof. Keep the approved decisions as constraints on the idea. If the material cannot support the beat that delivers the payoff, explain the conflict, keep a combined handoff provisional, and ask Format Designer to review it. An idea-only request can still proceed when a new format decision is outside its scope. For Hooks, pass the exact readable brief and idea.json with the same video ID. Include the benefit the body can promise, the supporting evidence IDs, claim limits, and any material actually available for the first frame. Preserve the distinction between an available visual and a proposed pickup.

## Verification fixtures

Use the [termination commands](../SKILL.md#termination-contract) and the [bundled contract registry](contracts.json).

| Fixture | Kind | Expected result |
|---|---|---|
| [Selected idea](../examples/b2b-qa.json) | ideas | Exit 0 |
| [Indian HR idea](../examples/hr-idea.json) and [Format](../examples/hr-format.json) | ideas | Exit 0 with the upstream Format argument. |
| [Idea missing payoff](../examples/invalid-idea-missing-payoff.json) | ideas | Exit 1 with `ideas.payoff requires a nonempty string.` |
