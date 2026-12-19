from pathlib import Path

from diff_lua import diff_data
from src.conversions import to_data
from src.disk import load_text
from src.utils import flatten

ROOT = Path(__file__).resolve().parents[1]


def test_diff_data_reports_added_removed_and_changed_keys() -> None:
    old = {"a": 1, "b": 2, "c": 3}
    new = {"b": 2, "c": 4, "d": 5}
    assert diff_data(old, new) == {
        "added": ["d"],
        "removed": ["a"],
        "changed": ["c"],
    }


def test_identical_language_files_have_an_empty_diff() -> None:
    fname = ROOT / "localization" / "en-us.lua"
    data = flatten(to_data(load_text(str(fname))))
    assert diff_data(data, data) == {"added": [], "removed": [], "changed": []}
