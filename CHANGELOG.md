# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

## [0.1.0] - 2026-12-03

### Added

- `md-outline-py` skill: `outline.py FILE` prints each heading with the line range
  its section covers, as `L<start>-L<end> ## Heading`
- Code fences (CommonMark rule) and YAML front matter are skipped
- Line numbers match an editor's, for CRLF files, a BOM, and invalid UTF-8 too
- Golden fixtures in `fixtures/`, the byte-exact spec for the output
