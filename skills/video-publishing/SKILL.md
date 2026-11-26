---
name: video-publishing
description: Prepare a platform-specific short-form post package, schedule or post with explicit authorization and supported access, or verify and log an existing publication.
---

# Video Publishing

Report the publication state supported by evidence. Route a missing or failed export to $video-editing when it blocks release.

1. Use the editing handoff, reviewed export or draft, platform/account, intended viewer action, and any cover, link, or tracking details already supplied. For a channel project, read AGENTS.md and relevant records for the video ID. Default to preparing the package when the user has given no clear instruction to publish or schedule. For a vague brief, offer provisional copy from available facts and ask one question about the gap that most changes the package.
2. Use the readiness checks below. Choose the platform treatment from the [platform guide](references/method.md#five-platform-walkthrough). Verify current fields when they matter to the release. Check that any promised CTA reaches the intended destination and that required tracking works. An intentionally absent CTA or tracking can be recorded as not applicable.
3. Apply the [publication states](#readiness). Only act on a platform with explicit authorization for the specific account, media, and action and a supported publishing surface. Verify the resulting queue entry or live post. If evidence or access is missing, state the last verified state and exact next action. Logging an existing post is a read-only check.
4. Deliver the [handoff](references/input-output.md). Keep packet readiness separate from publication state. Send analytics the observed actual publication time and agreed observation age when available.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Requested action | Do you want a package prepared, a release scheduled, an immediate post, or an existing post logged? |
| Account and media | Which platform and account should use this, and which export is approved? |
| Viewer action | What should viewers do next, if anything, and where should that take them? |
| Timing, when scheduling | What date, time, and timezone should I use? |

| Publication state | Required evidence |
|---|---|
| **Draft** | Copy, cover ideas, or a platform draft exist. A required choice or check for release is pending or the package remains a draft. |
| **Ready to post** | The target account, reviewed export, final copy, and cover choice are confirmed. Any applicable destination and needed tracking passed. |
| **Scheduled** | The platform confirms a queued post on the intended account. Record the scheduled time with timezone or offset and the entry reference if available. |
| **Live** | The intended post is observed as published on the correct account and at the intended visibility. Record the URL and actual time with offset when available. If actual time is unavailable, record the live observation and keep time-based analytics pending. |

Use `needs_input` for a missing essential for the requested task and `draft` for a usable proposal awaiting a material check. Give a concrete `next_action`. See [prompt shortcuts](assets/prompts.md).
