# Video Funnels handoff

**Input** — Audience need, channel goal, video payoff or approved CTA, offer, destination, and measurement constraints. Use existing channel and analytics records first. Keep supplied details separate from verified observations.

**Readable output** — Give the viewer's task and desired action, one exact CTA, the destination promise, steps and delivery, and any relevant follow-up. Include source video ID, event, denominator, and attribution window. For diagnosis, show the first measured drop-off and the check that can distinguish likely causes. Record launch checks as verified or pending with supporting evidence and the next action.

**Channel output** — Use funnel-brief.md or the agreed funnel handoff. Preserve channel IDs, existing conventions, and unrelated work. Include a v1 JSON packet when the downstream recipient needs a packet or the user requests one. If a subject ID is missing, give the readable handoff and name the needed video or channel ID. See the [template](../assets/handoff.json).

## Ready packet fields

- `viewer_need` — Nonempty text describing what the viewer needs after watching.
- `offer` — Nonempty text describing the promised next step and value.
- `path` — Ordered list of nonempty strings for the exact CTA, destination promise, and delivery steps.
- `attribution` — Nonempty text with source video, event, denominator, window, and known gaps.
- `launch_check` — Nonempty text recording review readiness and verified or pending launch checks.

Include version 1, kind funnels, subject_id as a nonempty string, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. A design can be ready for review while launch is pending. Publishing receives the CTA, destination, and verified launch state. Analytics receives the source, event, denominator, and window. Use the [readiness checks](../SKILL.md#readiness) for release decisions.

```powershell
python scripts/check_handoff.py "<packet-path>" --kind funnels --require-ready
```

Run from the installed skill folder or use an absolute script path. The [bundled contract registry](contracts.json) defines the existing fields. The validator checks structure.
