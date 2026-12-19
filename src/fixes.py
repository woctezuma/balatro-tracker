import re

from src.constants import MANUAL_FIXES

LUA_IDENTIFIER = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
LUA_KEYWORDS = frozenset(
    {
        "and",
        "break",
        "do",
        "else",
        "elseif",
        "end",
        "false",
        "for",
        "function",
        "if",
        "in",
        "local",
        "nil",
        "not",
        "or",
        "repeat",
        "return",
        "then",
        "true",
        "until",
        "while",
    },
)
QUOTED_KEYS = frozenset(str(key) for key in MANUAL_FIXES)
LUA_TOKEN = re.compile(r'\["((?:[^"\\]|\\.)*)"\] = |"(?:[^"\\]|\\.)*"', re.DOTALL)


def _fix_key(match: re.Match[str]) -> str:
    token = match.group()
    key = match.group(1)
    if (
        key is not None
        and LUA_IDENTIFIER.fullmatch(key)
        and key not in LUA_KEYWORDS
        and key not in QUOTED_KEYS
    ):
        return f"{key} = "
    return token


def _fix_code(code: str) -> str:
    return code.replace("{,}", "{}")


def apply_lua_fixes(text: str) -> str:
    parts = []
    end = 0
    for match in LUA_TOKEN.finditer(text):
        parts.append(_fix_code(text[end : match.start()]))
        parts.append(_fix_key(match))
        end = match.end()
    parts.append(_fix_code(text[end:]))
    return "".join(parts)
