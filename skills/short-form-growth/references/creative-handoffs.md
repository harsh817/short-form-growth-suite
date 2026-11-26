# Per-video handoffs

For a new coordinated creative task, save the three linked packets under the existing videos/<ID>/ folder. The human-readable brief, script and production notes remain the files used by the creator.

1. Idea goes in idea.json. It names a subject, premise, payoff, stable idea ID, and usable proof IDs.
2. Selected opening goes in hooks.json. It inherits the idea ID and names the selected hook ID, opening layers, promise, and proof used.
3. Script goes in script.json. It inherits both IDs and required proof, carries the selected spoken opening into the first timed beat, and specifies payoff and CTA.
4. Validate idea, then hook against idea, then script against both. The coordinator's local creative check runs the chain if any of the three packets are present. Projects with older Markdown-only creative tasks still use their prior fields. In standalone mode, the relevant skill can return the same handoff in chat.

Use the same video ID and the brief’s viewer, problem, premise, payoff, proof and constraints through production. Hand each skill the approved upstream paths and versions. Keep project mode and video ID consistent. A changed premise or proof selection gets a new idea ID. A material change in the selected opening gets a new hook ID. The CLI records the approved sections and creative packets when a task completes. A changed input flags dependents for recheck. Correct the earliest affected handoff, then recheck production or release work that used it. Preserve the shipped version and open a follow-up test if the post is already live. Use status needs_input with a concrete next_action when evidence cannot support the promise.

Inspect the [canonical packet registry](handoff-packets.json) and [worked creative chain](../examples/b2b-qa-services/creative-chain/START.md). File validation checks structure and linkage. Editorial review checks whether the words, visuals and payoff actually make the promised point.
