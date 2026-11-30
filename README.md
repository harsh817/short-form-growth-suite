# Short-form Growth Suite

Use `$short-form-growth` to start or resume a channel, route video work to 14 standalone skills, and turn results into the next batch. One channel folder holds shared context, video briefs, assets, and learnings.

## Install

Use Git with access to the private repository and Python 3.11 or later. Clone the suite and run the install command from the cloned folder.

```sh
git clone https://github.com/harsh817/short-form-growth-suite.git
cd short-form-growth-suite
```

The install command installs all 15 packages, including the coordinator. Channel Strategy handles `plan-strategy`. Video Formats handles `choose-format`. Video Ideas handles `develop-idea`. Video Hooks handles `write-hooks`. Video Scriptwriting handles `write-script`. Video Analytics handles `review-results`, and Growth Diagnosis handles `diagnose-growth`.

**Windows PowerShell**

```powershell
$codexSkills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex/skills' }
python scripts/bundle.py "$codexSkills"
```

**macOS or Linux**

```sh
python3 scripts/bundle.py "${CODEX_HOME:-$HOME/.codex}/skills"
```

Add `--skill video-scriptwriting` to either command to install just that specialist. To upgrade, run `git pull --ff-only` in the clone and rerun the install command. The installer reports conflicts with local edits before replacing files. If it reports an unmanaged earlier coordinator, add `--adopt-coordinator-from "<unchanged-earlier-source>"`.

Open Codex and run `$short-form-growth check-setup`. Planning and writing need no media tools. For local frame extraction and file inspection, make FFmpeg and FFprobe available on PATH. Full video audits need playable video and audio. Scheduling and publishing require authorized platform access.

## Start a channel

In Codex, send a request like this:

```text
$short-form-growth start-channel
Use a new folder named coffee-shorts. I help home coffee beginners make
better drinks with basic gear. My goal is saves. I have a phone and three
hours a week. Start with a plan for my first three videos.
```

For an existing channel, give Codex the project folder and ask for the outcome you need, such as `$short-form-growth prep-shoot V004`.

## Chat commands

Use these with `$short-form-growth`. Natural-language requests work too. Include a video or batch ID when relevant.

| Outcome | Commands |
|---|---|
| Set up or resume | `check-setup`, `plan-strategy`, `start-channel`, `plan-first-reps`, `advance-channel`, `find-blockers` |
| Research and develop | `find-references`, `choose-format`, `develop-idea`, `write-hooks V004`, `write-script V004` |
| Produce and review | `prep-shoot V004`, `audit-video V004`, `render-cut V004`, `brief-editor V004` |
| Prepare and release | `prep-post V004`, `schedule-post V004`, `publish-post V004` |
| Measure and improve | `review-results batch-001`, `plan-next-batch`, `diagnose-growth`, `design-funnel` |

Use `channel.md` for the channel brief, `videos/<ID>/` for each video, `batches/<ID>/` for plans and reviews, and `learnings/patterns.md` for findings worth carrying forward.

For a complete simulated run, open `examples/b2b-qa-services/START.md`. Use the [coordinator verification guide](skills/short-form-growth/references/verification.md) to run the source suite, stage the packages, and verify the 14 expert routes and handoffs.
