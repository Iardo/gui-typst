# LLM Config

This folder is the one real copy of every rule, skill, and script that LLMs coding agents use in this repo.

## Why `.llms/`

Different tools look for this content in different places.
Keeping two separate copies would drift out of sync, so instead the other tools configuration folders are junctions (Windows) or symlinks (Linux/macOS) pointing back at this folder, and the root `CLAUDE.md` links to `.llms/AGENTS.md`, as a symlink (Linux/macOS) or a hardlink (Windows). Edit a file once, in here, and every tool sees the change.

## Folders

| Folder       | What it's for                                         |
| ------------ | ----------------------------------------------------- |
| `commands/`  | Own commands, invoked with `/`                        |
| `plans/`     | Implementation plans, one per spec                    |
| `rules/`     | Instructions loaded into every task                   |
| `skills/`    | Reference docs an agent reads on demand               |
| `specs/`     | Specs that describe what to build                     |
| `temps/`     | Temporary support files                               |
| `workflows/` | Multi step workflows                                  |

The file `env.md` stores global variables the project uses internally, for skills to read.

## Setup

After cloning this repo, run one of these once to create the links and the root `CLAUDE.md` link:

```bash
.llms/linkdirs.sh    # Linux/MacOS
.llms/linkdirs.bat   # Windows
```

Safe to re-run any time, for example if a link ever gets deleted by accident.

## Available Skills

No skills defined yet.
Once a project adds skills under `.llms/skills/`, list each one here as a row with its path and what it covers.

| Skill | What it covers  |
| ----- | --------------- |
|       |                 |
