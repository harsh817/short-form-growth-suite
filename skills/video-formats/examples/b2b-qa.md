# B2B QA services · video formats

## Vague intake

**Request** — “I want to make a video about AI in QA.”

**Weak** — “Make a five-tool listicle.”

**Better** — “An engineering manager deciding whether to adopt AI-generated tests could use a comparison. A QA lead trying to spot gaps in generated tests could use a walkthrough. Which outcome do you want?”

## Complete brief and choice

The viewer is a QA lead approaching release sign-off who needs to understand how a green refund test missed a downstream failure. The creator has a phone and two printed mock cards showing a successful refund response and a missing ledger row. The evidence is synthetic.

- **Format** — Workflow teardown, a breakdown focused on one failure.
- **Viewer job** — Understand where the green refund test stopped and what downstream result it missed.
- **Beat order** — Show success alongside the blank ledger row → trace where the test stopped → show the missing downstream assertion.
- **Treatment** — Film the two mock cards side by side on a phone. Print a simple mock assertion on the back of one card for the last beat.
- **Tradeoff** — A tutorial could teach viewers to implement the assertion, with enough setup and steps to reproduce it. The teardown uses the available cards to explain the gap quickly.

If the viewer instead needs to implement the check and the creator can demonstrate it on a reproducible mock workflow, choose the tutorial. Show a failing check, walk through the assertion, and rerun it against restored ledger behavior.

[Machine-readable packet](b2b-qa.json)
