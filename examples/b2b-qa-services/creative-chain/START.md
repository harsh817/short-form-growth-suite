# V004 · ideas to hooks to script

The creator has a phone and original mock cards showing a successful refund response beside a blank ledger cell. The audience is QA leaders approaching sign-off. The goal is qualified checklist sign-ups. This is simulated teaching material.

1. [Idea packet](idea.json) identifies the refund-to-ledger gap, the corrective assertion, and proof-refund-card. It supports a synthetic possibility.
2. [Hook packet](hook.json) uses that idea and proof. It opens on success and a blank ledger row, then promises to show the missing downstream check.
3. [Script packet](script.json) renders that same opening, spends the middle of the timeline on the boundary and visible proof, then adds refund ID and amount before offering the checklist.

**Editorial check.** The audience recognizes the problem in the first frame. The body delivers the missing check before the CTA. A phone viewer must be able to read the two cards. If the editor loses the blank-ledger frame, request the specific pickup or revise the opening and revalidate the chain. Captured footage and live outcomes are outside this rehearsal.

From an installed scriptwriting skill folder, use the packaged validator with paths to these files:

```powershell
python scripts/check_handoff.py "<path>/script.json" --upstream "<path>/idea.json" --upstream "<path>/hook.json" --require-ready
```
