# Input and output contracts

| Record | Contract |
|---|---|
| strategy.json | Optional v1 channel strategy decision. Pass its current goal, game, content job, measure, and constraints to Positioning during setup. |
| channel.md | Positioning, Audience, Outcome, Platform, Measurement, Resources. Record assumptions and any explicit approval boundaries. |
| research/summary.md | Watchlist, References, Evidence limits. Use observation dates, creator baseline window, raw data and provenance. Distinguish an observed outlier, an adjacent creative reference, and a simulated fixture. |
| Video brief | Stable video ID, Goal, Evidence, Creative choices, Hypothesis. Record the 11 creative choices, decisive proof, promised payoff and any video-specific constraints. |
| Script | Timeline, Payoff, CTA. Include spoken lines and visual/text cues, including the first simultaneous hook package. |
| Production | Setup, Shot list, Edit direction, Footage, Export, Review. Live footage/export use one line per verified asset in the form Path: assets/name.ext relative to the video folder. Simulated Footage and Export sections begin SIMULATED:. |
| Publishing | Package, Destination, Published. Use Status: draft, ready to post, scheduled, or live. A live record has separate URL: and Published at: lines. Use an ISO 8601 timestamp with offset. Start each cross-post record with Platform:. Simulation Published begins SIMULATED:. |
| Batch plan | Objective, Pillars, Slots, Measurement. Enumerate each registered video ID with format, premise and one primary test variable. |
| Batch review | Cohort, Score, Interpretation, Next batch. Link an input snapshot and its score. Add a matching batch heading in learnings/patterns.md with support, caveats and retest. |

## Analytics CSV

Exact header:

```csv
video_id,platform,published_at,observed_at,views,outcomes,metric,mode,source
```

Use ISO 8601 timestamps with offsets. Enter whole nonnegative views and a nonnegative outcome count or amount. Use one named metric per snapshot. Use integer values for count metrics. For revenue, include the currency in the metric key (for example revenue_usd) and use a single currency per cohort. Source identifies the export, attribution report or fixture. Capture actual zeroes as zero. Keep unobserved metrics absent. Platform and metric must match the channel plan.

The CLI rejects unknown IDs, the wrong project mode, invalid measures and conflicting snapshots. Snapshot identity is video, platform, metric and observation time. Rerunning the same import is safe. Use --replace after confirming an explicit correction. Preserve raw exports separately when they are needed for audit. Keep one publication per video and platform. A repost used as a separate experiment gets its own video ID.

The score command selects the eligible observation closest to the target age for each video, with an earlier observation winning ties. It applies the minimum view floor to that observation, ranks eligible videos by outcomes per 1,000 views, and reports the cohort median and the multiple of that median where defined. Report exclusions and raw counts. Use age, minimum views, and a metric set before judging the batch. Select a historical baseline only when it comes from an appropriate cohort and state how it differs from the CLI's batch median.

## Project changes

Use the CLI for transitions. Simulation and live projects are distinct. Save revised artifacts under their stable IDs. If an upstream choice changes after publication, record what actually shipped in the original brief and open a follow-up test for the proposed change. Markdown templates contain empty instructional comments so a placeholder alone cannot satisfy validation.
