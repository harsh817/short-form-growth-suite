# Video Positioning handoff

Use the [readiness checks](quality-checks.md) before calling a brief ready for research.

**Readable brief** — Use the sections below in chat or in the existing project `channel.md`. Keep channel IDs and headings, revise only relevant sections, and preserve existing details unrelated to positioning.

| Section | Content |
|---|---|
| Positioning | The target authority statement and two or three recurring content directions tied to the viewer's problem. |
| Audience | One viewer, what they are trying to do, the triggering problem, and the research filter with a fitting reference concept and a near miss. |
| Outcome | The viewer's desired result and the creator's primary channel goal. An offer or intended action belongs here when known. |
| Platform | Platform and evidence for the choice when available. Otherwise label it as a hypothesis or undecided and state what would validate it. |
| Measurement | One observable success measure and how the creator can read or count it. Use supplied definitions and measurement settings. |
| Resources | Credible experience, showable proof or a labeled mockup, and the production limits that shape the promise. |

Use the readable brief alongside JSON when handing off to research. Include a packet when the user asks for one or the downstream workflow consumes it. The [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json) show the transport format.

## Ready packet fields

- `audience`
- `trigger`
- `positioning`
- `primary_metric`
- `platform_hypothesis`

Include version 1, kind positioning, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). In a ready packet, if the platform is undecided, use a descriptive hypothesis such as “Undecided; compare where the target viewer already watches.” Use `draft` for a useful provisional direction and `needs_input` when a missing decision prevents useful positioning. Both require an actionable `next_action`. The ready brief goes to `$video-outlier-research`.

Validate a saved packet with:

```powershell
python scripts/check_handoff.py "<packet-path>" --kind positioning --require-ready
```

Run from the installed skill folder or use an absolute script path. Use the [bundled contract registry](contracts.json) for field names and data types. Apply the editorial checks to the substance and report missing facts. The validator checks structure and linked IDs.
