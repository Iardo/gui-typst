# designdoc

Rules for how anything in this project is written.
These apply always, to every file, comment, docstring, and skill, and are loaded here so they are never missed.

## Project

Template of components and theme for design documents in Typst, used by `tpl-typst`.

- `CHANGELOG.md` lists the changes of each version, update it together with `version`.
- `assets/` holds the fonts and code themes.
- `licenses/` holds the licenses of third party components.
- `python run.py test` compiles the sample document.
- `scripts/` holds the scripts, each one inside a group folder and registered in `run.py`.
- `source/designdoc/` holds the module, `main.typ` is its entry point.
- `version` is the only place with the version number.

## Environment file

The file `.llms/env.md` stores global variables the project uses internally.
They are not necessarily defined anywhere else, like a shell or a `.env` file.
Skills read them to get context about the project, so keep the file up to date.

## Reference skills

These hold the project's own rules and data.
They are not loaded up front, read the one that covers the area a task touches, before starting on it.

No skills defined yet.
Once a project adds skills under `.llms/skills/`, list each one here as a row with its path and what it covers.

| Skill | What it covers  |
| ----- | --------------- |
|       |                 |
