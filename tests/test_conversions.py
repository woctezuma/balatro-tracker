from src.constants import LUA_PREFIX
from src.conversions import to_data, to_text


def test_to_data_decodes_prefixed_lua() -> None:
    text = f'{LUA_PREFIX}{{["a"] = 1, ["b"] = {{"x", "y"}}}}'
    assert to_data(text) == {"a": 1, "b": ["x", "y"]}


def test_to_text_encodes_with_prefix() -> None:
    text = to_text({"a": 1})
    assert text.startswith(LUA_PREFIX)


def test_round_trip() -> None:
    data = {"a": [1, 2], "b": {"c": "x"}, "$": 3}
    assert to_data(to_text(data)) == data
