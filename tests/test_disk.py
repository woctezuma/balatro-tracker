from pathlib import Path

from src.disk import load_text, save_text


def test_save_and_load_round_trip(tmp_path: Path) -> None:
    fname = str(tmp_path / "test.lua")
    save_text("return {}", fname)
    assert load_text(fname) == "return {}"
