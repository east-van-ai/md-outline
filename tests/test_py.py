"""Drive the real md_outline.py against every golden fixture, plus its CLI edges."""

import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = "skills/md-outline/md_outline.py"
FIXTURES = ROOT / "fixtures"
CASES = sorted(p.stem for p in FIXTURES.glob("*.md"))


def run(*args):
    """Run md_outline.py from the repo root and return the completed process."""
    return subprocess.run(
        [sys.executable, SCRIPT, *args], cwd=ROOT, capture_output=True, check=False
    )


@pytest.mark.parametrize("case", CASES)
def test_fixture(case):
    """
    Print exactly the fixture's answer.

    A .txt answer is stdout, with exit 0 and nothing on stderr. A .err answer
    is a refusal: stderr, with exit 1 and nothing on stdout.
    """
    result = run(f"fixtures/{case}.md")
    refusal = FIXTURES / f"{case}.err"
    if refusal.is_file():
        assert result.stdout == b""
        assert result.returncode == 1
        assert result.stderr == refusal.read_bytes()
    else:
        assert result.stderr == b""
        assert result.returncode == 0
        assert result.stdout == (FIXTURES / f"{case}.txt").read_bytes()


def test_every_fixture_has_its_answer():
    """Refuse a fixture with no answer, or with both a .txt and a .err."""
    counts = {
        c: (FIXTURES / f"{c}.txt").is_file() + (FIXTURES / f"{c}.err").is_file()
        for c in CASES
    }
    assert CASES
    assert [c for c, n in counts.items() if n != 1] == []


def test_missing_file():
    """Exit 1 and name the path when FILE does not exist."""
    result = run("fixtures/nope.md")
    assert result.returncode == 1
    assert result.stderr == b"md_outline.py: no such file: fixtures/nope.md\n"
    assert result.stdout == b""


def test_directory():
    """Exit 1 and name the path when FILE is a directory."""
    result = run("fixtures")
    assert result.returncode == 1
    assert result.stderr == b"md_outline.py: not a file: fixtures\n"
    assert result.stdout == b""


def test_no_arguments_prints_help():
    """Print the help and exit 0 when run bare."""
    result = run()
    assert result.returncode == 0
    assert result.stdout.startswith(b"usage: md_outline.py")
    assert result.stderr == b""


def test_two_arguments():
    """Leave a second FILE to argparse, which exits 2."""
    result = run("fixtures/basic.md", "fixtures/crlf.md")
    assert result.returncode == 2
    assert b"unrecognized arguments: fixtures/crlf.md" in result.stderr


def test_unknown_flag():
    """Leave an unknown flag to argparse, which exits 2."""
    result = run("--nope", "fixtures/basic.md")
    assert result.returncode == 2
    assert b"unrecognized arguments: --nope" in result.stderr


def test_version():
    """Print the program name and a 0.x.y version, then exit 0."""
    result = run("--version")
    assert result.returncode == 0
    assert re.fullmatch(rb"md_outline\.py 0\.\d+\.\d+\n", result.stdout)
    assert result.stderr == b""


def test_installed_name():
    """Name the program as it was run, as the md-outline entry point runs it."""
    code = (
        "import sys; sys.path.insert(0, 'skills/md-outline'); import md_outline; "
        "sys.argv = ['md-outline', 'fixtures/nope.md']; md_outline.main()"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], cwd=ROOT, capture_output=True, check=False
    )
    assert result.returncode == 1
    assert result.stderr == b"md-outline: no such file: fixtures/nope.md\n"
