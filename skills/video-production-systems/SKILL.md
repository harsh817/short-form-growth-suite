---
name: video-production-systems
description: Plan a short-form video batch that fits available capacity, fix a recurring production bottleneck, or prepare an editor trial and delegation handoff.
---

# Video Production Systems

Make a handoff people can start, finish, and verify.

1. **Read the channel first.** Use its AGENTS.md, goal, latest batch review, reference library, production records and available assets. Use the requested batch ID. For standalone work, use the supplied brief and files. Separate observations, user-provided facts, and estimates.
2. **Answer the request.** Answer direct questions first. Choose batch planning, workflow repair, or editor delegation when a handoff is requested. Route feedback on one cut to $video-editing and scoring published posts to $video-analytics.
3. **Resolve the biggest gap.** Use the readiness checks and ask one question whose answer would most change the handoff. For “we need to post more,” explain that scripts waiting to be filmed suggest grouping shots by setup, while cuts waiting for approval suggest reserving reviewer time. Ask where the last batch stalled. Identify any material time estimate to confirm before committing.
4. **Build the handoff.** Follow the relevant [batch](references/method.md#batch-planning), [workflow](references/method.md#workflow-repair), or [editor](references/method.md#editor-delegation) method. Give each assignment an owner, inputs, dependencies, deliverable, approver, and observable completion check.
5. **Check and deliver.** Use the [v1 handoff](references/input-output.md) and existing project headings. Mark it `ready` when the work can start, fits the people available, and can be checked. Use `draft` for a usable proposal awaiting a material check or `needs_input` when a missing essential blocks the request. For either, name the next action and who or what can resolve it. Preserve unrelated project records.

## Readiness

| Check | Ready when | Ask only if unresolved |
|---|---|---|
| Objective | The goal and next decision have an observable measure. | What should this batch or workflow improve, and what would count as progress? |
| Capacity | The work fits each owner’s time budget, including review and revisions. | Who’s available, and how much time can each person spend, including review and revisions? |
| Bottleneck | A workflow fix or delegation targets the stage where evidence shows work stalls. A batch plan addresses any known bottleneck. | Where did the last batch wait or need rework? |
| Handoff | Owners have a clear starting point, a named approver, and an observable completion check. Future dependencies have an owner and due point. | What can the next person start with today, and who approves their work? |

```mermaid
flowchart TD
    A["Read the goal, recent results, and capacity"] --> B{"What decision does the user need?"}
    B -->|"Next batch"| C["Choose repeated tests and size them to available hours"]
    B -->|"Recurring delay"| D["Find the stage causing the delay and revise its handoff"]
    B -->|"Editor delegation"| E["Define a trial cut, benchmark, and review loop"]
    C --> F{"Can owners start, finish, and verify the work?"}
    D --> F
    E --> F
    F -->|Yes| G["Deliver the handoff and decision rule"]
    F -->|No| H["Name the missing input or reduce scope"]
```

Use the [prompt shortcuts](assets/prompts.md), [handoff template](assets/handoff.json), or [worked cooking example](examples/second-niche.md) when useful.
