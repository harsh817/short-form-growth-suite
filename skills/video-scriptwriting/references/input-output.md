# Video Scriptwriting handoff

**Input** — Use the viewer, premise, available evidence or story material, and any approved opening. Duration and CTA are optional unless they affect the writing. Distinguish observed evidence, user-supplied information, assumptions, and examples. If a missing fact only changes a reversible choice, state the assumption. If it prevents a credible deliverable, describe the exact missing input in next_action.

**Standalone output** — Use the [four-part output template](output-templates.md) unless the user asks for a narrower deliverable. Include a JSON packet when a downstream skill will consume it or the user asks for it. The [template](../assets/handoff.json) shows the transport format.

**Channel output** — Use videos/<ID>/script.json and script.md. Keep the channel’s existing IDs and format. Write only the parts relevant to the request. Read idea.json and hooks.json when present. Keep the selected IDs and carry every proof ID needed by that hook. Put the selected opening into the timed script. If the payoff cannot honor it, mark needs_input or propose a revised idea or hook for acceptance. Do not silently replace the selected opening.

## Ready packet fields

- `idea_id`
- `hook_id`
- `spoken_hook`
- `timeline`
- `payoff`
- `cta`
- `evidence_ids`

Include version 1, kind scriptwriting, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. Ready means this skill’s handoff is usable for its stated purpose. Downstream recipient is recording. For a script without a CTA, set the packet cta field to "None" and leave the CTA out of the narration.

Start the first timeline entry with its timing followed by a colon and the exact selected spoken line. For example, `0–5 s: Why does the suit move when he flexes?` Visual and text directions can follow. Preserve the selected visual and text in editorial review.

Validate a saved packet with:

```powershell
python scripts/check_handoff.py "<packet-path>" --kind scriptwriting --require-ready
```

Run from the installed skill folder or use an absolute script path. Add --upstream <idea.json> --upstream <hooks.json> to enforce the selected idea and hook IDs and required proof. For full chain verification, validate the hook against the idea first. Apply the editorial checks to the substance and report missing facts. The validator checks structure and linked IDs.
