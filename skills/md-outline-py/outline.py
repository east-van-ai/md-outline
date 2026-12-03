"""
# ==============================================
# East Van AI -- AI for the rest of us!
# https://github.com/east-van-ai/md-outline
# contact: east-van-ai@proton.me
# license: MIT
# ==============================================

Print a Markdown file's heading outline, with the line range each section
covers. Read the outline first, then read only the lines that matter.

output:
    One line per heading, in file order: L<start>-L<end>, a space, then the
    heading's hashes and text. A section ends on the line before the next
    heading at the same level or shallower, or on the file's last line.
    A file with no headings prints nothing.

exit codes:
    0:     success, and this help
    1:     FILE is missing, a directory, or unreadable
    2:     a bad argument
"""

import argparse
import re
import sys

HEADING = re.compile(r" {0,3}(#{1,6})(?:[ \t]+(.*))?$")
FENCE_OPEN = re.compile(r" {0,3}(`{3,}|~{3,})(.*)$")
FENCE_CLOSE = re.compile(r" {0,3}(`{3,}|~{3,})[ \t]*$")
CLOSING_HASHES = re.compile(r"[ \t]+#+$")


def read_lines(path):
    """
    Read FILE and split it into lines the way an editor numbers them.

    Splits on \\n only and strips one trailing \\r per line. A final newline
    adds no line. A BOM is dropped, and stray bytes become U+FFFD.
    """
    with open(path, "rb") as handle:
        text = handle.read().decode("utf-8-sig", errors="replace")
    if text == "":
        return []
    lines = text.split("\n")
    if lines[-1] == "":
        lines.pop()
    return [line.removesuffix("\r") for line in lines]


def skip_front_matter(lines):
    """
    Return how many lines at the top are YAML front matter.

    Front matter opens with --- on line 1 and closes on the next --- or ...
    line. With no closing line, there is none.
    """
    if not lines or lines[0].rstrip() != "---":
        return 0
    for index in range(1, len(lines)):
        if lines[index].rstrip() in ("---", "..."):
            return index + 1
    return 0


def heading_text(rest):
    """Trim a heading's text and drop its optional closing run of hashes."""
    rest = (rest or "").strip()
    if rest.strip("#") == "":
        return ""
    return CLOSING_HASHES.sub("", rest).strip()


def extract_headings(lines):
    """
    Return (line_number, level, text) for every ATX heading outside a fence.

    Fences follow CommonMark: three or more backticks or tildes, closed only
    by the same character, at least as long, with nothing after it. A
    backtick fence's info string holds no backtick. An unclosed fence runs
    to the end of the file.
    """
    headings = []
    fence = None
    for number in range(skip_front_matter(lines) + 1, len(lines) + 1):
        line = lines[number - 1]
        if fence:
            closing = FENCE_CLOSE.match(line)
            if (
                closing
                and closing.group(1)[0] == fence[0]
                and len(closing.group(1)) >= len(fence)
            ):
                fence = None
            continue
        opening = FENCE_OPEN.match(line)
        if opening and not (opening.group(1)[0] == "`" and "`" in opening.group(2)):
            fence = opening.group(1)
            continue
        match = HEADING.match(line)
        if match:
            headings.append((number, len(match.group(1)), heading_text(match.group(2))))
    return headings


def section_ends(headings, total):
    """
    Return each heading's last line.

    A section ends on the line before the next heading at the same level or
    shallower, or on the file's last line.
    """
    ends = []
    for index, (_, level, _) in enumerate(headings):
        end = total
        for number, other, _ in headings[index + 1 :]:
            if other <= level:
                end = number - 1
                break
        ends.append(end)
    return ends


def format_outline(headings, ends):
    """Render one L<start>-L<end> line per heading."""
    return "".join(
        f"L{number}-L{end} {'#' * level} {text}".rstrip() + "\n"
        for (number, level, text), end in zip(headings, ends)
    )


def fail(message):
    """Print an outline.py error on stderr and exit 1."""
    sys.stderr.write(f"outline.py: {message}\n")
    sys.exit(1)


def main():
    """Parse the command line, read FILE, and print its outline."""
    parser = argparse.ArgumentParser(
        prog="outline.py",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "file", nargs="?", metavar="FILE", help="the Markdown file to outline"
    )
    args = parser.parse_args()
    if args.file is None:
        parser.print_help()
        return
    try:
        lines = read_lines(args.file)
    except FileNotFoundError:
        fail(f"no such file: {args.file}")
    except IsADirectoryError:
        fail(f"not a file: {args.file}")
    except OSError as error:
        fail(f"cannot read: {args.file}: {error.strerror}")
    headings = extract_headings(lines)
    sys.stdout.buffer.write(
        format_outline(headings, section_ends(headings, len(lines))).encode("utf-8")
    )


if __name__ == "__main__":
    main()
