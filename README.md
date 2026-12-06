# md-outline - a Markdown outline with line ranges

![CI](https://github.com/east-van-ai/md-outline/actions/workflows/ci.yaml/badge.svg)

Print every heading in a Markdown file, paired with the lines its section
covers. One short outline in, then a ranged read of only the part that
matters.

## Why

An AI assistant reads a long Markdown file the expensive way. It loads the
whole thing to find the one section it needs. A design doc or an AGENTS.md
runs to hundreds of lines, and the assistant pays for every one of them.

`md-outline` hands over the map first. Here it is on this repo's own design
doc:

```bash
python3 skills/md-outline/md_outline.py docs/DESIGN.md
```

```text
L1-L176 # md-outline DESIGN
L3-L12 ## The boundary
L13-L53 ## Output format
L54-L59 ## Where a section ends
L60-L74 ## Line numbers
L75-L97 ## What counts as a heading
L98-L108 ## One file and fixtures
L109-L139 ## The command line
L133-L139 ### Exit codes
L140-L146 ## Python floor
L147-L161 ## Packaging
L162-L176 ## Use of AI
```

Each line is a heading and the first and last line of its section. A
parent's range covers its subsections. With that in hand, an assistant
that needs the parsing rules reads lines 75 to 97 and nothing else.

`grep -n "^#"` looks like it does the same job. It does not. A short file
with a shell snippet shows why:

```bash
grep -n "^#" fixtures/fence-comments.md
```

```text
1:# Setup
4:# install
6:# run
9:## Usage
```

Lines 4 and 6 are shell comments inside a code block, not headings.
`md-outline` gets it right:

```text
L1-L11 # Setup
L9-L11 ## Usage
```

And grep cannot say where a section ends, which is the whole point of a
ranged read. `md-outline` skips code fences and lists YAML front matter as
one line. Its line numbers match the ones an editor shows.

## Wire it into your agent

`md-outline` ships as an agent skill: a folder with a `SKILL.md` that tells
the assistant when to reach for the tool, and the script itself. The
assistant runs it on its own, the moment a long Markdown file comes up.

The skill folder is
[skills/md-outline](https://github.com/east-van-ai/md-outline/tree/main/skills/md-outline).
It needs nothing but `python3`, 3.9 or newer, which is what a Mac ships
with.

For Claude Code, copy the folder into your skills:

```bash
cp -r skills/md-outline ~/.claude/skills/
```

Or install it with the skills.sh CLI:

```bash
npx skills add east-van-ai/md-outline
```

For Claude.ai, zip the folder with the folder itself at the root, then
upload it under Customize > Skills:

```bash
git archive --format=zip --prefix=md-outline/ \
    -o md-outline.zip HEAD:skills/md-outline
```

## Use it yourself

Install it from PyPI as a command, with uv or pipx:

```bash
uv tool install md-outline
```

```bash
pipx install md-outline
```

Then point it at any Markdown file:

```bash
md-outline README.md
```

From a clone, `python3 skills/md-outline/md_outline.py README.md` does
the same with no install.

It reads one file and prints its outline. It never writes to the file, so
it is safe to point at anything. A file with no headings and no front matter
prints nothing.

## More documentation

- [Design](https://github.com/east-van-ai/md-outline/blob/main/docs/DESIGN.md):
  the output format, the parsing rules, and the reasons
- [Skill](https://github.com/east-van-ai/md-outline/blob/main/skills/md-outline/SKILL.md):
  the command line, written for an agent
- [Changelog](https://github.com/east-van-ai/md-outline/blob/main/CHANGELOG.md):
  project history and releases

## Use of AI

Code and documentation are written in collaboration with remote and local AI; design
decisions, code review, semantic and auditory review, and final judgement stay human.

---

**East Van AI** · AI for the rest of us! · Vancouver, BC, Canada

[github.com/east-van-ai](https://github.com/east-van-ai) · <east-van-ai@proton.me>

Copyright (c) 2026 Go Nakamaru
