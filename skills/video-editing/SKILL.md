---
name: video-editing
description: Plan a short-form edit, review a specific cut for timestamped fixes, or render and verify a requested export when assets and tools are available.
---

# Video Editing

Fix what keeps the viewer from following the story before polishing the cut. Route raw-take review and pickups to $video-recording. When an edit depends on a pickup, identify the missing shot and the beat it must cover.

**Clarify at any stage.** Use supplied evidence first. If a missing or conflicting detail could change the cut, ask one focused question when you find it. Keep the affected beat or version provisional and continue with confirmed material. State a default only when it is low-impact and reversible.

1. **Establish the cut.** Use the intended viewer and takeaway, approved script or beats and layout, relevant reference, and requested mode. In a channel project, read AGENTS.md and the [Recording handoff](references/input-output.md#from-recording) for the video ID. Keep approved wording and claims. If a vague brief supports two materially different edits, show how the choice changes the cut.
2. **Check what the material supports.** Use the [readiness checks](#readiness). Match each essential beat to an inspected source range or a specific pending check or pickup. Review the exact cut version and state what you watched, heard, sampled, or were told. Render only when requested and feasible.
3. **Work in passes.** Start with usable speech and proof, then fix the opening, beat order, and spoken flow. For each beat, choose the [smallest edit that helps the viewer](references/method.md#what-to-fix-first). Use the [technique library](references/techniques.md) and [visual options](references/visual-options.md) when needed. Finish by checking the actual output for the requested mode.
4. **Deliver a usable handoff.** For each priority note give the range, defect, change, and acceptance check. Distinguish source in/out points, target edit times, and observed cut times. Use the [handoff](references/input-output.md) to separate usable material, pending pickups, and export verification.

## Readiness

| Mode | Must be clear | Ask only if unresolved |
|---|---|---|
| Plan | The takeaway and asset gaps are known well enough to map a feasible edit. | What should viewers understand by the end, and which clip shows it? |
| Review | The intended version is accessible, and observations can be tied to the inspected tracks or sampled frames. | Which version should I review? Can you share a playable copy? |
| Render | The assets and tools support the requested edit, and export requirements are clear enough to verify. | Where will this be published, or what export specs should I use? |

Use `needs_input` when the requested mode lacks essential material or a decision. Use `draft` for a specific proposal awaiting a material check. Give a concrete next action. A ready plan or review is complete for its purpose. Mark an export ready for publishing only after checking the file against the acceptance criteria.

Use the [prompt shortcuts](assets/prompts.md) for common requests.

## Termination contract

From the skill directory, validate an intended ready Editing packet.

```text
python scripts/check_handoff.py "<packet-path>" --kind editing --require-ready
```

Exit 0 confirms packet structure and ready status for the requested mode. Apply the [editorial checks](references/quality-checks.md) to verify the work. If a draft or needs-input packet is still useful, omit `--require-ready` and record the exact next action. Publishing readiness requires reviewing the exact export.

| Fixture | Expected result |
|---|---|
| [Simulated edit plan](examples/b2b-qa.json) | Exit 0 |
| [Ready packet with no changes](examples/invalid-editing-missing-changes.json) | Exit 1 with `editing.changes requires a nonempty list.` |
