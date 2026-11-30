# Channel intake and routing

Use the user's requested deliverable and evidence about this specific channel. For another explicit command, use the [command table](../assets/prompts/commands.md) directly. For a launch, broad growth, continuation, stall, or ideas request, run the [route helper](../SKILL.md#channel-routing-check).

- **Intent** — Use `ideas` for an explicit request for ideas, even when the user mentions a stall as background. Use `new-channel` for an explicit launch, `stalled` for a reported slowdown or a material regression from comparable results, `resume` for continuation, and `grow` for a broad growth goal. Treat the absence of data as uncertainty.
- **Channel state** — Use `published` when the user or accessible evidence establishes existing posts, `unpublished` when the channel is explicitly from scratch or confirmed to have no posts, and `unknown` otherwise. A profile link, login wall, and empty partial feed can all occur on an active channel.
- **Matching project** — Pass `--has-project` only when the channel identity matches saved records. Read the channel brief and task state before picking work. If the target is ambiguous across projects, resolve the identity before writing.

## new-channel

Use the [strategy handoff](#strategy-before-positioning), then Positioning. Establish the intended viewer, recognizable problem, credible promise, and one success measure using anything the creator already supplied. Set up the local project when needed. Hand a research-ready brief to Outlier Research, then use it to plan the first three practice reps. Treat three as the starting default for a channel that is learning from scratch.

## existing-channel

Inspect the accessible profile and a useful sample of recent posts before asking setup questions. Record the platform, links and observation date, visible audience promise, formats, CTA, and public results with their limits. Use private Insights or an export only if accessible. Preserve the channel's usable history in the local brief when setting it up. If the business objective or content strategy still changes the decision, use the [strategy handoff](#strategy-before-positioning) first. If the strategy is established and the viewer is unclear, use Positioning. If the goal is clear and stage evidence supports a diagnosis, use [Growth Diagnosis](specialists/video-growth/SKILL.md). Use [Analytics](specialists/video-analytics/SKILL.md#review-results) to score published batches and study winners. Otherwise use Outlier Research to find evidence-backed directions to test. Give the observation, evidence limit, and first action. Apply the [access fallback](#inspect-channel) if needed.

## ongoing-growth

Reuse the saved brief, approved artifacts, active batch, and latest findings. Use the [task selection rules](workflow.md#choose-the-next-executable-task) and the existing CLI's `next` and `status` commands. Continue the eligible task most useful to the active goal and say why. Verify dependencies before moving downstream. When a task is blocked, continue independent work within scope or state the exact blocker. Restart positioning only when the user requests it or evidence shows a material change to the audience, offer, or promise.

## stalled-growth

Use [Growth Diagnosis](specialists/video-growth/SKILL.md) with the goal, comparable results, and the Analytics review when available. Public observations can establish a visible change and a hypothesis. If stage data cannot distinguish the cause, specify one diagnostic and what each outcome would imply. When attributed offer arrivals hold but completions fall, hand the evidence to Funnels. Preserve any active work that can proceed independently.

## ideas-only

Use [Video Ideas](specialists/video-ideas/SKILL.md) directly. Reuse the saved audience, pillars, past posts, or reference notes. Inspect the linked channel read-only for context when needed. Give the requested number of distinct ideas with a viewer problem, premise, payoff, and real or proposed proof clearly labeled. Reuse the existing goal and ask one focused question if missing context would materially change the ideas. Use targeted research when it is necessary to support the ideas. Stop at ideas and save them only in the matching project or requested output location.

## inspect-channel

Inspect the linked profile and recent accessible posts using an available read-only surface. Rerun routing with the observed state when the channel's publication status becomes clear. If access is blocked, use supplied facts and ask for the smallest useful artifact, such as a recent-post screenshot, a few links, or a dated Insights export when the requested decision depends on metrics. State what was accessible, what remains uncertain, and one next action. Avoid guessing that an inaccessible profile is unpublished or that weak public counts reveal a funnel bottleneck.


## Strategy before Positioning

For a launch or initial channel assessment, check the user brief and any matching project for a usable goal, strategy, content job, and measure. Use it if it still matches the stated objective and offer. Otherwise run [Channel Strategy](specialists/video-channel-strategy/SKILL.md). A direct `plan-strategy` request ends with the strategy decision. During setup, an unresolved choice that changes positioning keeps the dependent handoff provisional. A clearly scoped ready strategy with a measurable proxy can continue.

Pass the channel ID and mode, business goal, strategy, content job, measure and measurement basis, and constraints as inputs to [Positioning](specialists/video-positioning/SKILL.md). In a project, pass the current strategy.json when it exists and use it as optional upstream evidence when validating a saved positioning packet. Positioning carries the agreed objective and measure into the existing Outcome and Measurement sections of channel.md and owns the viewer and promise. Reuse valid legacy briefs without requiring a new packet or restarting an active project.

## Rehearsal requests

| Request and known evidence | First handoff |
|---|---|
| “I'm starting an account for first-time apartment gardeners.” No posts yet. | Strategy if the objective or measure is unresolved, then Positioning using the supplied audience. |
| “Grow this account.” The linked profile shows active posts, and no matching project exists. | Inspect the recent feed, capture what is observable, and choose the first evidence-supported task. |
| “Keep growing the channel.” The active project has an approved concept and an eligible creative task. | Resume from the approved concept and carry forward its video ID and evidence. |
| “We are getting views but follows slowed.” Comparable views and follows are available, with no profile-visit or follow-source data. | Growth diagnosis. Request the missing transition data and leave the bottleneck pending. |
| “We're stalled. Give me five ideas for our existing account.” | Ideas only. Use the known audience and evidence, and prepare five distinct premises with payoff and proof. |
| “Grow this account.” The link is behind a login wall and the channel state is unknown. | Inspect route with an access limit and one useful request for evidence. |
