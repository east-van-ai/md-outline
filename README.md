# md-outline - a Markdown outline with line ranges

Print every heading in a Markdown file, paired with the lines its section
covers. One short outline in, then a ranged read of only the part that
matters.

## Why

An AI assistant reads a long Markdown file the expensive way. It loads the
whole thing to find the one section it needs. A design doc or a CLAUDE.md
runs to hundreds of lines, and the assistant pays for every one of them.

`md-outline` hands over the map first. Here it is on this repo's own design
doc:

```bash
python3 skills/md-outline-py/outline.py docs/DESIGN.md
```

```text
L1-L140 # md-outline DESIGN
L3-L12 ## The boundary
L13-L36 ## Output format
L37-L42 ## Where a section ends
L43-L57 ## Line numbers
L58-L79 ## What counts as a heading
L80-L90 ## One file and fixtures
L91-L112 ## The command line
L106-L112 ### Exit codes
L113-L119 ## Python floor
L120-L125 ## Packaging
L126-L140 ## Use of AI
```

Each line is a heading and the first and last line of its section. A
parent's range covers its subsections. With that in hand, an assistant
that needs the parsing rules reads lines 58 to 79 and nothing else.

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
ranged read. `md-outline` skips code fences and YAML front matter, and its
line numbers match the ones an editor shows.

## Wire it into your agent

`md-outline` ships as an agent skill: a folder with a `SKILL.md` that tells
the assistant when to reach for the tool, and the script itself. The
assistant runs it on its own, the moment a long Markdown file comes up.

[skills/md-outline-py](skills/md-outline-py) is the Python version. It needs
nothing but `python3`, 3.9 or newer, which is what a Mac ships with.

For Claude Code, copy the folder into your skills:

```bash
cp -r skills/md-outline-py ~/.claude/skills/
```

Or install it with the skills.sh CLI:

```bash
npx skills add east-van-ai/md-outline
```

For Claude.ai, zip the folder with the folder itself at the root, then
upload it under Customize > Skills:

```bash
git archive --format=zip --prefix=md-outline-py/ \
    -o md-outline-py.zip HEAD:skills/md-outline-py
```

## Run it by hand

```bash
python3 skills/md-outline-py/outline.py README.md
```

It reads one file and prints its outline. It never writes to the file, so
it is safe to point at anything. A file with no headings prints nothing.

## More documentation

- [Design](docs/DESIGN.md): the output format, the parsing rules, and the reasons
- [Skill](skills/md-outline-py/SKILL.md): the command line, written for an agent
- [Changelog](CHANGELOG.md): project history and releases

## Use of AI

Code and documentation are written in collaboration with remote and local AI; design
decisions, code review, semantic and auditory review, and final judgement stay human.

---

**East Van AI** · AI for the rest of us! · Vancouver, BC, Canada

[github.com/east-van-ai](https://github.com/east-van-ai) · <east-van-ai@proton.me>

Copyright (c) 2026 Go Nakamaru
