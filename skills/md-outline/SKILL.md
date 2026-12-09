---
name: md-outline
description: Print a Markdown file's heading outline with the line range of each section. Use before reading a long .md file, then read only the lines you need.
---

# md-outline: a Markdown outline with line ranges

`md_outline.py` prints every heading in a Markdown file with the lines its
section covers. Read the outline, then do a ranged read of only the section
the task needs, instead of loading the whole file.

## When to run it

Before reading a Markdown file long enough that loading it whole is a waste:
a design doc, a long README, an AGENTS.md, a changelog. Skip it for a short
file, or one already read this session.

Never use `grep -n "^#"` instead. It lists shell comments inside code fences
as headings, and it cannot say where a section ends.

## Usage

`md_outline.py` sits in the same folder as this SKILL.md. Run it with that
folder's real path:

```bash
python3 <this skill's folder>/md_outline.py FILE
```

- One FILE per run. A second one is an error.
- It only reads FILE, never writes to it, and never reads piped input.
- Standard library only, Python 3.9 or later. Nothing to install.

## Output

One line per heading, in file order:

```text
L1-L178 # md-outline DESIGN
L3-L12 ## The boundary
L13-L53 ## Output format
...
L111-L141 ## The command line
L135-L141 ### Exit codes
L142-L148 ## Python floor
```

- `L<start>-L<end>` is the section's first and last line, 1-indexed, the
  same numbers an editor and a ranged read use.
- A section ends on the line before the next heading at the same level or
  shallower, or on the file's last line. So a parent's range covers its
  subsections.
- The hash count is the level. Closing hashes are dropped (`## Foo ##`
  prints `## Foo`). An empty heading prints its hashes alone.
- YAML front matter, when there is any, comes first as `L1-L4 front matter`,
  with no hashes. It often holds a name and description worth reading.
- **No output means no headings and no front matter.** That is still a
  success.

To read a section, take its start and end and read only those lines. For
`L111-L141`, read from line 111, 31 lines.

## What counts as a heading

- ATX headings: up to three leading spaces, one to six `#`, then a space, a
  tab, or the end of the line. `#tag`, `#######`, and `\#` are not headings.
- Nothing inside a fenced code block counts, by CommonMark's fence rule. An
  unclosed fence runs to the end of the file, so headings after it are not
  listed.
- YAML front matter at the top is listed as one line, never searched for
  headings. Without a closing `---` or `...` line, it is not front matter.
- Setext headings (text underlined with `===` or `---`) are not listed.

## Exit codes

| Command line | Result | Exit |
| --- | --- | --- |
| `md_outline.py` | help | 0 |
| `md_outline.py FILE` | the outline, maybe empty | 0 |
| `md_outline.py no/such.md` | `md_outline.py: no such file: no/such.md` | 1 |
| `md_outline.py some/dir` | `md_outline.py: not a file: some/dir` | 1 |
| `md_outline.py old.md` | `md_outline.py: old.md is not UTF-8 text (line 3)` | 1 |
| `md_outline.py FILE OTHER` | argparse rejects the extra argument | 2 |
| `md_outline.py --nope FILE` | argparse rejects the flag | 2 |
| `md_outline.py --version` | `md_outline.py 0.x.y` | 0 |

- `0`: success, the help, and `--version`
- `1`: FILE is missing, a directory, unreadable, or not UTF-8, as
  `md_outline.py: <what>` on stderr, and no outline
- `2`: argparse's own errors

## Why it works this way

The reasoning behind the output format and the parsing rules is in
[DESIGN.md](https://github.com/east-van-ai/md-outline/blob/main/docs/DESIGN.md).
