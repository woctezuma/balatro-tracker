from src.fixes import apply_lua_fixes


def test_apply_lua_fixes_unquotes_identifier_keys() -> None:
    assert apply_lua_fixes('["a"] = 1') == "a = 1"


def test_apply_lua_fixes_keeps_quotes_for_non_identifier_keys() -> None:
    for key in ["1", "Two Pair", "$", "a-b"]:
        text = f'["{key}"] = 1'
        assert apply_lua_fixes(text) == text


def test_apply_lua_fixes_keeps_quotes_for_lua_keywords() -> None:
    text = '["end"] = 1'
    assert apply_lua_fixes(text) == text


def test_apply_lua_fixes_keeps_quotes_for_manual_fixes() -> None:
    for key in ["Flush", "Pair", "Straight"]:
        text = f'["{key}"] = 1'
        assert apply_lua_fixes(text) == text


def test_apply_lua_fixes_rewrites_empty_tables() -> None:
    assert apply_lua_fixes('["a"] = {,}') == "a = {}"


def test_apply_lua_fixes_preserves_string_values() -> None:
    text = '["a"] = "x [\\"b\\"] = y"'
    assert apply_lua_fixes(text) == 'a = "x [\\"b\\"] = y"'


def test_apply_lua_fixes_preserves_empty_table_inside_strings() -> None:
    text = '["a"] = "{,}"'
    assert apply_lua_fixes(text) == 'a = "{,}"'


def test_apply_lua_fixes_preserves_multiline_string_values() -> None:
    text = '["a"] = "line1\n[\\"b\\"] = 2"'
    assert apply_lua_fixes(text) == 'a = "line1\n[\\"b\\"] = 2"'
