"""The README's "Try it in 2 minutes" section, run on the example files it downloads."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

from conftest import Workspace, digest

PROJECT = Path(__file__).resolve().parent.parent
BOOKSHOP = PROJECT / "examples" / "bookshop"
OPTIONS = ("--key", "order_id", "--identifier-columns", "postcode,isbn")


def quick_start_section() -> str:
    readme = (PROJECT / "README.md").read_text(encoding="utf-8")
    return readme.split("## Try it in 2 minutes", 1)[1].split("\n## ", 1)[0]


def lines(text: str) -> list[str]:
    # Git may check the example files out with Windows line endings.
    return text.replace("\r\n", "\n").strip().split("\n")


def test_quick_start_commands_give_the_documented_result(workspace: Workspace) -> None:
    for name in ("orders.csv", "orders-edited.csv"):
        shutil.copy(BOOKSHOP / name, workspace.folder / name)
    original, edited = workspace.folder / "orders.csv", workspace.folder / "orders-edited.csv"
    hashes = digest(original), digest(edited)

    code, out, err = workspace.run("check", original, edited, *OPTIONS)
    assert code == 1 and err == ""
    assert "CONFIRMED DAMAGE - the repair command will restore these (6)" in out
    assert "postcode: '150' -> '00150'" in out

    output = workspace.folder / "orders-repaired.csv"
    code, out, err = workspace.run("repair", original, edited, *OPTIONS, "--output", output)
    assert code == 0 and err == ""
    assert output.read_bytes() == (BOOKSHOP / "orders-expected.csv").read_bytes()
    assert (digest(original), digest(edited)) == hashes


def test_readme_matches_the_example_files() -> None:
    section = quick_start_section()
    # The commands in the README use the same options as the test above.
    commands = re.findall(r"^csv-safe-restore (?:check|repair) .*$", section, re.M)
    assert len(commands) == 2
    for command in commands:
        assert "orders.csv orders-edited.csv --key order_id --identifier-columns postcode,isbn" in command
    # The download links point at the files in examples/bookshop.
    for name in ("orders.csv", "orders-edited.csv"):
        assert f"/main/examples/bookshop/{name}\n" in section
    # The expected result shown in the README is the expected file.
    shown = section.split("```csv\n", 1)[1].split("```", 1)[0]
    assert lines(shown) == lines((BOOKSHOP / "orders-expected.csv").read_text(encoding="utf-8"))
    # The safety notes stand before the repair command.
    assert section.index("### Before you use `repair`") < section.index("csv-safe-restore repair")
