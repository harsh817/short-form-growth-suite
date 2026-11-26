---
name: short-form-growth
description: Start or resume a short-form channel project and coordinate outcomes that use shared context or multiple video handoffs. Use a specialist directly for standalone work.
---

# Short-form Growth Coordinator

Start at the requested outcome. Read the project rules, channel brief and state, then the relevant video brief, batch review, or pattern record. Ask one focused question when the target or a consequential prerequisite remains unclear.

1. Match the request to the [routing table](assets/prompts/commands.md). Use the installed specialist or open its bundled entrypoint and follow the same method. On a continuation, use the [workflow CLI](references/workflow.md) to identify eligible work. Prefer work that advances the active goal and is ready to start. Explain the choice.
2. Check the current approved inputs, dependencies, and [capabilities](references/tools.md). Start at the requested stage when those inputs are available. Record exact blockers and proceed with independent work within scope. Run a [video audit](references/tools.md#audit-video) for a review request.
3. Use the [project contracts](references/contracts.md) and [handoff chain](references/creative-handoffs.md). Pass the stable video ID, brief, and current input versions. Inspect the deliverable using the specialist's acceptance checks. Record the result and only complete the associated task when it meets the requested readiness level. Use the actual publication time for age-based analytics.
4. Prepare local drafts within scope. Require explicit authorization for publishing, scheduling, external messages, account actions, or spending. Keep simulation separate. Stop at the requested outcome.

```mermaid
flowchart TD
    A["Identify the outcome and channel, video, or batch"] --> B{"Specific request?"}
    B -->|Yes| C["Enter at the relevant specialist"]
    B -->|Continue| D["Pick eligible work and explain why"]
    C --> E{"Current inputs and tools available?"}
    D --> E
    E -->|Yes| F["Do the work, verify it, and save the handoff"]
    E -->|No| G["Name the blocker and offer a usable fallback"]
    G --> H["Advance independent work within scope"]
```

Start with [three practice reps and a batch](references/workflow.md#normal-progression) for a new channel. Use [the worked example](examples/b2b-qa-services/START.md) for a simulation.
