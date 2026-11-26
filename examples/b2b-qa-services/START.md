# B2B QA services · worked simulation

This project rehearses the full workflow. The channel, reference counts, review outcomes, dates, footage, exports, posts and attribution are simulated. No video was filmed, rendered or published. The scripts and production plans are original, ready for a creator to adapt to live evidence and available assets.

1. Read [channel brief](channel.md) and [reference research](research/summary.md).
2. Open the three practice scripts [R001 teardown](videos/R001/script.md), [R002 comparison](videos/R002/script.md), and [R003 demonstration](videos/R003/script.md). See [practice reflections](research/first-reps.md).
3. Read the [first batch plan](batches/batch-001/plan.md) and [V004 production handoff](videos/V004/production.md).
4. Inspect the [input metrics](analytics/metrics-input.csv), [score](analytics/batch-001-score.txt), and [batch review](batches/batch-001/review.md).
5. Compare the [pattern library](learnings/patterns.md) and [next batch](batches/batch-002/plan.md). The first ready production task is V011:creative.
6. See the [funnel and editor handoffs](funnel-and-editor.md) for the same campaign.
7. Inspect the [V004 standalone creative chain](creative-chain/START.md), from idea to selected hook and timed script.

From the skill root, use this to replay in a new disposable folder:

```powershell
$qaReplay = Join-Path $env:TEMP ('qa-short-form-replay-' + [guid]::NewGuid())
python tests/test_example.py "$qaReplay"
python scripts/workflow.py next "$qaReplay"
```

For a real channel, initialize a new live project. Use this case as an example of how to fill the files, and gather your own references and measurements.
