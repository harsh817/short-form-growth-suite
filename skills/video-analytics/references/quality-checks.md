# Video Analytics quality review

Use the [readiness checks in SKILL.md](../SKILL.md#readiness) and the [handoff contract](input-output.md) before passing the decision to next-batch planning.

| Check | What to verify |
|---|---|
| **Evidence** | Each scored row matches the platform, metric definition, actual publication timestamp, age window, and floor. Show exclusions, zeroes, and missing observations separately. |
| **Score** | Show counts and denominator, eligible posts, baseline rule, and candidate flag for the selected metric. Call out thin evidence and unknown audience fit. |
| **Teardown** | Separate observed choices, supporting or contrary posts, and plausible explanations. Carry forward the combination when the evidence cannot isolate a component. |
| **Decision** | The next test specifies how many comparable reps to run, which conditions to hold fixed, what to measure, and exactly what result earns more slots. Keep a missed or inconclusive retest distinct from a confirmed repeat. |
