---
name: video-hooks
description: Write, diagnose, or revise the spoken line, first visual, and on-screen text for a short-form opening when the video has a selected premise and payoff.
---

# Video Hooks

Choose the clearest opening the body can fulfill. Route premise development to $video-ideas and full narration to $video-scriptwriting.

**Clarify at any stage.** Use the available brief and evidence. If a missing or conflicting fact could materially change the promise, proof, or opening design, ask one focused question when you find it. Keep the affected opening provisional and continue independent work. If resolving it changes the premise, send that decision back to Idea Developer.

1. **Start with payoff and assets.** Answer direct questions first. Read the [Idea Developer handoff](references/input-output.md), evidence limits, and available first-frame material. In a project, read its AGENTS.md and relevant records for the video ID. Reuse exact approved words within their recorded scope.
2. **Orient the viewer and choose the turn.** Name the subject and why this viewer cares in the first beat. Use [stated or implied contrast](references/method.md#choose-the-opening) when the material supports it. Otherwise use a direct promise or precise question. If the premise is open, show how two plausible payoffs would change the opening and ask which the creator can deliver.
3. **Build or diagnose the opening.** Align spoken words, first visual, title, and optional sound. Fix the first layer that blocks comprehension. Make the subject explicit, replace conflicting imagery, or hold a relevant shot long enough to read it. Suggest a feasible pickup if an asset is missing. Use the [course cases](references/method.md#worked-examples) and [hook library](references/hook-library.md).
4. **Check playback and proof.** Choose the clearest supported opening. Apply the [playback review](references/quality-checks.md) and identify the body beat that answers the opening with the retained proof. When approaches are close, keep one alternative with the same body and payoff in the readable brief. Deliver the [handoff](references/input-output.md) and end an opening-only request there.

## Readiness

| Check | Question when unresolved |
|---|---|
| Immediate context | Who should stop for this, and what would they recognize immediately? |
| Specific curiosity and payoff | What exact question will the video answer, and what will viewers learn or see? |
| Shootable first frame | What footage, result, or action can you show at phone size in the first frame? |
| Supported claim | What will the body show or explain to make the promise believable? |

For each playback mode, record the topic and question a cold viewer would take away. Inspect accessible footage on mute, audio-only, and together. With a written description, label the expected read and any playback still needed. Keep an affected opening provisional when a material check or asset remains pending. Record approval and its scope separately.

Use `draft` for a specific opening awaiting a material check and `needs_input` when the creator must resolve a choice or supply indispensable material. Give a concrete next action. Use the [prompt shortcuts](assets/prompts.md) to start or review an opening.


## Termination contract

From the skill directory, validate the selected opening against the idea when an idea packet is supplied.

```text
python scripts/check_handoff.py "<hooks.json>" --kind hooks --require-ready --upstream "<idea.json>"
```

For a standalone opening, omit the upstream argument and mark linkage unverified. Exit 0 checks readiness and structure. With the upstream argument it also checks video ID, execution mode, idea ID, upstream readiness, and proof IDs. Apply the [editorial checks](references/quality-checks.md). Correct any failure or keep the affected handoff provisional and name the next action.

| Fixture | Expected result |
|---|---|
| [Indian HR hook](examples/hr-hook.json) with [Idea](examples/hr-idea.json) | Exit 0 with upstream |
| [Standalone QA hook](examples/b2b-qa.json) | Exit 0 |
| [Hook missing first visual](examples/invalid-hook-missing-visual.json) | Exit 1 with `hooks.visual_hook requires a nonempty string.` |

See the [HR rehearsal](examples/hr-hook.md) for editorial checks and late changes.
