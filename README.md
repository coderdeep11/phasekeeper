# Phasekeeper

Phasekeeper is an installable Codex plugin for board-first project workflow. It makes Codex phase-aware, auditable, and easier to resume across long-running software projects.

Phasekeeper gives a repo:

- `AGENTS.md` agent operating rules
- `WORKFLOW.md` process manual
- `docs/boards/README.md` active phase index
- phase board and phase spec templates
- `PROGRESS.md` historical session archive

The core idea is simple: every implementation session starts from the active phase board, not from chat memory.

## Repository Layout

This repository is a Codex marketplace root:

```text
.agents/plugins/marketplace.json
plugins/phasekeeper/
```

The plugin itself lives in `plugins/phasekeeper/`.

## Requirements

- Codex CLI with plugin marketplace support
- Python 3 for the repository initializer script

## Install

Clone or check out this repository, then add it as a local Codex marketplace.

From GitHub after publishing:

```bash
git clone https://github.com/coderdeep11/phasekeeper.git
codex plugin marketplace add /path/to/phasekeeper
```

From an existing local checkout:

```bash
codex plugin marketplace add /path/to/phasekeeper
```

Then install or enable the `phasekeeper` plugin from Codex's plugin UI. The current Codex CLI exposes marketplace add/remove/upgrade; plugin enablement is handled by the plugin UI/config flow.

If the UI is unavailable, enable the plugin in Codex config:

```toml
[plugins."phasekeeper@phasekeeper-marketplace"]
enabled = true
```

Local config may point to your checkout path. Do not commit machine-local paths to public docs or shared repository files.

## Set Up A Repo

In a target repo, ask Codex:

```text
Use Phasekeeper to set up this repo.
```

Codex should create:

```text
AGENTS.md
WORKFLOW.md
PROGRESS.md
docs/boards/README.md
docs/boards/phase-board.template.md
docs/specs/phase-spec.template.md
```

Direct script fallback:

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

## Update Or Remove

For a local path marketplace, edits in the checkout are already the source. Start a new Codex session if plugin metadata or skills were changed.

For a Git-backed marketplace, refresh Codex's local copy:

```bash
codex plugin marketplace upgrade phasekeeper-marketplace
```

Remove the marketplace:

```bash
codex plugin marketplace remove phasekeeper-marketplace
```

## Development

Run tests:

```bash
python3 -m pytest tests -q
```

Validate the init script manually:

```bash
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo-repo
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo-repo
python3 plugins/phasekeeper/scripts/init_phasekeeper.py /tmp/phasekeeper-demo-repo --force
```

Validate package metadata:

```bash
python3 -m json.tool .agents/plugins/marketplace.json >/dev/null
python3 -m json.tool plugins/phasekeeper/.codex-plugin/plugin.json >/dev/null
```

## Publish Checklist

Before linking this from a public marketplace or README elsewhere:

- Create the GitHub repository.
- Confirm install examples point at the published GitHub owner.
- Keep local filesystem paths out of committed docs.
- Run tests and metadata validation.
