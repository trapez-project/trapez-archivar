# Changelog

All notable changes to the Trapez archivar are recorded here, in the format of
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- **The repository**, as a scaffold: a Node build with no DOM in it, a lint
  boundary, CI, and a placeholder that imports
  [`@trapez-project/matrix-core`](https://github.com/trapez-project/trapez-matrix-core)
  and uses it. That placeholder is not decoration — it is what keeps the
  shared library honest about running outside a browser.

- **[doc/threat-model.md](doc/threat-model.md)**, started early and openly
  unfinished, because the questions it asks have to be answered before any
  archiving code exists, not after.

### Changed

- **Dependabot leaves TypeScript on 6**, as the other two repositories do:
  `typescript-eslint` cannot read the TypeScript 7 compiler API yet, and three
  repositories disagreeing about the compiler would be worse than being one
  version behind.

### Not added

- Any archiving. Nothing here reads a room, and nothing writes an archive.
  Implementation follows Trapez M5.
