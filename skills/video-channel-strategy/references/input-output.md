# Channel Strategy handoff

**Input** — Business goal, revenue path, current offer or none, expertise and capacity, and available measurement. Use the matching channel brief and approved decisions when available.

**Output** — One readable decision with the fields below. Add a short evidence note explaining what was observed or still needs checking, and one question for the first review that could change a decision. In a confirmed project, record the packet in `strategy.json` at the project root. Give Positioning the current channel ID and mode, goal, game, content job, exact metric, measurement basis and plan, and constraints.

| Field | Meaning |
|---|---|
| business_goal | Primary business outcome the content supports. |
| content_game | One of the five strategy IDs in the bundled registry. |
| decision_rationale | Why it fits and what would make the nearest alternative fit. |
| content_job | What the content does for the viewer and business. |
| primary_metric | One observable measure with its unit or count. |
| measurement_basis | direct or proxy. |
| measurement_plan | Definition, source and window. Include denominator, attribution, or proxy limits when applicable. |
| constraints | Capacity, proof, and measurement assumptions that affect the decision. |

Use v1 kind channel-strategy with subject_id, mode, and status. For a draft or needs_input packet, include an actionable next_action. In standalone use, deliver the readable brief in chat and include a packet when requested. See the [blank template](../assets/handoff.json) and [registry](contracts.json).

## Verification fixtures

Run the exact command in the [termination contract](../SKILL.md#termination-contract) on each fixture.

| Fixture | Expected |
|---|---|
| [Valid authority-building choice](../examples/b2b-qa.json) | Exit 0 |
| [Invalid strategy ID](../examples/invalid-game.json) | Exit 1 with channel-strategy.content_game must be one of |
| [Missing primary metric](../examples/invalid-metric.json) | Exit 1 with channel-strategy.primary_metric requires a nonempty string |

Compare the [authority and qualified-attention cases](../examples/b2b-qa.md) and the [fandom and product cases](../examples/second-niche.md) to check the editorial decision. The JSON fixtures exercise the packet contract.
