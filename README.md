# Phasekeeper

Phasekeeper is an installable Codex plugin for board-first project workflow. It makes Codex phase-aware, auditable, and easier to resume across long-running software projects.

Phasekeeper gives a repo:

- `AGENTS.md` agent operating rules
- `WORKFLOW.md` process manual
- `docs/boards/README.md` active phase index
- phase board and phase spec templates
- `PROGRESS.md` historical session archive

## Repository Layout

This repository is a Codex marketplace root:

```text
.agents/plugins/marketplace.json
plugins/phasekeeper/
```

The plugin itself lives in `plugins/phasekeeper/`.

## Install Locally

From a Codex environment that can install local plugins, add this repository as a local marketplace source.

For local development, keep this repository at:

```text
/Users/deepaksingh/projects/phasekeeper
```

Add the local marketplace:

```bash
codex plugin marketplace add /Users/deepaksingh/projects/phasekeeper
```

Then install or enable the `phasekeeper` plugin from Codex's plugin UI. The current Codex CLI exposes marketplace add/remove/upgrade; plugin enablement is handled by the plugin UI/config flow.

Expected marketplace entry:

```text
.agents/plugins/marketplace.json -> ./plugins/phasekeeper
```

## Use

In a target repo, ask Codex:

```text
Use Phasekeeper to set up this repo.
```

Codex should run:

```bash
python3 /path/to/phasekeeper/plugins/phasekeeper/scripts/init_phasekeeper.py /path/to/target-repo
```

The script creates missing workflow files and refuses to overwrite existing files unless `--force` is provided.

## Daily Workflow

Start a session:

```text
Start this session with Phasekeeper.
```

Codex reads the board index, active board, active spec, workflow rules, and open issues. It then reports:

```text
Phase NN, Step K of N. Open issues: N. Next up: <description>. Ready?
```

Close a session:

```text
Close this session with Phasekeeper.
```

Codex updates board status, references, tests, work log, `PROGRESS.md`, checks git status/log, and hands back the exact next step.

## Development

Run tests:

```bash
python3 -m pytest tests -q
```

Validate the init script manually:

```bash
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo --force
```
