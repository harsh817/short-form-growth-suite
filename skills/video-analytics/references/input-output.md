# Video Analytics handoff

**Input** — Channel goal, platform, batch or post IDs, metric definition and denominator, dated observations, and creative briefs. Use available project and publishing records first. Separate observed data, user-supplied detail, assumptions, and examples.

## From Publishing

In a channel project, match each snapshot to the video ID and the relevant platform block under **Published** in `videos/<ID>/publish.md`. Check the account and post URL against the export or dashboard source when available. For standalone work, accept equivalent verified post and timing evidence.

| Publishing evidence | Analytics treatment |
|---|---|
| Verified live post and matching `Published at:` timestamp with offset | Compute age from actual publication to the snapshot time. Apply the agreed age window. |
| Draft, ready to post, or scheduled | Exclude from age-based scoring. Record what confirmation is needed. |
| Live post without actual time | Keep the URL and descriptive metrics if useful. Ask for actual time when it would change the decision. |
| Different post, account, or conflicting actual timestamps | Isolate the row and reconcile the underlying records. Keep the unaffected cohort usable and the overall decision provisional when it could change. |

An observation time or a scheduled slot cannot establish publication time. Accept equivalent timestamps with different offsets when they represent the same instant. Use the existing workflow's snapshot scoring for rates per 1,000 views. Label separate calculations when the metric uses a different denominator.

## To Production

**Readable output** — State the goal, comparison metric, age/tolerance, exposure floor, eligible posts, raw counts, ranking or individual scores, baseline, and exclusions. Trace the candidate to supporting and contrary post IDs and explain evidence limits. The next test names the change, controls, reps, observation age, exposure floor, and success threshold. Use the [readiness checks](../SKILL.md#readiness) to decide what stays provisional.

**Channel output** — Use batches/<ID>/review.md and learnings/patterns.md. Preserve channel IDs, existing headings, and unrelated observations. Distinguish a retest candidate from a repeated result in pattern records. Include the existing v1 JSON packet if requested or needed for next-batch planning. See the [template](../assets/handoff.json).

For next-batch planning, label the recommended retest separately from adjacent hypotheses. Include the linked post IDs and the combination to keep, the variation, planned reps, and an explicit result that earns more slots. Production fits the groups to capacity.

For a channel slowdown, pass the review to $video-growth with the channel ID, batch ID, mode, and evidence limits. Keep unavailable profile visits or attribution explicit.

## Ready packet fields

- `cohort`
- `score`
- `interpretation`
- `next_test`
- `limits`

Include version 1, kind analytics, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. A ready packet supports its stated decision.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled registry](contracts.json) to check the v1 packet. Review the evidence and decision separately.

## Verification fixtures

| Fixture | Kind | Expected result |
|---|---|---|
| [Batch review](../examples/b2b-qa.json) | analytics | Exit 0 |
| [Batch review missing its next test](../examples/invalid-analytics-missing-next-test.json) | analytics | Exit 1 with `analytics.next_test requires a nonempty string.` |
