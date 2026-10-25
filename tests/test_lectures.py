"""Run every example and every solution file of the course.

Examples print what they demonstrate and use ``assert`` to check that the results are what the
lecture says. Solutions check themselves the same way. If anything in the course stops working, or
stops matching its text, this test fails.
"""

from __future__ import annotations

import builtins
import runpy
from pathlib import Path

import pytest

LECTURES = Path(__file__).resolve().parent.parent / "lectures"
SCRIPTS = sorted([*LECTURES.glob("*/examples/*.py"), *LECTURES.glob("*/solutions.py")])


def test_every_lecture_is_complete() -> None:
    lectures = sorted(p for p in LECTURES.iterdir() if p.is_dir())
    assert lectures
    for lecture in lectures:
        assert (lecture / "README.md").is_file(), f"{lecture.name}: missing README.md"
        assert list((lecture / "examples").glob("*.py")), f"{lecture.name}: no examples"
        assert (lecture / "solutions.py").is_file(), f"{lecture.name}: missing solutions.py"


def test_scripts_are_plain_ascii() -> None:
    """Windows consoles often cannot print characters such as arrows or accents: keep scripts ASCII."""
    for script in SCRIPTS:
        text = script.read_text(encoding="utf-8")
        bad = sorted({ch for ch in text if ord(ch) > 127})
        assert not bad, f"{script.relative_to(LECTURES)}: non-ASCII characters {bad}"


@pytest.mark.parametrize(
    "script",
    SCRIPTS,
    ids=lambda p: f"{p.parent.name if p.name == 'solutions.py' else p.parent.parent.name}/{p.name}",
)
def test_script_runs(
    script: Path, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    def no_input(prompt: str = "") -> str:
        raise AssertionError(f"{script.name} called input(); examples must run without a keyboard")

    monkeypatch.setattr(builtins, "input", no_input)
    monkeypatch.chdir(tmp_path)  # files the scripts write land in a temporary folder
    runpy.run_path(str(script), run_name="__main__")
    assert capsys.readouterr().out.strip(), f"{script.name} prints nothing"
