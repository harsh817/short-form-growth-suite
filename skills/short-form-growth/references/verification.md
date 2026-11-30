# Coordinator verification

## Deterministic checks

From the suite source directory, build into a fresh temporary location.

```powershell
python -B -m unittest discover -s tests
$suiteStage = Join-Path $env:TEMP ('short-form-verification-' + [guid]::NewGuid())
python -B scripts/bundle.py "$suiteStage"
python -B -m unittest discover -s "$suiteStage/short-form-growth/tests"
```

The staged coordinator contains the fixtures and generated contracts used by its nested tests. The packaged replay checks three practice reps, the first ten-video batch, and the next batch. Use the source tests for the package, router, and packet regressions. Count the coordinator and 14 specialists. Verify manifest hashes, local links and anchors, and the standalone and bundled copies with the same instructions and contract definitions for their supported kinds.

## Expert route and handoff matrix

Use the [command table](../assets/prompts/commands.md) and the [project contracts](contracts.md). For a behavioral rehearsal, pass the actual output of each expert to the next. Carry one original representative video through the following gates. Use clearly labeled simulation records for the rest of the cohort.

| Expert | Route or decision | Accept the handoff when |
|---|---|---|
| Channel Strategy | `plan-strategy`, or launch without an approved strategy | The channel ID, business goal, content job and measurable outcome are explicit. |
| Positioning | Launch after Strategy, or a positioning-only request | The strategy and measure survive. One viewer, promise, and research filter are usable. |
| Outlier Research | `find-references` | Source and comparability are explicit. An inspiration keeps its evidence label. |
| Format Designer | `choose-format` | The format is shootable, with an ordered payoff and an identified reference. |
| Idea Developer | `develop-idea` | The approved structure, viewer problem, payoff, and usable evidence carry forward. |
| Hook Writer | `write-hooks` | The spoken, visual, and text opening uses proof the body can deliver. |
| Scriptwriting | `write-script` | The script preserves the approved opening, idea and hook IDs, and required evidence. |
| Recording | `prep-shoot` or raw-take `audit-video` | The source ranges, inspected tracks and pending pickups are explicit. |
| Editing | Cut `audit-video` or `render-cut` | The actual reviewed export and its verification scope are identified. |
| Publishing | `prep-post`, `schedule-post`, `publish-post` | The confirmed state comes from evidence. Keep scheduled and actual publication times separate. |
| Analytics | `review-results` | Comparable outcomes, exclusions, and a measurable retest are recorded. |
| Growth Diagnosis | `diagnose-growth` | The suspected stage is backed by matching counts, or one diagnostic can separate the alternatives. |
| Funnels | `design-funnel` or an attributable completion drop | The CTA, launch checks, confirmed event, source, denominator, and window carry forward. |
| Production Systems | `plan-first-reps`, `plan-next-batch`, `brief-editor` | The group and control allocation fits capacity and preserves the approved decision rule. |

## Fresh runs and edge cases

1. Use a separate disposable simulation project per run. First expose the staged standalone packages. Then limit specialist reads to the staged coordinator's bundled entry points. Capture the expected route, observed entry-point path, source and output artifacts, verdict, and stopping point. Treat a self-reported path as a claim until file-read or loader evidence confirms it.
2. Rehearse explicit deliverables, an inaccessible channel, an approved format reused for ideas, and an evidence-supported slowdown on an existing channel. Supply a late material conflict and require one focused question. Resume from saved records in a fresh session and continue eligible independent work when another item waits.
3. Revise an approved premise, proof or hook. Verify stale downstream handoffs are held for recheck and the shipped publication record is preserved. Test draft, scheduled, and live records, including a live post without actual time. Confirm only verified actual time enters age-based analysis. Label media reviews by tracks and inspection performed.
4. Give Production a capacity shortfall. Preserve complete primary pairs and defer a complete exploratory group where possible. Confirm that Analytics can apply the same rules for a pass, a failure, and an inconclusive result from the saved allocation.

Report package verification, observed behavioral handoffs, and automatic skill selection separately. Credit automatic selection only when runtime evidence identifies the loaded skill. Use local or simulated media and release evidence for these checks. Install the coordinator only after verifying staging.
