from src.utils import flatten, order_dict


def test_order_dict_sorts_nested_dictionaries() -> None:
    data = {"b": {"d": 1, "c": 2}, "a": 3}
    assert order_dict(data) == {"a": 3, "b": {"c": 2, "d": 1}}


def test_order_dict_keeps_non_dictionary_values() -> None:
    data = {"b": [2, 1], "a": "x"}
    assert order_dict(data) == {"a": "x", "b": [2, 1]}


def test_flatten_nested_dictionaries_and_lists() -> None:
    data = {"a": {"b": 1}, "c": ["x", "y"]}
    assert flatten(data) == {"a.b": 1, "c[0]": "x", "c[1]": "y"}


def test_flatten_deeply_nested_mixed_structures() -> None:
    data = {"a": [{"b": 1}, 2]}
    assert flatten(data) == {"a[0].b": 1, "a[1]": 2}
