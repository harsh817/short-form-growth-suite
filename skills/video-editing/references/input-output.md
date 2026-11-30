# Video Editing handoff

**Input** — Intended viewer and takeaway, approved script or beats and layout, any useful reference, and the specific cut for review or export requirements for rendering. A standalone brief can supply the same evidence. Use the [readiness checks](../SKILL.md#readiness).

## From Recording

Read Setup, Shot list, and Footage for the same video ID, along with the approved script. Keep each beat tied to the evidence that supports it.

| Recording reports | Editing uses |
|---|---|
| Inspected picture or sound with a filename and usable source range | Place that track at the target beat. Preserve in/out points and the scope of inspection. |
| Separate audio with a confirmed take match and sync evidence | Carry forward both filenames and the shared cue. Check sync in the cut. |
| Reported coverage, sampled frames, metadata, or an uncertain match | Use only the findings those observations support. Label continuity, intelligibility, or sync as pending when those checks are missing. |
| Missing essential picture or speech | Continue the independent work. Send Recording the exact line or action, framing or delivery, intended placement, and what must pass playback. |

A shoot-ready plan supplies planned coverage. Check the footage status before using any take as confirmed. Ask which version or take governs if the records conflict and the answer changes the edit.

## To Publishing

**Readable output** — Name the mode and separate usable assets from pending material. For a plan, give target time ranges and asset needs. For a review, identify the version and tracks inspected and give observed ranges. For each priority note give the range, defect, requested change, and a concrete acceptance check. For a render, report the verification scope and any outstanding checks.

**Channel output** — Use videos/<ID>/production.md · Edit direction, Export, and Review. Preserve project IDs, existing records, and unrelated sections. Record a verified export path and publishing readiness only after watching and listening to the exact output end to end, where audio is present, and checking the requested specs. A ready plan or completed review can be handed forward as working material while the publishing export remains pending.

Include a v1 JSON packet when a downstream skill will consume it or on request. See the [template](../assets/handoff.json).

## Ready packet fields

- `mode_of_work` — Plan, review, or render, with the requested deliverable.
- `changes` — Ordered notes or planned changes.
- `asset_state` — Usable and missing material, plus whether an export exists and has passed review.
- `acceptance` — The criteria for the requested deliverable and any limits of the verification.

Include version 1, kind editing, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. The downstream recipient is publishing.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled contract registry](contracts.json) for structural validation.
