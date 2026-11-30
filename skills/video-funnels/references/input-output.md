# Video Funnels handoff

**Input** — Audience need, channel goal, video payoff or approved CTA, offer, destination, and measurement constraints. Use existing channel and analytics records first. Keep supplied details separate from verified observations.

## From Growth Diagnosis

Use the same channel and live or simulation mode. Record the source posts or campaign, offer and path, prior and current windows, attribution and maturity, counts and rates for arrivals and confirmed completions, and any competing explanations. Verify that the comparison matches the outcome and audience before diagnosing the cause.

If arrivals hold and mature completions fall, report that observed transition. Reconcile tracking with the authoritative provider records before attributing the decline to the viewer experience. If profile discovery or follow conversion is the supported drop, send that evidence to Growth. For a standalone brief, accept equivalent records.

## To Publishing and Analytics

**Readable output** — Give the viewer's task and desired action, one exact CTA, the destination promise, steps and delivery, and any relevant follow-up. Include source video ID, event, denominator, and attribution window. For diagnosis, show the first measured drop-off and the check that can distinguish likely causes. Record launch checks as verified or pending with supporting evidence and the next action.

**Channel output** — Use funnel-brief.md or the agreed funnel handoff. Preserve channel IDs, existing conventions, and unrelated work. Include a v1 JSON packet when the downstream recipient needs a packet or the user requests one. If a subject ID is missing, give the readable handoff and name the needed video or channel ID. See the [template](../assets/handoff.json).

## Ready packet fields

- `viewer_need` — Nonempty text describing what the viewer needs after watching.
- `offer` — Nonempty text describing the promised next step and value.
- `path` — Ordered list of nonempty strings for the exact CTA, destination promise, and delivery steps.
- `attribution` — Nonempty text with source video, event, denominator, window, and known gaps.
- `launch_check` — Nonempty text recording review readiness and verified or pending launch checks.

Include version 1, kind funnels, subject_id as a nonempty string, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. A design can be ready for review while launch is pending. Publishing receives the CTA, exact destination, and which launch checks passed or are pending. Analytics receives the source video, confirmed event, denominator, attribution window, and evidence limits. Use the [readiness checks](../SKILL.md#readiness) for release decisions.

Use the [termination contract](../SKILL.md#termination-contract) and [bundled contract registry](contracts.json) for structural validation.
