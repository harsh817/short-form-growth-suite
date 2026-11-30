# Video Hooks handoff

**Input** — Read the exact Idea Developer brief and idea.json when supplied. Use the same video ID and mode. Take the audience, selected premise, body payoff, evidence IDs, claim limits, and available first-frame material. Existing hook copy, format, and references are optional. Label supplied assets, proposed pickups, and simulations.

**Readable output** — Give the exact spoken line, first-frame action, on-screen text, body promise, and what to show as proof. Retain the Idea Developer payoff, relevant proof IDs, and claim limits. Add a sound cue only if it helps. Record the [mode-by-mode review](quality-checks.md) and any assumption, pickup, or playback check still pending. If comparing openings, explain the selected one and keep any variant in the readable brief.

A deliberately speechless opening can be described in the readable brief. The current v1 Scriptwriting handoff needs a spoken line. Keep the speechless design outside the ready packet and use a supported spoken alternative only if the creator chooses one.

**Packet and project output** — Include a v1 JSON packet when a downstream skill will consume it or on request. Put only the selected opening in the packet. In a channel project, use videos/<ID>/hooks.json and the opening choices in brief.md. Preserve the project's IDs and recorded state. Carry forward the idea ID. Use a new hook ID if the selected wording, promise, or proof materially changes. Pass the exact readable opening, idea.json, and hooks.json to Scriptwriting when available. Include the promise the body owes, retained proof, and any visual or playback checks still to do.

## Approval and revisions

Treat editorial approval and packet readiness as separate facts. Record the exact approved wording and its scope in the readable brief. A creator can approve a sentence while the remaining hook, visual, or proof is still pending. Pass every explicitly approved word and its scope to Scriptwriting. The writer preserves those words in narration and the first timed beat. Record any pending check as a next action.

Keep a comparison variant outside the selected hook packet. When the creator selects a material change to the opening, assign a new hook ID, flag the existing script for review, and revalidate the chain before it moves to recording. If the body cannot support a previously approved opening, show the conflict and ask before changing the approved words or promise. Keep the affected handoff provisional.

## Ready packet fields

- `idea_id`
- `hook_id`
- `spoken_hook`
- `visual_hook`
- `text_hook`
- `promise`
- `proof_use`
- `evidence_ids`

Include version 1, kind hooks, subject_id, mode (live or simulation), and status (ready, draft, or needs_input). Draft and needs_input require an actionable next_action. See the [template](../assets/handoff.json).

Use the [termination contract](../SKILL.md#termination-contract) to check the opening packet. Ending an opening-only request leaves a project creative task open until its required script and other creative outputs are ready.
