---
name: video-funnels
description: Choose or diagnose a short-form video's conversion path from CTA to purchase, booking, or signup, with attribution and launch checks.
---

# Video Funnels

Choose the shortest path the viewer is ready to complete. Route audience or profile drop-off to $video-growth and post package checks to $video-publishing.

**Clarify at any stage.** If missing or conflicting evidence changes the path, launch check, or likely drop-off, use evidence already available, then ask one focused question about the highest-impact gap. If two booking counts could change the diagnosis and you cannot reconcile them, ask for the confirmed, source-matched records for that window. Keep the affected decision provisional and continue with verified evidence.

1. **Read the channel first.** Use the goal, video payoff, approved CTA, offer, destination, and any [Growth handoff](references/input-output.md#from-growth-diagnosis). In channel mode, read AGENTS.md and relevant records for the channel ID. Inspect available evidence before asking.
2. **Choose or diagnose the path.** For a design, use the [path selection guide](references/method.md#choose-a-path). Give one exact CTA, matching destination promise, and delivery or follow-up. For an existing path, [verify the first measured drop](references/method.md#attribute-and-diagnose) and give one check that distinguishes competing causes.
3. **Define and verify.** Record source video, confirmed conversion event, denominator, and attribution window. Check the exact mobile path, fulfillment, source persistence, and applicable permission. State what passed and what is pending. Get authorization before launching or making external changes, including tests that would create a real order, booking, or contact.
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

Use the [course examples](examples/second-niche.md) and [prompt shortcuts](assets/prompts.md).

## Termination contract

From the skill directory, validate an intended ready handoff.

```text
python scripts/check_handoff.py "<packet-path>" --kind funnels --require-ready
```

Exit 0 confirms v1 structure and ready status for the requested handoff. Apply the [editorial checks](references/quality-checks.md) to distinguish review-ready, launch-ready, and active. For a useful draft or needs-input packet, omit `--require-ready` and record the exact next action.

| Fixture | Expected result |
|---|---|
| [Simulated funnel design](examples/b2b-qa.json) | Exit 0 |
| [Ready packet missing its launch check](examples/invalid-funnels-missing-launch-check.json) | Exit 1 with `funnels.launch_check requires a nonempty string.` |
