---
name: video-outlier-research
description: Find or assess short-form reference videos for future creative work. Build a relevant creator watchlist, verify post outliers against comparable baselines, and identify creative choices worth testing.
---

# Video Outlier Research

Turn one positioning brief into one reference shortlist. Each pick explains **why it fits, what the numbers support, and one choice to test**.

**Clarify at any stage.** Use available evidence first. If missing or conflicting information could materially change fit, classification, or the shortlist, ask the user one focused question when you discover it. Keep the affected item provisional and continue with unaffected references. Use stated defaults only when low-impact and reversible.

1. **Set the query and scope.** Answer direct questions first. Use the exact readable Positioning brief or equivalent standalone context. Keep its viewer, triggering problem, fit and near miss as the screen. Use the content goal and any platform, geography, or filming limits. For supplied links or a specific technique, assess that scope directly. In a channel project, read its AGENTS.md and relevant records.
2. **Find an anchor.** For discovery, start with a phrase from the viewer and job. Open a promising profile and inspect what its posts help viewers do. Use confirmed matches to find more creators. Shorten or rephrase an overly narrow query while retaining the original screen. If direct routes run thin, document the [adjacent search](references/method.md#build-the-watchlist).
3. **Screen ranked candidates.** Set a recent discovery window and use relative-performance ranking where available. Open promising originals or inspect supplied evidence. Decide fit by viewer and job, and note whether the reference serves the same content goal. Record the part inspected and what it establishes. Check how the reference can be filmed before shortlisting it.
4. **Verify performance separately.** Use the [comparable baseline](references/method.md#comparable-baseline). Label a reproducible result at or above the threshold **measured outlier** and a reproducible result below it **measured reference**. Use **creative inspiration** only when inspected or adequately documented material establishes a transferable technique and performance evidence is insufficient. Track promotion separately.
5. **Hand off one shortlist.** Use the [readiness checks](references/quality-checks.md) and [output contract](references/input-output.md). Give Format Designer each pick's locator, fit, evidence label, observed format or technique, one feasible choice to test, and filming dependencies. For verified-only work, pass only qualifying picks and explain shortfalls. Format Designer chooses the structure. Route analysis of the creator's own published batch to `$video-analytics`.

See the [course discovery and evidence cases](examples/b2b-qa.md) and [course reference-screening cases](examples/second-niche.md). Use the [prompt shortcuts](assets/prompts.md) when the user asks for a starter.


## Termination contract

From the skill directory, validate a saved shortlist intended to be ready.

```text
python scripts/check_handoff.py "<packet-path>" --kind outlier-research --require-ready
```

When the shortlist uses a Positioning packet, append `--upstream "<positioning.json>"` to check the channel ID, mode, and upstream readiness. Exit 0 confirms packet structure and the requested linkage. Recompute any reported ratio and check the exact readable shortlist for fit, feasibility, and evidence before handing off. On a nonzero exit, correct the issue or document the exact next action and keep the affected decision provisional.

| Fixture | Expected result |
|---|---|
| [Standalone example](examples/b2b-qa.json) | Exit 0 |
| [HR research](examples/hr-research.json) with [Positioning](examples/hr-positioning.json) | Exit 0 with the upstream argument |
| [Packet missing the baseline field](examples/invalid-missing-baseline.json) | Exit 1 with `outlier-research.baseline requires a nonempty string.` |

Use the [simulated Indian HR regression shortlist](examples/hr-research.md) to rehearse threshold, linkage, and late clarification checks.
