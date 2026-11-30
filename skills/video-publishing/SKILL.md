---
name: video-publishing
description: Prepare a platform-specific short-form post package, schedule or post with explicit authorization and supported access, or verify and log an existing publication.
---

# Video Publishing

Report the publication state supported by evidence. Route a missing or failed export to $video-editing when it blocks release.

**Clarify at any stage.** Use supplied evidence first. If a missing or conflicting fact could change the export, account, destination, visibility, or timing, ask one focused question when you discover it. Keep the affected release pending and continue independent package work. For a vague brief, offer provisional copy from the facts you have.

1. **Establish the action and media.** Prepare by default. Log existing posts with read-only checks. In channel mode, read AGENTS.md and the [Editing handoff](references/input-output.md#from-editing) for the video ID. A ready edit plan or partial review supports preparation. Release requires the exact approved export and its completed playback and spec checks. Send missing or failed checks to Editing.
2. **Build and preview the package.** Use the intended viewer, script, and action to [adapt one caption for the chosen platforms](references/method.md#build-one-caption-and-adapt-it). Check the account, visibility, copy, cover, and accessibility. Verify a promised CTA reaches the intended destination and any required tracking works. Record an intentionally absent CTA or tracking as not applicable.
3. **Release only with authorization.** Require explicit authorization for the specific account, media, and action and a supported publishing surface. Verify the queue entry or live post. After an ambiguous submission, check the intended queue or account before retrying. Retry only when the first action is confirmed ineffective and the authorization still applies. When uncertain, report the last verified state and exact next check.
4. **Record the [handoff](references/input-output.md) per platform.** Keep packet readiness separate from publication state. Give Analytics the actual publication time with offset and agreed observation age when available.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Requested action | Do you want a package prepared, a release scheduled, an immediate post, or an existing post logged? |
| Account, visibility, and media | Which platform, account, and visibility should use this, and which checked export is approved? |
| Viewer action | What should viewers do next, if anything, and where should that take them? |
| Timing, when scheduling | What date, time, and timezone should I use? |

| Publication state | Required evidence |
|---|---|
| **Draft** | Copy, cover ideas, or a platform draft exist. A required choice or check for release is pending or the package remains a draft. |
| **Ready to post** | The target account and visibility, exact checked export, final copy, and cover choice are confirmed. Any applicable destination and needed tracking passed. |
| **Scheduled** | The platform confirms a queued post on the intended account. Record the scheduled time with timezone or offset and the entry reference if available. |
| **Live** | The intended post is observed as published on the correct account and at the intended visibility. Record the URL and actual time with offset when available. If actual time is unavailable, record the live observation and keep time-based analytics pending. |

Use `needs_input` for a missing essential for the requested task and `draft` for a usable proposal awaiting a material check. Give a concrete `next_action`. See [prompt shortcuts](assets/prompts.md).

## Termination contract

From the skill directory, validate an intended ready Publishing packet.

```text
python scripts/check_handoff.py "<packet-path>" --kind publishing --require-ready
```

Exit 0 confirms packet structure and readiness for the requested deliverable. Apply the [editorial checks](references/quality-checks.md) to determine publication status. For a useful draft or needs-input packet, omit `--require-ready` and record the exact next action.

| Fixture | Expected result |
|---|---|
| [Simulated publishing package](examples/b2b-qa.json) | Exit 0 |
| [Ready packet missing publication status](examples/invalid-publishing-missing-status.json) | Exit 1 with `publishing.publication_status requires a nonempty string.` |
