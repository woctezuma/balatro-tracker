from diff_lua import diff_data, flatten
from src.conversions import to_data
from src.disk import load_text


def test_flatten_nested_dictionaries_and_lists() -> None:
    data = {"a": {"b": 1}, "c": ["x", "y"]}
    assert flatten(data) == {"a.b": 1, "c[0]": "x", "c[1]": "y"}


def test_diff_data_reports_added_removed_and_changed_keys() -> None:
    old = {"a": 1, "b": 2, "c": 3}
    new = {"b": 2, "c": 4, "d": 5}
    assert diff_data(old, new) == {
        "added": ["d"],
        "removed": ["a"],
        "changed": ["c"],
    }


def test_identical_language_files_have_an_empty_diff() -> None:
    data = flatten(to_data(load_text("localization/en-us.lua")))
    assert diff_data(data, data) == {"added": [], "removed": [], "changed": []}
