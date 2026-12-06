---
name: simulation-runs
description: Record, find, and reproduce scientific simulations across machines. Use when preparing, launching, tracking, or importing a simulation run, or looking up its parameters, code revision, location, or results.
---

# Simulation Runs

Keep one record per execution attempt in the user's cross-project register.
Record substantive simulation runs as part of launching or following them.
A retry gets its own ID and a link to the preceding attempt. Update the same
record as a queued or running job progresses. A proposed run stays marked
planned until there is evidence that it launched.

## Record a run

1. Find the existing `simulation-register/RUNS.md` in the workspace or an
   ancestor. An explicit register path or `SIMULATION_REGISTER` can select a
   shared register from another directory. Keep run data outside the installed
   skill so reinstalling the skill preserves the history.
2. Prepare a temporary folder named with a stable run ID, for example
   `20261005T070028Z-ale-dg-l6`. Start its `run.md` from the
   [run record template](assets/run.md). Use an existing campaign manifest,
   job receipt, and frozen parameter files when available.
3. Capture the inputs that actually reached the solver. Include parameter
   files, command-line and environment overrides, generated defaults where
   relevant, mesh, initial or restart state, seed, and preprocessing. Copy
   small inputs into the record and record SHA-256 hashes. For large data,
   retain a durable machine and path or artifact URI plus its checksum.
4. Identify the source that built the executable. Record the repository, full
   commit, build options, dependencies and executable hash or container digest.
   For a dirty Git tree, `git diff --binary HEAD` captures staged and unstaged
   tracked changes. Preserve relevant untracked source separately, or keep a
   complete source snapshot with its hash. A build receipt can
   establish provenance for an executable built before the current checkout.
5. Capture the execution host or cluster, absolute working directory, exact
   command and relevant environment, rank/thread/GPU layout, scheduler/job
   ID, and timestamps. Distinguish the execution host, submission host, and
   archive location. For remote jobs use metadata from that job. Record only
   settings needed for reproduction and omit credentials.
6. Publish the folder with the helper below. On completion, update the existing
   `run.md` with terminal status, exit code, output locations, and the
   observable and tolerance that would verify a replay. Refresh the index.
   For historical imports, identify the evidence and mark missing facts in
   the record. Today's checkout, host, and defaults describe today's system.

## Use the register

Run the helper on the Linux or macOS registry machine using Python 3.9+ and
PyYAML. Paths below are relative to the skill directory. [Register helper](scripts/register.py)

```sh
python3 scripts/register.py --registry /path/to/simulation-register --add /tmp/draft/RUN-ID
python3 scripts/register.py --registry /path/to/simulation-register
python3 scripts/register.py --registry /path/to/simulation-register --check
```

The first command copies a prepared record and its attached files. The second
rebuilds the Markdown list after an edit. The third checks that the saved list
matches the records. Within an indexed workspace the helper finds the register
from the working directory. Use the absolute script path when running there.

For lookup, open the list, follow the run link, and report its host, directory,
revision and inputs. For a requested replay, verify input identities and use a
fresh output directory. Link the new attempt to the original and compare the
specified observable with its recorded tolerance. A request to record or find
a simulation needs only its provenance.
