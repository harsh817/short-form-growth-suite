---
name: video-scriptwriting
description: Write, review, or revise a short-form script and production handoff. Use for write-script, spoken narration, and scripts that preserve an approved opening and deliver its payoff.
---

# Short-form scriptwriting

Write the script that delivers the selected opening. Route opening-only requests and material changes to a selected opening to $video-hooks. Route premise-only work to $video-ideas. Apply direct-response guidance when the user asks for an ad.

**Clarify at any stage.** Use supplied context first. If a missing or conflicting fact could change the narration, proof, or payoff, ask a focused question and keep the affected work provisional. Continue independent work and reserve stated defaults for low-impact, reversible details.

## Full script

1. **Intake.** Start with the viewer, premise or rough topic, and available evidence or story material. In a channel project, read its AGENTS.md and the selected idea and hook packets. Preserve the exact approved wording and its scope, narrator setup, and explicit constraints. Duration and CTA are optional unless they change the script. Use the readiness questions below only for material gaps.
2. **Set the question and ending first.** Write the question the opening raises and one supported final answer before drafting the middle. Choose one lens that makes the stakes clear. For a vague or repeatedly rejected brief, show two possible angles and what would earn each payoff, then ask one question that changes the choice. Use the [angle test](references/idea-and-angle.md).
3. **Select evidence and a benchmark.** Keep the facts, scenes, or examples that serve that ending. Reuse the approved format when it appears in the idea brief or a format decision. Keep that format separate from the delivery mode. Match the viewer question and proof to a [produced benchmark](references/worked-examples.md) or the closest [taught structure](references/story-structures.md). Transfer its opening, first proof, turn, and payoff. If evidence changes the structure, revise within the approved format. Send conflicts with an approved format, count, or promise to its owner before changing it.
4. **Order the beats.** Lead with what happened and why it matters. Give the first useful answer early and pair the decisive mechanism or choice with an action the viewer can see. Put the next answer or real complication next. End on the supported implication, consequence, or image. Add a CTA only when it continues the value and its destination exists. See the [writing method](references/method.md).
5. **Read, fix, reread.** Read the clean narration as a cold listener. Locate the first line where context, interest, logic, or belief breaks. Fix that line or order, then reread through the payoff. Check the exact relevance line, first proof, turn, and ending against the benchmark. Use the [editorial checklist](references/quality-checklist.md) and [course revision cases](references/editorial-calibration.md). For a critique, show the failing line, its revision, and what the edit fixes.
6. **Hand off the proof shots.** Use the [four-part package](references/output-templates.md) and [packet contract](references/input-output.md) as requested. Keep the approved spoken line verbatim, preserve the selected opening visual and title, and name each must-have proof shot, evidence ID, and availability. If an essential shot is lost, keep the affected handoff provisional and ask the question that settles whether to recover proof or seek approval for a narrower promise.

## Readiness

| Check | Ask only if unresolved |
|---|---|
| Viewer and stakes | Who's watching, and why would they care enough to finish? |
| Central point | What should they understand differently by the end? |
| Decisive proof or scene | What can we show that makes the claim believable or the ending land? |
| Delivery constraints | Is there an approved opening, narrator setup, or runtime I should preserve? |

Use `draft` for a specific script awaiting a material check and `needs_input` when a necessary decision or proof is missing. Give the exact next action. A complete template or valid packet still needs the editorial pass.

Use the [prompt shortcuts](assets/prompts.md) for common requests.

## Termination contract

From the skill directory, validate the script against the idea and selected opening. For a full chain, Hook Writer validates the opening against the idea first.

```text
python scripts/check_handoff.py "<script.json>" --kind scriptwriting --require-ready --upstream "<idea.json>" --upstream "<hooks.json>"
```

For standalone packets with no upstream records, run the command without upstream arguments and label linkage unverified. Exit 0 confirms the packet checks. Check the exact approved words and where the body earns the promise. Correct the reported issue before marking the requested deliverable ready or give the exact next action.

| Fixture | Expected result |
|---|---|
| [Idea](examples/idea-b2b-qa.json) → [Opening](examples/hook-b2b-qa.json) → [Script](examples/b2b-qa.json) | Script verification exits 0 with both upstream packets. |
| [Revised opening](examples/revised-hook.json) with the original script | The revised hook validates against the same idea. The original script exits 1 with `hook_id differs from upstream hooks.` |

Use the [QA, Othello-GPT, and Mars regressions](examples/b2b-qa.md) when checking the writing process with material outside the course.
