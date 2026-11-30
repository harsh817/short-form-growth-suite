---
name: video-analytics
description: Review a creator's published short-form results and choose an evidence-backed next-batch retest. Use for review-results.
---

# Video Analytics

Use [review-results](#review-results) to score the creator's own posts and choose what to retest. Route competitor outliers to $video-outlier-research and measured offer-completion friction to $video-funnels.

**Clarify at any stage.** Use the available evidence first. Ask one focused question about the unresolved fact most likely to change eligibility, the ranking, or the next test. For example, ask for the verified actual time of a disputed post that could take the lead. List other gaps with their exclusions and defer those questions. Keep the affected finding provisional and continue with verified rows. Keep the overall decision provisional if the answer could change it.

## review-results

1. **Start with the channel and its published reps.** Read AGENTS.md in channel mode. Use the goal, measurement settings, video briefs, and available dashboard or export. Match each snapshot to the same live post and verified actual publication time in the [Publishing handoff](references/input-output.md#from-publishing).
2. **Rank comparable results.** Use the [metric and cohort method](references/method.md#choose-the-metric-and-cohort). Use one platform, metric definition, and window. Report eligible posts, counts, baseline, and exclusions. Reuse agreed age, tolerance, and exposure floor. Use the seven-day ±24-hour proposal if the window is missing. With fewer than three eligible posts, report individual results and withhold cohort-based outlier labels. With no agreed floor, keep rates provisional and note if one more outcome would change the ranking.
3. **Study the strongest result.** Use 5× as a study flag and 10× as the preferred deep-dive heuristic on the selected metric. Compare the [strongest post with another relevant winner](references/method.md#compare-the-strongest-post-with-a-winner) when available. Inspect what the viewer saw, evidence of audience fit, and plausible competing explanations before choosing what to repeat.
4. **Hand off the next decision.** Use the [retest method](references/method.md#design-the-next-test) and [handoff](references/input-output.md#to-production). Specify the change, controls, number of reps, observation age, exposure floor, and success threshold. Use `draft` for provisional findings and `needs_input` when missing evidence blocks the requested decision. Give the exact next action.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Goal and metric | What should this batch improve: relevant reach, follows, sign-ups, or another outcome? |
| Comparable observations | Can you share the same-age snapshots for these posts, with actual publication times? |
| Reliable counts | What were the raw outcomes and exposure counts, and how were they measured? |
| Testable difference | Which creative choice changed, and did the audience, offer, or distribution change too? |

Use the [worked course examples](examples/second-niche.md) for score selection, winner comparison, and batch allocation.

## diagnose-growth

Route to $video-growth. Supply the existing channel and mode, goal, batch ID, platform, eligible period or post age, baseline, counts, audience-fit evidence, and exclusions where available.

## Termination contract

From the skill directory, run the command for the requested saved handoff.

```text
python scripts/check_handoff.py "<batch-packet>" --kind analytics --require-ready
```

Exit 0 confirms the v1 packet checks. Apply the [editorial checks](references/quality-checks.md) before marking the decision ready. Fix a nonzero result. For a useful draft or needs-input packet, omit `--require-ready` and record the exact next action. Use the [fixture table](references/input-output.md#verification-fixtures) and [prompt shortcuts](assets/prompts.md).
