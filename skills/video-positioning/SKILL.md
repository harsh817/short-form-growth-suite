---
name: video-positioning
description: Start, clarify, or revise a short-form channel's target viewer, credible promise, and research filter. Use for target authority statements and positioning briefs.
---

# Video Positioning

Choose one viewer, one recognizable problem, and one promise the creator can deliver repeatedly. A brief is **ready for research** when an outlier researcher can tell why a reference fits and why another misses.

**Clarify at any stage.** Use the evidence already supplied. If a gap or conflict could change the viewer, promise, proof, or research filter, ask one question about the most consequential unresolved fact, including during drafting, verification, or handoff. If two viewers remain plausible, show how the promise changes for each before asking. Keep the affected decision provisional and continue independent work. Use a stated default only when it is low-impact and reversible.

1. **Choose the scope.** Answer direct questions first with a relevant [course example](examples/b2b-qa.md). Use supplied context and relevant project records. For a statement-only request, return “I help [who] with [what] to accomplish [outcome]” filled in when those parts are clear. A [bio-only request](references/method.md#bio-on-request) ends at the bio.
2. **Start from the offer, audience, or demonstrated experience.** Read the matching [Channel Strategy handoff](references/input-output.md#channel-strategy-input) when supplied. Preserve the goal and exact metric. Use the game, content job, and constraints to frame the promise. Then choose a [starting point and niche](references/method.md#choose-the-starting-point) that make the help more useful to a recognizable viewer.
3. **Find the viewer's obstacle.** Use customer evidence first. Find what one viewer wants, what they have tried, and what stops them at a recognizable moment. If evidence is thin, use the [chair test](references/method.md#when-customer-evidence-is-missing) and mark what to validate. A selected, testable hypothesis can be ready for research. Competing directions stay provisional.
4. **Write the promise and check repeatability.** Map the viewer's steps, rank the pains, and derive two or three [recurring directions](references/method.md#turn-the-viewers-journey-into-content). Write the authority statement. Check what the creator can demonstrate repeatedly with their proof and capacity. Keep optional style decisions provisional as needed. Use the [full worksheet](references/method.md#build-the-worksheet) when requested.
5. **Hand off the brief.** Apply the [readiness checks](references/quality-checks.md) to the exact [readable brief](references/input-output.md). Include a fit and a same-topic near miss, explain their viewer jobs, and apply the rule to a third concept. If a material decision remains open, say what would settle it and keep the affected handoff provisional. Preserve unrelated project work.

Use the [course examples on distinctiveness and bios](examples/second-niche.md) for calibration and the [prompt shortcuts](assets/prompts.md) when asked for a starting prompt. Route reference searches to `$video-outlier-research`, script drafting to `$video-scriptwriting`, and batch planning to `$video-production-systems`.

## Termination contract

For a saved packet intended to be ready, run this from the skill folder and substitute the actual packet path.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind positioning --require-ready
```

When the positioning brief uses a Strategy packet, append `--upstream "<strategy.json>"` to check the shared channel ID, mode, upstream readiness, and exact primary metric. Exit 0 confirms packet readiness and the requested structural or linkage checks. Hand off to research once the readable brief also passes the editorial checks, including its fit and near miss. On a nonzero exit, resolve the reported error before handing off as ready. If a material decision remains open, record an actionable next step and keep the handoff provisional.

To verify this check, use the same command with each fixture.

| Packet | Expected result |
|---|---|
| [Valid example](examples/b2b-qa.json) | Exit 0 |
| [Ready packet without a trigger](examples/invalid-missing-trigger.json) | Exit 1 with `positioning.trigger requires a nonempty string.` |
| [HR positioning](examples/hr-positioning.json) with [HR Strategy](examples/hr-strategy.json) | Exit 0 with the upstream argument. |
| [Changed primary metric](examples/invalid-strategy-metric.json) with the same HR Strategy | Exit 1 with `primary_metric differs from upstream channel-strategy.` |

Use the [synthetic HR regression brief](examples/hr-positioning.md) to rehearse Strategy linkage and late clarification.
