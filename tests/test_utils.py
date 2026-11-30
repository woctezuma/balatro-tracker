from src.utils import order_dict


def test_order_dict_sorts_nested_dictionaries() -> None:
    data = {"b": {"d": 1, "c": 2}, "a": 3}
    assert order_dict(data) == {"a": 3, "b": {"c": 2, "d": 1}}


def test_order_dict_keeps_non_dictionary_values() -> None:
    data = {"b": [2, 1], "a": "x"}
    assert order_dict(data) == {"a": "x", "b": [2, 1]}
