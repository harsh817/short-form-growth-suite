---
name: short-form-growth
description: Start, grow, or resume a short-form channel from a link, brief, or saved project. Use for channel growth, stalls, or requests for ideas and other deliverables that need channel context.
---

# Short-form Growth Coordinator

Start at the requested outcome. Honor explicit deliverables first. Identify the channel and any matching project before deciding where to enter.

**Clarify at any stage.** If a new conflict or missing dependency could change the route, handoff, or readiness decision, ask one focused question. Keep the affected work provisional and continue independent work within scope.

1. Use the [channel intake](references/channel-intake.md) for launch, general growth, stalls, continuation, or ideas-only requests. For other explicit outcomes, match the request to the [routing table](assets/prompts/commands.md). Use the installed specialist or open its bundled entrypoint and follow the same method. On a continuation, use the [workflow CLI](references/workflow.md) to identify eligible work. Prefer work that advances the active goal and is ready to start. Explain the choice.
2. For a combined format-and-idea request, follow the [two-expert sequence](references/creative-handoffs.md) and reuse an approved compatible format. Check the current approved inputs, dependencies, and [capabilities](references/tools.md). Start at the requested stage when those inputs are available. Record exact blockers and proceed with independent work within scope. Run a [video audit](references/tools.md#audit-video) for a review request.
3. Use the [project contracts](references/contracts.md) and [handoff chain](references/creative-handoffs.md). Pass the channel or video ID, mode, brief, and current approved input versions. Confirm the specialist and check the deliverable against its acceptance criteria before completing the task. Verify the evidence behind content, media, and release claims. Use actual publication time for age-based analytics.
4. Prepare local drafts within scope. Require explicit authorization for publishing, scheduling, external messages, account actions, or spending. Keep simulation separate. Stop at the requested outcome.

## Channel routing check

Translate the request into an intent and the evidence into a channel state using the [intake rules](references/channel-intake.md). Run from the skill directory, substituting the observed arguments.

```text
python scripts/route_channel.py --intent grow --channel-state published --has-project
```

Exit 0 returns the route. Follow its linked handoff. For an unknown channel, inspect what is accessible and reroute once publication is established. Finish the requested deliverable or record the evidence or decision blocking it. Check saved project artifacts with the [workflow CLI](references/workflow.md#start) when the route advances project state.

Start with [three practice reps and a batch](references/workflow.md#normal-progression) for a new channel. Use [the worked example](examples/b2b-qa-services/START.md) for a simulation.

## Termination contract

For a saved structured handoff, run the packet check with the expected kind and any upstream packets required by its contract. Use the coordinator registry when running from this skill.

```text
python scripts/check_handoff.py "<packet-path>" --registry references/handoff-packets.json --kind "<expected-kind>" --require-ready
python scripts/workflow.py validate "<project-path>" "<task-id>"
```

Add `--upstream "<packet-path>"` once per required input when verifying linkage. Omit `--require-ready` only to inspect a draft or blocked packet. Exit 0 confirms the declared structure or local task checks. Complete the task through the workflow CLI only when the specialist review also supports the requested readiness. The [verification matrix](references/verification.md) describes how to rehearse the routes and handoffs.
