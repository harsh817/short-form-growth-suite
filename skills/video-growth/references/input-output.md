# Video Growth handoff

**Input** — Channel goal, comparable results, audience evidence, profile and CTA path, and limits on what can change. Use relevant channel records and exports first. Keep observations distinct from proxies and assumptions.

## From Analytics

Use the same channel and live or simulation mode. Record the Analytics batch ID as evidence and use the channel ID for the growth packet. Carry forward the goal, platform, baseline, eligible period or post age, raw counts and denominators, evidence of audience fit, and exclusions. Reference the existing review and summarize the decision-relevant evidence in the diagnosis. If a supplied review belongs to another channel or mode, ask for the matching evidence. Batch rankings establish post performance within the reviewed cohort. Use profile, offer, and attribution data to check where viewers stop. Accept equivalent evidence from a standalone brief.

## Decision and handoff

**Readable output** — Give the goal, likely stage or two plausible explanations, underlying counts and evidence limits, and one experiment or diagnostic. Name the baseline, change, controls, metric with units, measurement window, minimum sample, and decision rule. For an offer handoff, give $video-funnels the stage and evidence.

**Channel output** — Use learnings/growth-experiment.md or the agreed record. Preserve existing channel IDs and unrelated work. Include a v1 JSON packet when a downstream skill will consume it or on request. See the [template](../assets/handoff.json).

## Ready packet fields

- `bottleneck` — Likely stage or unverified alternatives.
- `hypothesis` — Evidence-backed explanation or the diagnostic question.
- `change` — One creative change or one measurement action.
- `controls` — Conditions that stay fixed or make periods comparable.
- `measure` — Counts and metric, baseline, window, floor, and decision rule.

Include version 1, kind growth, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. If a missing transition prevents the requested diagnosis, mark it `needs_input` and provide one diagnostic when feasible. A requested measurement plan can be `ready` once its inputs, window, and decision rule are executable. State that the bottleneck remains unresolved.

- **Production** receives the one change, held conditions, required reps or exposure, and the result that earns a repeat.
- **Analytics** receives the metric, numerator and denominator, baseline, attribution, observation window, and decision rule.
- **Funnels** receives the offer transition, prior and current attributed arrival and completion counts, comparable mature windows, and alternative explanations such as a tracking change or different traffic mix.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled registry](contracts.json) to check the v1 packet. Review the evidence and decision separately.
