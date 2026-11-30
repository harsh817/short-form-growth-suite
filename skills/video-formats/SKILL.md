---
name: video-formats
description: Choose or compare short-form video structures for a viewer, a premise, and the creator's filming setup. Use for format decisions on one video, first reps, or a repeatable batch.
---

# Video Formats

Choose the structure that makes the viewer's takeaway clearest with what the creator can show. For premise generation use $video-ideas, for full narration use $video-scriptwriting, and for a shoot plan use $video-recording.

**Clarify at any stage.** Use the supplied evidence. If missing or conflicting information could change the format, payoff, or whether it can be filmed, ask one focused question when you discover it. Keep that choice provisional and continue with unaffected picks. Use a stated default only when it is low-impact and reversible.

1. Answer direct questions first with a concrete example. If no format choice was requested, stop there. For a choice, reuse the supplied brief and references. In an existing channel project, read its AGENTS.md and relevant records and use its video ID. A channel project is optional. When available, read the [Outlier Research handoff](references/input-output.md#outlier-research-input) and keep its evidence labels.
2. **Identify the viewer job and channel goal.** Decide whether the video needs to demonstrate expertise, build affinity, or do both. Check the readiness questions below. If a consequential gap remains, show how it changes the choice and ask one focused question. Use `needs_input` when a user decision or material is essential. Use `draft` for a proposal awaiting validation. Give an actionable next step.
3. **Classify by the starting point.** Look at what organizes the reference or brief and which beat carries the takeaway. Use the [format selector](references/method.md#format-selector). For references, record the observed beat that supports the label and keep filming treatment separate. If footage or an equivalent excerpt is too thin, keep the label provisional. Apply the [first-rep or batch method](references/method.md#first-reps-and-repeatable-batches) when requested.
4. **Compare before choosing.** Compare the closest viable alternatives by what the viewer gets and by time, visual assets, people, and repeatability. Choose the clearest achievable payoff, then the simpler execution. Check that the exact decisive beat is feasible with the material available.
5. **Deliver the [handoff](references/input-output.md).** Give one format per video with ordered beats, the decisive beat, filming dependencies, and the tradeoff. Carry the used reference locators, audience fit, and evidence labels. Label assumptions and mock evidence. If a late constraint blocks an approved format, flag it and ask before changing it. End a format-only request at this decision.

## Readiness

Use these checks at intake and before marking a choice ready. Ask only what changes the choice.

| Check | Question when unresolved |
|---|---|
| One viewer job | Who's watching, and what should they understand, decide, or do afterward? |
| Role in the channel goal | Should this video give viewers evidence of expertise, help them relate to the creator, or do both? Ask only when it changes the choice. |
| One starting point | What specific result, choice, action, or moment is the video built around? |
| Material that earns the payoff | What can you show or tell that would make the takeaway believable? |
| A feasible treatment | What footage, props, or setup can you realistically use to film the decisive beat? |
| Closest viable alternative | What changes in the payoff or filming demands if we choose the other structure? |
| Selection scope | Are we choosing one video, your first three reps, or a repeatable batch? Default to one when the request is singular. |

See the [course selection examples](examples/b2b-qa.md) and [course scouting and batch examples](examples/second-niche.md). Use the [prompt shortcuts](assets/prompts.md) to start or review a choice.


## Termination contract

From the skill directory, validate a saved format packet intended to be ready.

```text
python scripts/check_handoff.py "<packet-path>" --kind formats --require-ready
```

Exit 0 confirms the packet checks. Run the [editorial review](references/quality-checks.md) before handing off. When using research, check its channel association and mode in the project or supplied context. A format handoff still uses the video ID. Keep a material conflict provisional and give its next action.

| Fixture | Expected result |
|---|---|
| [Standalone format](examples/b2b-qa.json) or [Indian HR format](examples/hr-format.json) | Exit 0 |
| [Format missing beat order](examples/invalid-format-missing-beat-order.json) | Exit 1 with `formats.beat_order requires a nonempty list.` |

See the [rehearsals](examples/hr-format.md).
