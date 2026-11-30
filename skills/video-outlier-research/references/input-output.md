# Video Outlier Research handoff

**Input** — Use the readable Positioning brief or equivalent context. Reuse the viewer, triggering problem, fit and near miss, research scope, platform, geography, available links and counts, and production constraints. When available, use Channel Strategy to judge outcome alignment. The readable brief carries the filter and constraints that the Positioning packet does not.

**Readable shortlist** — In chat or the existing project `research/summary.md`, use `Watchlist`, `References`, and `Evidence limits`. Use the [readiness checks](quality-checks.md) before handing it off. For a direct question, answer at the requested scope.

| Section | Include |
|---|---|
| Watchlist | Creator links, who each serves, and a short account of the discovery window, query or routes tried, anchors, and any shortfall when building or refreshing a list. In a project, also use the existing `research/watchlist.csv` columns without changing their order or unrelated rows. |
| References | For each pick, the original link or locatable supplied record, audience fit with a reason, performance label, and the inspected range, beat, or excerpt supporting the observed format or technique. Include one feasible choice to test and its filming dependencies. For a reported ratio, include candidate views, date or age, comparison post links or record IDs, their ages and counts, sampling rule and exclusions, baseline method and value, and the calculation. |
| Evidence limits | Distinguish observed, user-supplied, and simulated data. Note missing comparisons, paid distribution status, scope shortfalls, and the next evidence to collect if relevant. |

Include v1 JSON alongside the readable shortlist when requested or consumed by a downstream workflow. Use the [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json). Item-level evidence lives in the readable shortlist.

## Ready packet fields

- `cohort`
- `observation`
- `baseline`
- `pattern`
- `evidence_limit`

Include version 1, kind outlier-research, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Use `next_action` for draft and needs_input. Where the comparison is unavailable, say what is missing in `baseline` and `evidence_limit`. A qualitative shortlist can be ready for creative study. See the [readiness checks](quality-checks.md). Pass the exact shortlist and any packet to Format Selection. The observed structure and dependencies should let it compare treatments without reconstructing the research.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled registry](contracts.json) for structural checks. Include the optional Positioning packet with `--upstream` when validating a linked shortlist. A material classification conflict stays provisional. For an unavailable comparison, a clearly labeled inspiration-only item can still serve a creative-study request.
