# md-outline DESIGN

## The boundary

md-outline reads one Markdown file and prints its heading outline, with
the line range each section covers. It never writes to the file. The
reader is an agent: it reads the outline first, then reads only the lines
that matter.

Writing a table of contents into the file is out. That is a different
job, for a person reading a rendered page.

## Output format

One line per heading, in file order:

```text
L41-L77 ## Architecture
```

- `L<start>-L<end>`, one space, then the heading's hashes and text.
- No indentation. The hash count already gives the level, and indentation
  costs tokens on every line of every call.
- No anchors. They serve a rendered page, not a ranged read.
- Closing hashes are dropped and outer whitespace trimmed. Nothing else in
  the text is normalized, so the line still reads as the heading in the file.
- A file with no headings prints nothing and exits 0. An empty outline is
  an answer, not an error.

Padding the range column so the headings line up was left out. It reads
better to a person, and it costs tokens on every line for a reader that
does not need it.

The format is a contract. A model learns it from the skill, so any change
to it is a breaking change.

## Where a section ends

A section ends on the line before the next heading at the same level or
shallower, or on the file's last line. A parent's range therefore covers
its subsections, and reading a parent's range reads the whole branch.

## Line numbers

Line numbers are the ones an editor shows, and the ones a ranged read takes.
Three rules keep them there.

- **Lines split on `\n` only.** A trailing `\r` is stripped per line, so a
  CRLF file numbers the same. Python's `str.splitlines()` also splits on
  `\x0b`, `\x1c`, ` `, and others, so its numbers drift from an
  editor's.
- **A final newline adds no line.** `a\nb\n` has two lines, as `wc -l` and
  every editor count it.
- **Bytes are read as UTF-8 with replacement.** A BOM is dropped, so it never
  hides a heading on line 1. A stray byte becomes U+FFFD instead of a crash,
  and the line count stays the same.

## What counts as a heading

- **ATX headings only:** up to three leading spaces, one to six `#`, then a
  space, a tab, or the end of the line. Four spaces is indented code.
  `#tag` and `#######` are not headings.
- **Fenced code follows CommonMark.** A fence opens on three or more
  backticks or tildes, indented up to three spaces. It closes only on the
  same character, at least as long, with nothing after it but whitespace.
  A looser rule, closing on any fence-looking line, breaks on a document
  that shows a fenced example inside a longer fence. Skill files do this
  all the time.
- **An unclosed fence runs to the end of the file,** as CommonMark has it.
  Headings after it are not listed.
- **YAML front matter is skipped:** a `---` on line 1, through the next line
  that is `---` or `...`. A `# comment` in YAML is not a heading. With no
  closing line there is no front matter, and line 1 is ordinary text.

Setext headings, text underlined with `===` or `---`, are out. They are
rare in the docs this serves, and `---` under a paragraph is ambiguous with
a thematic break. Container blocks are not parsed either: a fence inside a
blockquote or a deeply nested list item is not recognized as one.

## One file and fixtures

The tool is one file, standard library only, with no build step and no
install. A skill folder is copied or uploaded as is, so anything beyond one
file is something to break. A version in another language is a project of
its own, not a second implementation in this repo.

`fixtures/` is the spec. Each `<case>.md` sits beside `<case>.txt`, the
exact bytes it must print. A behaviour change starts as a changed or new
case, so the fixtures, not review, decide what the tool does.

## The command line

```text
python3 outline.py FILE
```

- One FILE. A second one is argparse's error.
- Run bare, it prints the help and exits 0. A bare command is a question.
- Stdin is never read. The skill always has a path, and a piped stream has
  no line numbers worth reading back.

There is no command word, no `version`, and no banner. The tool is one file
run by path from a skill folder, never installed, so there is no package
metadata to read a version from. The repo's release tag is the version.

### Exit codes

- `0`: success, and the help
- `1`: FILE is missing, a directory, or unreadable, printed as
  `outline.py: <what>` on stderr
- `2`: argparse's own errors, such as a second FILE or an unknown flag

## Python floor

3.9. Apple's stock `/usr/bin/python3` is 3.9, and a skill runs on whatever
bare `python3` the machine has. 3.9 is past end of life, but it is still the
default on every Mac without Homebrew or pyenv. So `outline.py` uses no
newer syntax.

## Packaging

The skill is a folder under `skills/`, one of the places the skills.sh CLI
looks. Claude.ai takes a ZIP with the skill folder at its root, built from a
release tag with `git archive`, so only committed files go in.

## Use of AI

Both the use of AI and its disclosure are deliberate. Code and documentation in
this project are written in collaboration with Artificial Intelligence (AI). The
division of labour: the AI explores, challenges assumptions and edge cases, and
drafts; the human initiates, drafts the designs, explores alongside the AI,
reviews every change, and decides what gets committed.

---

**East Van AI** · AI for the rest of us! · Vancouver, BC, Canada

[github.com/east-van-ai](https://github.com/east-van-ai) · <east-van-ai@proton.me>

Copyright (c) 2026 Go Nakamaru
