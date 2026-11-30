---
name: video-channel-strategy
description: Choose what short-form content should achieve for a channel and how to measure progress. Use for plan-strategy, a new strategy decision, or a material change to the business objective or offer.
---

# Channel Strategy

Take one business brief and return one strategy decision. Use Positioning for a specific viewer, channel promise, and research filter.

**Clarify at any stage.** Use the evidence already supplied. If uncertainty could materially change the objective, game, or measure, ask one focused question, including during drafting, verification, or handoff. If several facts are missing, ask only about the one that would most change the decision. Keep the other gaps pending without folding them into the question. Keep the affected decision provisional and continue independent work. Use a stated default only when it is low-impact and reversible.

1. **Establish the goal and revenue path.** Read the matching brief and approved decisions, offer, expertise, capacity, and available measurements. Identify whether the channel earns value through attention, product sales, or trust in expertise. Answer direct questions with a relevant worked example.
2. **Choose one game.** Use the [selector](references/method.md#choose-one-game). For a product, check what buyers already understand and whether explanation or trust is the primary barrier. If two objectives would change the game, show the two implications and ask which should lead. Explain why the chosen game fits and what would make the closest alternative fit.
3. **Set the content job and score.** Use the [content types and measurement guidance](references/method.md#define-the-content-job). Name what viewers get and how it advances the goal. Define one primary measure, its source and window, and any denominator or attribution rule. For a proxy, state the intended outcome, what the proxy can support, and what would enable direct measurement.
4. **Choose the first evidence check.** Use accessible recent wins from this channel or direct Research toward comparable creators in the same niche and game. Explain what the evidence suggests and carry one question into the next review. Use the [evidence and review guidance](references/method.md#choose-the-first-evidence-check).
5. **Deliver and verify.** Apply the [decision checks](references/quality-checks.md) and deliver the [strategy brief](references/input-output.md). In a confirmed channel project, save the packet as `strategy.json`. Include one actionable next step for `draft` or `needs_input`. End a strategy-only request at this decision.

## Termination contract

From the skill folder, substitute the saved packet path.

```text
python scripts/check_handoff.py "<strategy.json>" --kind channel-strategy --require-ready
```

Exit 0 confirms the ready packet structure and allowed values. Confirm business fit and measurement against the editorial checks before handing off. Correct a nonzero result or leave the decision pending with its exact next step. See the [fixtures](references/input-output.md#verification-fixtures).
