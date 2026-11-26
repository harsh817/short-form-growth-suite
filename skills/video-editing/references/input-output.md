# Video Editing handoff

**Input** — Script or beats, intended takeaway, asset inventory from recording when available, and the specific cut for review or export requirements for rendering. Distinguish observations, creator descriptions, and assumptions. Use the [readiness checks](../SKILL.md#readiness).

**Readable output** — Name the mode and separate usable assets from pending material. For a plan, give target time ranges and asset needs. For a review, identify the version and tracks inspected and give observed ranges. For each priority note give the range, defect, requested change, and a concrete acceptance check. For a render, report the verification scope and any outstanding checks.

**Channel output** — Use videos/<ID>/production.md · Edit direction, Export, and Review. Preserve project IDs, existing records, and unrelated sections. Record a verified export path and publishing readiness only after reviewing the actual user-requested output. A ready plan or completed review can be handed forward as working material while the publishing export remains pending.

Include a v1 JSON packet when a downstream skill will consume it or on request. See the [template](../assets/handoff.json).

## Ready packet fields

- `mode_of_work` — Plan, review, or render, with the requested deliverable.
- `changes` — Ordered notes or planned changes.
- `asset_state` — Usable and missing material, plus whether an export exists and has passed review.
- `acceptance` — The criteria for the requested deliverable and any limits of the verification.

Include version 1, kind editing, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. The downstream recipient is publishing.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind editing --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines field names and types. The validator checks structure. Use the readiness checks to judge what the media supports.
