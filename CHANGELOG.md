# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

## [0.2.2] - 2026-12-09

### Changed

- **Breaking:** a file that is not UTF-8 is refused with exit 1, naming the line of
  the first bad byte; it used to print an outline with U+FFFD for the bad bytes

## [0.2.1] - 2026-12-06

### Changed

- Internal refactor; the command and its output are unchanged

## [0.2.0] - 2026-12-05

### Added

- `md-outline` command, installable from PyPI
- `--version` prints the program name and version
- CI on GitHub Actions, testing Python 3.9 to 3.15 and publishing releases to PyPI

### Changed

- **Breaking:** the skill is `md-outline`, in `skills/md-outline/`, and its script is
  `md_outline.py`, not `md-outline-py` and `outline.py`; replace the whole folder
- **Breaking:** YAML front matter prints as its own outline line,
  `L1-L4 front matter`, before the headings

## [0.1.0] - 2026-12-03

### Added

- `md-outline-py` skill: prints each heading with the line range its section covers
- Code fences (CommonMark rule) and YAML front matter are skipped
- Golden fixtures in `fixtures/`, the byte-exact spec for the output
