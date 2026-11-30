---
name: video-growth
description: Diagnose where short-form channel growth is slowing and choose one evidence-backed experiment or measurement check. Use for diagnose-growth.
---

# Video Growth Diagnosis

Locate where qualified reach, profile discovery, or follow conversion is slowing. For a published-batch scoring or winner-teardown request, hand off to $video-analytics with the available context and stop the growth workflow. Route measured offer-completion friction to $video-funnels with the evidence.

**Clarify at any stage.** If missing or conflicting evidence could change the stage or test, ask one focused question about the highest-impact gap. Keep the affected diagnosis provisional and continue with verified evidence. If the key transition cannot be measured yet, give one diagnostic and state what each possible result would support.

1. **Read the goal and evidence.** In channel mode, read AGENTS.md, the channel goal, available publishing and measurement records, the profile and CTA path, and the [Analytics handoff](references/input-output.md#from-analytics). Accept equivalent evidence in a standalone brief. For a tracked business offer, check attributed conversion or revenue efficiency before recommending more reach.
2. **Trace the measured paths.** Use the [stage comparison](references/method.md#locate-the-slowdown) to compare raw counts and explicit denominators with their own baseline. Keep direct follows and direct CTA actions separate from profile-driven transitions. Name a likely bottleneck only when the evidence distinguishes it from the closest alternative.
3. **Choose one action.** Use the [stage-specific levers](references/method.md#choose-one-growth-lever) for a supported diagnosis. If a key fact cannot be recovered, name two plausible explanations and the smallest check that would separate them. For offer completion, give Funnels the counts, mature window, attribution and competing explanations.
4. **Deliver the [decision](references/input-output.md#decision-and-handoff).** Give one change or check, baseline, controls, metric, observation window, minimum sample, and a success rule. Use `draft` for a provisional recommendation and `needs_input` when essential evidence blocks the requested diagnosis. A separately requested measurement plan can be ready while the diagnosis remains open.

| Readiness check | Resolve only if it changes the decision |
|---|---|
| Goal and audience | Which outcome matters? What shows the attention is on target? |
| Stage and attribution | Which transition changed in comparable observations? Can the count be linked to that path? |
| Test | What single change can be made? Can the team observe the result at a usable sample size? |

Use the [course examples](examples/second-niche.md) and [prompt shortcuts](assets/prompts.md).

## Termination contract

From the skill directory, check an intended ready packet.

```text
python scripts/check_handoff.py "<growth-packet>" --kind growth --require-ready
```

Exit 0 confirms the v1 fields and ready status. Apply the [editorial checks](references/quality-checks.md) to the diagnosis or measurement plan. For a useful draft or needs-input packet, omit `--require-ready` and record the exact next action.

| Fixture | Expected result |
|---|---|
| [Simulated growth test](examples/b2b-qa.json) | Exit 0 |
| [Growth packet missing measure](examples/invalid-growth-missing-measure.json) | Exit 1 with `growth.measure requires a nonempty string.` |
