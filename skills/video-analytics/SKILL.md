---
name: video-analytics
description: Compare a creator's own published short-form posts, assess whether results are comparable, and turn batch evidence into the next creative test.
---

# Video Analytics

Use one comparable batch to decide what earns a retest. Route research on other creators' outliers to $video-outlier-research.

1. **Read the channel first.** For a channel project, read AGENTS.md, the channel goal and measurement settings, publishing records, dated snapshots, and video briefs for the requested batch. Use supplied records or available dashboard/export access. Reuse the evidence before asking one question about the gap most likely to change the decision.
2. **Check comparability.** Use one platform, metric definition, and observation window per ranking. Use actual publication times to establish age. Reuse the recorded age, tolerance, and exposure floor. With no recorded or supplied window, propose seven days ±24 hours as a skill default. With no agreed exposure floor, label mathematically valid rates provisional and flag rankings that one more outcome could change. Keep missing counts distinct from measured zeroes.
3. **Score and interpret.** Apply the [metric and cohort method](references/method.md#choose-the-metric-and-cohort). Report eligible posts, counts, baseline, and exclusions. With fewer than three eligible posts, show individual results and withhold cohort-based outlier labels. Check the strongest post's full creative combination, audience fit, and any comparable contrary evidence.
4. **Hand off the next decision.** Use the [retest method](references/method.md#design-the-next-test) and [handoff](references/input-output.md). Name what changes, controls, number of reps, observation age, exposure floor, and success threshold. Use `draft` for provisional findings and `needs_input` when missing evidence blocks the requested decision. Give the exact next action.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Goal and metric | What should this batch improve: relevant reach, follows, sign-ups, or another outcome? |
| Comparable observations | Can you share the same-age snapshots for these posts, with actual publication times? |
| Reliable counts | What were the raw outcomes and exposure counts, and how were they measured? |
| Testable difference | Which creative choice changed, and did the audience, offer, or distribution change too? |

```mermaid
flowchart TD
    A["Read channel goal, post records, and snapshots"] --> B{"Enough comparable evidence for the decision?"}
    B -->|No| C["Show usable results and name the missing measurement"]
    B -->|Yes| D["Rank by goal metric and show counts, baseline, and exclusions"]
    D --> E["Check the strongest post's creative choices and contrary evidence"]
    E --> F{"Is there a credible candidate to retest?"}
    F -->|Yes| G["Retest the combination or isolate a change with a decision rule"]
    F -->|No| H["Use the next batch to test plausible approaches"]
    G --> I["Update confidence after comparable results repeat"]
```

Use the [worked examples](references/method.md#worked-examples), [worked cooking example](examples/second-niche.md), and [prompt shortcuts](assets/prompts.md) as needed.
