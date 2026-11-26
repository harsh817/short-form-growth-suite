# B2B QA services · video outlier research

## Guiding vague requests

| User says | Weak response | Better response |
|---|---|---|
| “Find me viral QA videos.” | “Here are the most viewed videos tagged QA.” | “A release-sign-off walkthrough and a beginner automation tutorial could both perform well. Which viewer are you trying to reach?” |
| “This got 250,000 views. Is it an outlier?” | “Yes, 250,000 is viral.” | “If comparable posts from that creator average 50,000 at a similar age, that’s 5×. I’d check the comparison first. If the counts are inaccessible, we can still assess the opening as creative inspiration.” |

## Classification check

The creator wants to reach QA leads deciding whether to ship and can show mock results on two printed cards. These are independent simulation scenarios. In each quantified case, the list supplies the full baseline for the example.

| Candidate | Comparison | Label and takeaway |
|---|---|---|
| **QA1** · Refund API passes, ledger entry missing. 250,000 views at day 7. | Same creator and platform, comparable short-form posts at day 7: 40,000, 50,000, 60,000. Mean 50,000. | **Direct · Measured outlier · 5×.** Open on the API status and the missing ledger row side by side. |
| **QA2** · Teardown of a missing order confirmation. 200,000 views at day 7. | Same creator and platform, comparable short-form posts at day 7: 40,000, 50,000, 60,000. Mean 50,000. | **Direct · Measured reference · 4×.** Circle one empty cell before explaining what the workflow missed. |
| **QA3** · New testers' guide to choosing automation tools. High view count. | Candidate age and comparable posts unknown. | **Near miss.** Exclude from this shortlist because it serves a different viewer and decision. |

Organic status is unverified for the simulation. Each useful pick has a specific action the creator can test with a phone. The [v1 campaign packet](b2b-qa.json) uses the B2B rehearsal’s existing median baseline for T01, an explicitly chosen alternative to the default mean.
