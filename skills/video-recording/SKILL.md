---
name: video-recording
description: Plan a feasible short-form shoot from a script or review supplied raw footage for usable takes and precise pickups.
---

# Video Recording

Protect the shots the edit depends on. Route pacing, sequence, or export questions about an existing cut to $video-editing.

**Clarify at any stage.** Use supplied evidence first. If missing or conflicting information changes proof coverage, speech usability, or the required layout, ask one focused question when you discover it. Keep that beat provisional and continue with usable takes. Ask for a playable copy of an inaccessible file before deciding whether to reshoot.

1. **Start with the script and intended layout.** Use the timed beats, available gear, time, and existing clips. In a channel project, read AGENTS.md and relevant records for the video ID. A standalone brief is sufficient. Choose [what the layout requires](references/method.md#choose-what-the-layout-requires). For a vague request, show how the plausible outcomes change the shot list and ask about the most consequential gap.
2. **Protect essential coverage.** Use the [shot selection method](references/method.md#pick-must-have-shots). Mark the opening, decisive proof, payoff, and required speech. Attach each must-have shot to its beat. Capture an irreversible action or result before optional angles.
3. **Test, then record.** Use the [audio-first preflight and recording method](references/method.md#test-then-record). Test one representative line or action, fix the first material failure, and retest. Give speech clean cut handles, hold the proof through its result, and label audio and video that belong together.
4. **Review and hand off.** Use the [footage review method](references/method.md#review-raw-footage) and [handoff](references/input-output.md). Report evidence actually inspected, usable file ranges, confirmed or uncertain audio matches, and the exact action or line, framing, and placement for each pickup. Keep shoot and edit readiness separate.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Decisive proof or action | What must the viewer see or hear for the payoff to make sense? |
| Layout and delivery | Are we filming a presenter, recording voiceover, or showing the action as it happens? |
| Practical limits | What can you use in this session, and how much time do you have? |
| Reviewable coverage | Which file covers this beat, and can I inspect it? |

- **Shoot-ready** means a feasible setup and ordered essential shots cover the script, with a playback test for speech when required, focus, framing, and proof readability.
- **Edit-ready** means inspected footage covers the essential beats, with usable file ranges and matching audio when required. Pending essentials keep edit readiness on hold. Use `draft` for a proposed plan awaiting a material check and `needs_input` for missing essential material or a decision required for the requested handoff. Give an actionable next step.

Use the [prompt shortcuts](assets/prompts.md) for common requests.

## Termination contract

From the skill directory, validate an intended ready Recording packet.

```text
python scripts/check_handoff.py "<packet-path>" --kind recording --require-ready
```

Exit 0 confirms packet structure and status. Apply the [editorial review](references/quality-checks.md) to check coverage and footage readiness. If a draft or needs-input handoff is still useful, omit `--require-ready` and record the exact next action. A shoot-ready plan can pass while footage is pending.

| Fixture | Expected result |
|---|---|
| [Simulated shoot plan](examples/b2b-qa.json) | Exit 0 |
| [Ready packet with no shots](examples/invalid-recording-missing-shots.json) | Exit 1 with `recording.shots requires a nonempty list.` |
