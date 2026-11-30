# Workflow and task selection

## Start

From the installed skill folder run the Python standard-library CLI. In these examples PROJECT is a new channel folder for init and that same folder for later commands. The commands can also be run by absolute script path from elsewhere. Use Python 3.11 or later.

```powershell
python scripts/workflow.py init "PROJECT"
python scripts/workflow.py check-setup "PROJECT"
python scripts/workflow.py next "PROJECT"
python scripts/workflow.py status "PROJECT"
python scripts/workflow.py validate "PROJECT" "R001:creative"
python scripts/workflow.py complete "PROJECT" "R001:creative"
python scripts/workflow.py wait "PROJECT" "R001:recording" "Need a phone take and the mock checkout slide"
python scripts/workflow.py resume "PROJECT" "R001:recording"
python scripts/workflow.py batch "PROJECT" batch-001 --size 3
python scripts/workflow.py import-metrics "PROJECT" "results.csv"
python scripts/workflow.py score "PROJECT" batch-001 --platform linkedin --metric qualified_signups --age-hours 168 --tolerance-hours 24 --min-views 500
```

Prefer starting with the live default. Create a fresh project with init --mode simulation for a rehearsal. Init protects an existing folder. Validation checks required fields and local asset presence. Editorial judgment, media playback, source verification and authorized publication happen in their relevant stages. The CLI serializes state and metrics writes. If a command is interrupted and leaves .workflow.lock behind, confirm the command has exited before removing that lock.

## Normal progression

1. Setup. Use the [strategy handoff](channel-intake.md#strategy-before-positioning) to establish or reuse the objective, content job, and measurement. Then use Positioning to establish audience, promise, channel, capacity, profile, and proof.
2. Reference research. Begin with five channels and three practicable reference formats. Put weak or missing metric evidence in the evidence limits section.
3. First reps. R001–R003 each run creative → recording → edit. Save one review and improvement for each rep. Use the same setup when feasible. Practice publishing is optional and outside the tracked practice stages. If a user authorizes it, use the publishing handoff and log the result.
4. First batch. Register batch-001 after practice reflection. The default is ten. Choose a smaller batch when requested or needed for capacity and record how it affects the planned test. Fill and complete the plan before producing its registered IDs. Each video runs creative → recording → edit → publish. The batch review opens after all publish handoffs. Capture metrics at the agreed age and explicitly handle unavailable or insufficient samples in the review. A missing publication blocks the standard full-batch review. Label a review of a partial cohort and leave the full-batch task open.
5. Next batch. Record the review decision and pattern update, register batch-002, and finish its plan. Repeat for later batches. Scale or delegate when the requested work or evidenced bottleneck warrants it.

## Choose the next executable task

- Honor a specific in-scope user request first. Check current artifacts for the requested item. For existing video work with usable inputs, use the specialist directly within the project even when no matching task is registered.
- On Continue, resume waiting items whose required artifact has arrived. Use next for the default order. When the request narrows the goal or batch, select eligible work within that scope and explain why. Check the required asset before resuming a waiting task. A waiting task does not block independently ready videos.
- On a blocked approval or missing asset, record the exact file or decision, where it belongs, and a usable example. Continue authorized work with available inputs. Keep externally constrained work waiting when only that work remains.
- Separate structural checks from editorial judgment. Fix defects where the relevant artifact lives. Complete only after review. Verify each downstream handoff if an already reviewed input changes.
- Stop at the scope requested by the user, or when the only remaining work requires an external input. Planning a batch ends after its slot plan passes review unless production was also requested.

For a new session, the file handoff is channel.md → state.json → current batch plan → active video brief → relevant artifact → latest review and learnings. Status flags changed handoffs using approved records. Check the actual artifacts when availability, evidence or review quality matters.
