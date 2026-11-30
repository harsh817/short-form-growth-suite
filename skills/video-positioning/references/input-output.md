# Video Positioning handoff

Use the [readiness checks](quality-checks.md) before calling a brief ready for research.

## Channel Strategy input

Use the current `strategy.json` or equivalent supplied context. Read the channel ID, mode, goal, content game and job, primary metric, measurement basis and plan, and constraints. Check the channel and mode before using a supplied packet. If it belongs to a different project or execution mode, ask for the correct packet or proceed provisionally from clearly identified context.

Use the strategy and job to frame the promise and the constraints to bound what the creator can demonstrate. Put the agreed business goal in Outcome. Carry the exact primary metric into the existing v1 field and keep its direct/proxy basis, definition, source, window, and limits in Measurement. A viewer outcome is a separate decision. For standalone or legacy work without a Strategy packet, use the objective and measure already supplied or recorded.

If a new business objective or offer conflicts with Strategy in a way that changes the viewer promise or research filter, return that decision to Channel Strategy and keep the positioning brief provisional. A pending Strategy packet can inform a draft. Use a ready Strategy packet when marking a linked positioning brief ready.

Use the evidence to say how the viewer's takeaway connects to the current offer or next action. If that connection is unclear, name the gap and preserve the agreed goal and measure. A gap in the CTA connection can stay open for research when it leaves the viewer, promise, and filter usable. Keep the brief provisional if resolving the gap could change those decisions.

## Readable output

**Readable brief** — Use the sections below in chat or in the existing project `channel.md`. Keep channel IDs and headings, revise only relevant sections, and preserve existing details unrelated to positioning.

| Section | Content |
|---|---|
| Positioning | The target authority statement and two or three recurring content directions tied to the viewer's problem. |
| Audience | One viewer, what they are trying to do, the triggering problem, the evidence or hypothesis behind that choice, and the research filter with a fit and a same-topic near miss. |
| Outcome | The viewer's desired result and the creator's primary channel goal. An offer or intended action belongs here when known. |
| Platform | Platform and evidence for the choice when available. Otherwise label it as a hypothesis or undecided and state what would validate it. |
| Measurement | One observable success measure and how the creator can read or count it. Use supplied definitions and measurement settings. |
| Resources | Credible experience, showable proof or a labeled mockup, and production limits that shape what help can recur. |

Under **Audience**, include a **Research filter** with a **Fit** and a **Near miss**. Give a concept and a reason for each. Use the current channel brief path or pass the full brief text to research, alongside the v1 packet when one is requested or consumed. The research handoff passes when both examples and their reasons are present in the brief being passed and the researcher can screen another same-topic reference using that distinction. Add a missing filter from the existing brief if the viewer and problem are clear. Keep the handoff provisional and give an actionable next step if a material choice still changes the filter.

The [template](../assets/handoff.json) and [worked packet](../examples/b2b-qa.json) show the transport format.

For a full positioning exercise, add the ten-field [worksheet](method.md#build-the-worksheet) to the readable output. Reuse its decisions in the existing channel headings and mark open hypotheses.

## Ready packet fields

- `audience`
- `trigger`
- `positioning`
- `primary_metric`
- `platform_hypothesis`

Include version 1, kind positioning, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). In a ready packet, if the platform is undecided, use a descriptive hypothesis such as “Undecided; compare where the target viewer already watches.” Use `draft` for a useful provisional direction and `needs_input` when a missing decision prevents useful positioning. Both require an actionable `next_action`. The ready brief goes to `$video-outlier-research`.

Use the [termination contract](../SKILL.md#termination-contract) to validate a ready packet. The [bundled contract registry](contracts.json) defines field names and types. Verify the research filter in the readable brief.
