import argparse
from pathlib import Path

import pytest

from format_lua import main, parse_args


def test_parse_args_requires_language_or_input() -> None:
    with pytest.raises(SystemExit):
        parse_args([])


def test_parse_args_accepts_language() -> None:
    args = parse_args(["--sort", "--language", "fr"])
    assert args.apply_sort
    assert args.language == "fr"
    assert args.input_fname == ""


def test_parse_args_accepts_input() -> None:
    args = parse_args(["--input", "in.lua"])
    assert args.input_fname == "in.lua"


def test_main_sorts_and_formats_input_file(tmp_path: Path) -> None:
    input_fname = tmp_path / "in.lua"
    input_fname.write_text('return {\n\t["b"] = 1,\n\t["a"] = 2,\n}', encoding="utf8")
    output_fname = tmp_path / "out.lua"
    args = argparse.Namespace(
        apply_sort=True,
        language="",
        input_fname=str(input_fname),
        output_fname=str(output_fname),
    )
    main(args)
    assert output_fname.read_text(encoding="utf8") == "return {\n\ta = 2,\n\tb = 1,\n}"


def test_main_uses_language_to_select_input(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    localization = tmp_path / "localization"
    localization.mkdir()
    fname = localization / "fr.lua"
    fname.write_text('return {\n\t["b"] = 1,\n\t["a"] = 2,\n}', encoding="utf8")
    monkeypatch.chdir(tmp_path)
    args = argparse.Namespace(
        apply_sort=True,
        language="fr",
        input_fname="",
        output_fname="",
    )
    main(args)
    assert fname.read_text(encoding="utf8") == "return {\n\ta = 2,\n\tb = 1,\n}"
