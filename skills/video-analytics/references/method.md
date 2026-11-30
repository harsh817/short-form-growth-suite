# Analytics and experiments

## Choose the metric and cohort

- Start with the stated channel goal. For a tracked business efficiency goal, use attributed conversions or revenue divided by views and report units per 1,000 views. For follower efficiency, use attributable follows per 1,000 views where available. Show totals alongside rates. For a reach goal, use the declared platform measure such as raw views or unique reach. Keep audience fit separate. If the desired outcome is unavailable, label a fallback metric as a proxy and state what would confirm progress.
- Use the same platform, metric definition, channel batch, and age window. Compute age from actual publication and observation times. Select one comparable snapshot per post, nearest to the target age when multiple qualify. Prefer the earlier age when distances tie. Exclude mismatched rows with reasons. Keep paid or otherwise atypical distribution visible and separate it if it makes results materially incomparable for the stated goal.
- Use the channel's baseline rule when specified. Otherwise report the eligible cohort median for the declared metric and disclose how it was calculated. Apply the [readiness checks](../SKILL.md#readiness) before calling a post an outlier. A missing numerator has no rate. A measured zero with positive exposure has a zero rate. A zero or missing baseline earns no multiplier. Use absolute results and stated thresholds where a multiplier is unavailable.
- Where a view floor has not been agreed, flag if adding one outcome to a post would change a relevant rank or turn a tie into a lead. Keep resulting rankings provisional. If a decision depends on thin data, name the missing count, snapshot, cohort size, or agreed exposure floor that would let the creator make it. The existing workflow CLI reports efficiency by views. Use a suitable calculation for a different declared metric.

## Compare the strongest post with a winner

Review a completed batch of ten by default. Use the actual agreed batch size and note immature posts. Rank the selected outcome first. Treat 5× as a study flag and 10× as the preferred deep-dive heuristic, each relative to the stated positive baseline. Prefer the strongest eligible post and the closest relevant winner available, even if they have different secondary metrics. When no comparable winner exists, describe the strongest post on its own and state the limit. Scan weak posts for obvious issues such as an off-target premise, unclear hook, hard-to-follow explanation, or slow pace.

Record the strongest post and comparison IDs. For each row, note what matched, what differed, and what is unknown.

| Compare | Evidence to record |
|---|---|
| Viewer, format, and idea | Intended viewer, actual audience-fit evidence, format, topic, seed or angle, and specific substance. |
| Opening and story | Spoken, visual, and text hook. Beat order, speed to value, tension and release, and payoff. |
| Delivery and action | CTA and offer, visual layout, A-roll and supporting elements, editing pace, and distribution or exposure differences. |
| Audience response | Retention and comments that support an interpretation or offer another explanation, such as a factual error or unusual argument. Treat shares, saves, likes, and comments as supporting signals unless one is the declared outcome. |

Base the first retest on the full winning combination when several choices differ. Treat a shared feature as a hypothesis. Use a matched control to test one component separately.

## Design the next test

1. Use the teardown to choose what to retain, vary, and hold back. Link supporting and contrary IDs. One breakout earns a candidate for retest. If there is no credible internal winner, use relevant external research as inspiration and keep its performance separate from the channel's evidence.
2. For a close replication, keep the winning combination as similar as practical. To learn about one component, name the variant and a control that differ on the intended choice. Record the same audience, offer, CTA, or other relevant controls. For a ten-video batch, use about a third for a credible candidate and preserve room for two nearby tests. If the evidence offers no convincing candidate, use the next batch to test plausible approaches.
3. Predeclare the metric, comparison baseline, window, required exposure, number of reps, and exact success threshold. Tie the threshold to the channel's usual performance and the change worth acting on. When there is no approved rule, give a concrete proposed rule and label its assumptions. If comparable evidence fails the rule, record the failure and its limits. Changed conditions go in the evidence notes. Allocate more slots when a comparable retest meets the rule.
4. Record supporting and contrary IDs, signal strength, follow-up, and attribution limits. Report downstream business impact when the necessary attribution window has matured.

## Worked examples

| Source | Decision to apply |
|---|---|
| **Lawnmower seller.** People with lawns are prospective buyers. Apartment residents without lawns can inflate reach without serving this goal. | Set the business goal and check audience fit before interpreting views. |
| **Basil-planting clip.** The illustration shows someone sending a gardening video to a friend. | Sends can explain relevant discovery. Sends per person reached and sends per view use different denominators. |
| **[Email conversions, winner comparison, and test groups](../examples/second-niche.md).** | Use the instructor's arithmetic and batch examples to choose what to score, study, and repeat. |
