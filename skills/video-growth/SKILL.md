---
name: video-growth
description: Diagnose where a short-form channel loses intended viewers, profile visits, or follows, and plan one targeted growth test or measurement diagnostic.
---

# Video Growth

Find where the intended viewer stops and choose one test. Route published-batch scoring to $video-analytics and measured offer-completion friction to $video-funnels.

1. **Read the channel first.** Use the goal, recent comparable results, publishing records, profile, and CTA path. In a channel project, read AGENTS.md and relevant records for the requested channel ID. Use available dashboards or exports. Reuse evidence before asking one question about the gap that most changes the decision.
2. **Locate the slowdown.** Compare the same platform and comparable periods. Use the [diagnostic method](references/method.md#locate-the-slowdown). Call a stage a likely bottleneck when the evidence distinguishes it from the nearest alternative. Label proxies and missing counts. If a key step is unmeasured, name two plausible explanations and the smallest check that could distinguish them.
3. **Choose one action.** Use the [growth levers](references/method.md#choose-one-growth-lever) when evidence favors a stage. Otherwise give a measurement diagnostic. When business viewers reach the offer and completion weakens, pass the stage, counts, time window, and competing explanation to $video-funnels.
4. **Hand off the decision.** Use the [output contract](references/input-output.md). Give the goal, evidence and limits, one change, controls, metric, window, minimum sample, and success rule. Use the channel baseline when available. If it is missing, establish it in a measurement diagnostic. Use `draft` for a provisional recommendation and `needs_input` when essential evidence blocks the requested diagnosis. Give an actionable next step.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Goal | What should improve next: on-target reach, follows, or a business outcome? |
| Audience fit | What evidence shows these viewers are the people you want to reach? |
| Where viewers stop | Over the same period, what do we know about views, profile visits, follows, and the intended action? |
| Feasible change | Which one thing can you change while keeping the other conditions reasonably stable? |

```mermaid
flowchart TD
    A["Read the goal and trace the measured viewer path"] --> B{"Can the evidence locate the slowdown?"}
    B -->|No| C["Choose one check that separates the likely explanations"]
    B -->|"Low or off-target reach"| D["Test one topic, angle, or distribution change"]
    B -->|"Relevant views but few visits"| E["Test one reason to visit"]
    B -->|"Relevant visits but few follows"| F["Test one reason to follow"]
    B -->|"Offer visits hold but completions fall"| G["Hand the evidence to video-funnels"]
    C --> H["Specify metric, window, minimum sample, and decision rule"]
    D --> H
    E --> H
    F --> H
```

Use the [worked examples](references/method.md#worked-examples), [worked cooking example](examples/second-niche.md), and [prompt shortcuts](assets/prompts.md) when useful.
