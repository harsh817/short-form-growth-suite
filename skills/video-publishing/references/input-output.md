# Video Publishing handoff

**Input** — Use the reviewed export or draft, intended action, platform/account, caption intent, and any applicable destination, tracking, or release details. Reuse the editing handoff when available. Distinguish user-supplied details, assumptions, and observations.

**Readable output** — Give account and reviewed export reference, final or provisional caption, cover choice, applicable destination checks, publication state, and next action. Include observed schedule or live details when available. For live observations, carry the post URL and actual time with offset to analytics. If actual time is unknown, say so and leave date-based capture timing pending.

**Channel output** — Use videos/<ID>/publish.md and preserve **Package**, **Destination**, and **Published**. Put copy, account, cover, and export in Package. Put CTA and attribution checks in Destination. Put the supported publication state and observed release details in Published. Record live URL and actual time on separate lines as `URL:` and `Published at:`. Use `Status: scheduled` and a separate scheduled time for a confirmed schedule. In a cross-post, put `Platform:` on a separate line to start each platform’s record. Keep the channel's IDs and unrelated work.

Include a v1 JSON packet on request or for a downstream handoff. See the [template](../assets/handoff.json).

## Ready packet fields

- `platform`
- `caption`
- `cover`
- `destination_status`
- `publication_status`

Include version 1, kind publishing, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Use `status` for the requested deliverable's readiness and `publication_status` for the verified state of the post. A package for copy review can be ready with a draft publication state. A request to prepare a release is blocked if an essential asset or promised destination fails. Use the [readiness checks](../SKILL.md#readiness). Draft and needs_input require an actionable `next_action`. Use a clear not-applicable statement for any destination intentionally absent.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind publishing --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines the existing fields. The validator checks structure. Evidence for publication and analytics timing comes from the observed platform state.
