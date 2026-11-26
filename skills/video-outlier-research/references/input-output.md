# Video Outlier Research handoff

**Input** — Use the positioning brief or equivalent viewer and problem, research request, production constraints, and any supplied platform, links, or counts.

**Readable shortlist** — In chat or the existing project `research/summary.md`, use `Watchlist`, `References`, and `Evidence limits`. Use the [readiness checks](quality-checks.md) before handing it off. For a direct question, answer at the requested scope.

| Section | Include |
|---|---|
| Watchlist | Creator links and who each serves when building or refreshing a list. In a project, also use the existing `research/watchlist.csv` columns without changing their order or unrelated rows. |
| References | For each pick, the original link or locatable supplied record, audience fit with a reason, performance label, and one feasible creative choice to test. For a reported ratio, include candidate views, observation date or age, comparison posts, their ages and counts, baseline method, and ratio. |
| Evidence limits | Distinguish observed, user-supplied, and simulated data. Note missing comparisons, paid distribution status, scope shortfalls, and the next evidence to collect if relevant. |

Include v1 JSON alongside the readable shortlist when requested or consumed by a downstream workflow. Use the [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json). Item-level evidence lives in the readable shortlist.

## Ready packet fields

- `cohort`
- `observation`
- `baseline`
- `pattern`
- `evidence_limit`

Include version 1, kind outlier-research, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Use `next_action` for draft and needs_input. Where the comparison is unavailable, say what is missing in `baseline` and `evidence_limit`. A qualitative shortlist can be ready for creative study. See the [readiness checks](quality-checks.md). The shortlist goes to format selection.

Validate a saved packet with:

```powershell
python scripts/check_handoff.py "<packet-path>" --kind outlier-research --require-ready
```

Run from the installed skill folder or use an absolute script path. Use the [bundled contract registry](contracts.json) for field names and data types. Apply the editorial checks to the substance and report missing facts. The validator checks structure and linked IDs.
