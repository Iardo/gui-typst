# Changelog

## [Unreleased]

## [0.1.0] - 2026-12-15

First versioned release.


### Breaking Changes

- The module moved from `source/designdoc/source` to `source/designdoc`, update your imports.


### Features

#### New ones

- Design document components and theme for Typst.
- `python run.py test` task that compiles the sample document.
- `version` file as the only place with the version number.


### Improvements

- Fonts and code themes moved to `assets/`.
- `python run.py test` now fails when Typst cannot compile the sample document.
- `python run.py test` now runs on Linux and macOS, not only on Windows.


### Documentation

- Added a `readme.md` for the project and for the module.
- Added the MIT `LICENSE` and the licenses of the third party code themes.
