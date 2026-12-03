"""Drive the real outline.py against every golden fixture, plus its CLI edges."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = "skills/md-outline-py/outline.py"
FIXTURES = ROOT / "fixtures"
CASES = sorted(p.stem for p in FIXTURES.glob("*.md"))


def run(*args):
    """Run outline.py from the repo root and return the completed process."""
    return subprocess.run(
        [sys.executable, SCRIPT, *args], cwd=ROOT, capture_output=True, check=False
    )


@pytest.mark.parametrize("case", CASES)
def test_fixture(case):
    """Print exactly the fixture's .txt, with exit 0 and nothing on stderr."""
    result = run(f"fixtures/{case}.md")
    assert result.stderr == b""
    assert result.returncode == 0
    assert result.stdout == (FIXTURES / f"{case}.txt").read_bytes()


def test_every_fixture_has_its_answer():
    """Refuse a fixture added without its expected output."""
    missing = [c for c in CASES if not (FIXTURES / f"{c}.txt").is_file()]
    assert CASES
    assert missing == []


def test_missing_file():
    """Exit 1 and name the path when FILE does not exist."""
    result = run("fixtures/nope.md")
    assert result.returncode == 1
    assert result.stderr == b"outline.py: no such file: fixtures/nope.md\n"
    assert result.stdout == b""


def test_directory():
    """Exit 1 and name the path when FILE is a directory."""
    result = run("fixtures")
    assert result.returncode == 1
    assert result.stderr == b"outline.py: not a file: fixtures\n"
    assert result.stdout == b""


def test_no_arguments_prints_help():
    """Print the help and exit 0 when run bare."""
    result = run()
    assert result.returncode == 0
    assert result.stdout.startswith(b"usage: outline.py")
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
