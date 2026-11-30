# Video Formats handoff

**Input** — Viewer and job, premise or starting point, what the creator can show, production limits, and relevant references when available. Use the [readiness checks](../SKILL.md#readiness) to resolve consequential gaps.

## Outlier Research input

Read the exact shortlist. For each reference used, carry the original link or record ID, audience fit and evidence label, observed structure and supporting beat, adaptable choice, and filming dependencies into the readable decision. Keep measured results, ranked candidates awaiting verification, and creative inspiration distinct. A complete standalone brief can proceed without a shortlist.

When running in a project, confirm the shortlist belongs to the same channel and execution mode. Use the confirmed project record or supplied channel context to establish the association. If there is a material mismatch, ask for the correct shortlist or continue only with independently supported material. The research handoff identifies a channel. The v1 format packet identifies a video, so validate it without passing channel research as an upstream packet.

## Output

**Standalone output** — Give a readable brief with the fields below. State how the format supports the viewer job and any agreed channel goal. Name the decisive beat, what material it needs, and the tradeoff with the nearest viable alternative. Label assumptions and mock material. For multiple videos, provide one choice per video and explain the mix, supporting examples, and gaps. Include a v1 JSON packet per video when a downstream skill will consume it or the user asks for it. See the [template](../assets/handoff.json) and [simulated packet](../examples/b2b-qa.json).

**Channel output** — Save to videos/<ID>/brief.md · Creative choices. Use the project's IDs and conventions and preserve unrelated work and recorded state.

## Ready packet fields

- `format`
- `viewer_job`
- `beat_order`
- `treatment`
- `tradeoff`

Include version 1, kind formats, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Use the [readiness checks](../SKILL.md#readiness) for the editorial decision. Idea Developer receives the decision. If later evidence conflicts with an approved structure, return the affected choice to Format Designer before changing it.

Use the [termination contract](../SKILL.md#termination-contract) and [registry](contracts.json) for structural validation.
