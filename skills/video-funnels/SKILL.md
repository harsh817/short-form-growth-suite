---
name: video-funnels
description: Choose or diagnose a short-form video's conversion path from CTA to purchase, booking, or signup, with attribution and launch checks.
---

# Video Funnels

Choose the shortest path the viewer is ready to complete. Route audience or profile drop-off to $video-growth and post package checks to $video-publishing.

1. **Read the channel first.** Use the channel goal, video payoff and approved CTA, offer, destination, and any growth or analytics handoff. In a channel project, read AGENTS.md and relevant records for the channel ID. Inspect the destination or dashboard when accessible. Ask one question about the gap most likely to change the path.
2. **Choose the path.** Use the [path selection guide](references/method.md#choose-a-path). Use a direct action when the offer is clear and the viewer is ready. When the viewer needs a useful step first, offer a resource that solves the same problem, deliver it, and add relevant follow-up where appropriate. Draft one exact CTA, the destination promise, and what happens after the viewer acts. For an existing path, identify the first measured drop-off and the smallest check that distinguishes likely causes.
3. **Define and verify.** Record source video, conversion event, denominator, and attribution window. Use the readiness checks below. State which launch checks were verified and which are pending. Get authorization before launching or making external changes, including tests that would create a real order, booking, or contact.
4. **Hand off.** Use the [output contract](references/input-output.md) for publishing and analytics. If an essential check or asset blocks the requested deliverable or launch, use `needs_input`. Use `draft` for a provisional design and give a concrete next action.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Goal and intent | What action should this video earn, and is the viewer ready to take it after watching? |
| Offer fit and availability | What will viewers receive, and where can they get it today? |
| Observable conversion | Can you tell which video drove the visit and whether it led to a completed action? |
| Drop-off, when diagnosing | Which step falls off: the click, arrival, or completion? |

**Review-ready** means the path, copy, and measurement plan can be reviewed. **Launch-ready** also requires a verified mobile destination, working delivery, booking, or checkout as applicable, plus required tracking and consent checks. Record supporting evidence and pending items. A verified launch-ready design does not establish activation.

```mermaid
flowchart TD
    A["Start with the video payoff and one conversion goal"] --> B{"Is the offer clear and the viewer ready to act?"}
    B -->|Yes| C["Use a direct purchase, booking, or signup"]
    B -->|"They need a useful step first"| D["Offer a resource that solves the same problem"]
    D --> E["Deliver the resource and add relevant follow-up"]
    C --> F["Define source, conversion event, and attribution window"]
    E --> F
    F --> G{"Do the required launch checks pass?"}
    G -->|Yes| H["Hand off a launch-ready path"]
    G -->|No| I["Name the exact check or asset pending"]
```

Use the [worked examples](references/method.md#worked-examples), [worked cooking example](examples/second-niche.md), and [prompt shortcuts](assets/prompts.md).
