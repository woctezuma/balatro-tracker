from src.constants import MANUAL_FIXES
from src.fixes import apply_lua_fixes, get_lua_fixes


def test_get_lua_fixes_covers_manual_fixes() -> None:
    fixes = get_lua_fixes()
    for key in MANUAL_FIXES:
        assert fixes[f"\t{key} = "] == f'\t["{key}"] = '


def test_apply_lua_fixes_quotes_manual_keys() -> None:
    fixed = apply_lua_fixes("\t$ = 1\n\t1 = 2\n\tFlush = 3\n")
    assert '\t["$"] = 1' in fixed
    assert '\t["1"] = 2' in fixed
    assert '\t["Flush"] = 3' in fixed


def test_apply_lua_fixes_removes_brackets_and_empty_tables() -> None:
    assert apply_lua_fixes('["a"] = {,}') == "a = {}"
