# Tools and fallbacks

## Check setup

Report available, missing, or unverified capabilities for the requested outcome. Check project paths and Python with the workflow CLI. Use `python scripts/workflow.py check-setup "PROJECT"` from the installed skill folder, or check paths and executables directly if Python is unavailable. Confirm concrete access and suitability separately before claiming a tool can perform the task.

| Job | Capability to check | Fallback |
|---|---|---|
| Plan or write | Read access to context and write access to the requested project | Provide the handoff in chat and identify the file it belongs in. |
| Track and validate | Python 3.11+ and the local workflow CLI | If Python is missing, install it and make it available on PATH. Until then, document the proposed state change as pending. |
| Review or render | Playable file or accessible link, audio and frame inspection for review, a suitable editor or renderer for rendering | Request a playable copy or provide an edit plan. For local metadata and frame extraction, install FFmpeg and FFprobe and make them available on PATH if needed. |
| Publish | Authorized account and supported native or connected publishing surface | Provide checked copy, media, cover, CTA and tracking for manual posting. |
| Measure | Verified publication times and dashboard access or a dated export | Request the exact snapshots and keep unavailable comparisons pending. |
| Funnel or delegation | Existing delivery, tracking, or review surface when the task requires it | Provide a Markdown handoff and name the action or verification still owed. |

## Audit video

**Comprehension first.** Can viewers hear the line, see the proof at phone size, and get the answer the opening promised?

1. Identify the exact version, its intended viewer and payoff, and available video and audio tracks. Route raw takes to recording for usable ranges and pickups. Route an edited cut to editing. If the brief is missing, review observable issues and keep story-specific checks pending.
2. Watch and listen end to end when playback is available. Check story order, pacing, payoff, speech, music and whether the CTA follows naturally.
3. Inspect the first frame, visible proof, captions, cuts and CTA at phone size. Step through suspected problems at their timestamps. Check whether a visual change reinforces the spoken beat. A frame sample or transcript supports only the checks that can be made from that material.
4. Use FFprobe for file properties and FFmpeg for time-stamped frame extraction when helpful. Record exact media version, observed tracks and ranges, and checks still pending. File properties, frame samples and transcripts leave full playback pending.
5. Give each priority fix a range, observed defect, change, and completion check. Example: **00:04.2–00:05.1** · The caption obscures the proof. Move it so both caption and result are readable together at phone size.

For a local cut, write temporary evidence outside the approved exports. Probe media properties, extract a single frame, or step through a suspect range. The range example keeps the input timeline in the `showinfo` timestamps.

```powershell
ffprobe -v error -show_streams -show_format -of json "CUT.mp4"
ffmpeg -n -ss 4.2 -i "CUT.mp4" -frames:v 1 -update 1 "FRAME.png"
ffmpeg -n -i "CUT.mp4" -vf "select='between(t,4.2,5.1)',showinfo" -fps_mode passthrough "RANGE-%04d.png"
```
