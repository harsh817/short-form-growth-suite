# Video Publishing handoff

**Input** — Use the intended action, platform/account and visibility, caption intent, and applicable destination, tracking, or release details. Distinguish user-supplied details, assumptions, and observations.

## From Editing

In channel mode, read the same video's Export and Review sections in `production.md`. For standalone release preparation, accept equivalent evidence for the supplied file.

| Editing supplies | Publishing uses |
|---|---|
| Ready plan, source frames, transcript, or partial review | Prepare provisional copy and cover. Route the exact missing export or playback check to Editing. |
| Exact approved export with completed end-to-end picture review, audio review where applicable, and requested spec checks | Carry forward the path and version. Preview the same file on each intended destination before an authorized release. |
| Replaced file or a conflict about the approved version | Keep the affected release pending. Confirm the intended version and get evidence that its export passed review. |

Accept a completed review of the exact export when every frame was inspected in order and the timing was verified, with listening where audio is present. Isolated frame samples support a partial review. If a package has already passed all readiness checks, carry that readiness forward for the same file and account.

## To Analytics

**Readable output** — Give account and reviewed export reference, final or provisional caption, cover choice, applicable destination checks, publication state, and next action. Include observed schedule or live details when available. For live observations, carry the post URL and actual time with offset to analytics. If actual time is unknown, say so and leave date-based capture timing pending.

**Channel output** — Use videos/<ID>/publish.md and preserve **Package**, **Destination**, and **Published**. Put copy, account, visibility, cover, and export in Package. Put CTA and attribution checks in Destination. Put the supported publication state and observed release details in Published. For a verified live post use `Status: live`, `URL:`, and, when known, `Published at:` with actual ISO 8601 time and offset. Record a confirmed queue entry on separate `Status: scheduled` and `Scheduled at:` lines with the slot's offset. Begin each cross-post record with its own `Platform:` line. Keep the video's ID and unrelated work. Follow the project template for simulation records.

Include a v1 JSON packet on request or for a downstream handoff. See the [template](../assets/handoff.json).

## Ready packet fields

- `platform`
- `caption`
- `cover`
- `destination_status`
- `publication_status`

Include version 1, kind publishing, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Use `status` for the requested deliverable's readiness and `publication_status` for the verified state of the post. A package for copy review can be ready with a draft publication state. A request to prepare a release is blocked if an essential asset or promised destination fails. Use the [readiness checks](../SKILL.md#readiness). Draft and needs_input require an actionable `next_action`. Use a clear not-applicable statement for any destination intentionally absent.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled contract registry](contracts.json) for structural validation.
