---
name: video-ideas
description: Develop, compare, or validate a short-form premise, payoff, and supporting proof. Use for develop-idea and idea-only requests.
---

# Video Ideas

Choose a payoff the material can earn. Route structure selection or revision to $video-formats. Route reference discovery to $video-outlier-research, opening copy to $video-hooks, and full narration to $video-scriptwriting.

**Clarify at any stage.** Use supplied evidence first. If a missing or conflicting fact could change the premise, payoff, or proof, ask one focused question and keep that part provisional. Continue independent work and reserve stated defaults for reversible, low-impact choices.

1. **Start with the viewer's job.** Answer direct questions first. Reuse the saved channel brief, viewer's situation, evidence, video ID, and [approved format](references/input-output.md#when-a-format-has-been-selected) when available. State which problem or desired result the topic serves.
2. **Screen the topic and seed.** Separate the broad topic from the one-line premise. Use the [mining and shortlist method](references/method.md#mine-and-shortlist-when-requested) to group references, screen seeds for fit and a distinct useful perspective, and prioritize qualifying picks. Use the branch that matches the request. A shortlist can end at specific seeds and what each needs.
3. **Develop one hero angle.** Say what the viewer expects, what the material can show or explain, and why it matters. Pick a primary reaction or action the idea can earn. Use the [pre-script research brief](references/method.md#develop-the-selected-seed) to separate evidence, interpretation, examples, and anchor visuals.
4. **Verify the payoff and hand off.** Name the decisive proof beat when a format is approved. If a late gap changes the payoff or proof, hold the affected handoff and ask one focused question. If the format cannot carry what the material supports, preserve the approved choice, identify the failed beat, and return the conflict to Format Designer. Use the [handoff contract](references/input-output.md) for the exact payoff, evidence IDs and limits, and available first-frame material. Save only the selected idea. Use `draft` or `needs_input` with a next action when a material issue remains open. End an ideas-only request at the handoff.

## Readiness

| Idea check | Ask if unresolved |
|---|---|
| One viewer in a recognizable moment | What are they trying to do? |
| One specific premise and payoff | What should they understand, decide, or do after watching? |
| Viewer value and distinct angle | What useful action or believable surprise does the idea earn, and what can this creator contribute? |
| Substance that earns the promise | What can you actually show or explain that supports it? |
| Fit with approved format, when supplied | Which beat carries the decisive proof, and can it be shown with the available setup? |

## Termination contract

For a saved ready idea packet, run the command from the skill directory with the actual packet path.

```text
python scripts/check_handoff.py "<idea-packet>" --kind ideas --require-ready
```

When the idea uses a Format packet, append `--upstream "<format.json>"` to check the same video ID, mode, and upstream readiness. Exit 0 confirms structure and the requested linkage. Apply the [editorial checks](references/quality-checks.md) to the brief before handoff. Correct a nonzero result before marking the packet ready. If a material requirement is still open, record the next action and keep the affected handoff provisional.

See [course teaching cases](examples/b2b-qa.md), [fixture expectations](references/input-output.md#verification-fixtures), the [simulated Indian HR regression handoff](examples/hr-idea.md), and [prompt shortcuts](assets/prompts.md).
