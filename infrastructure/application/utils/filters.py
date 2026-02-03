import shlex
import re

FILTERS = {
    "join": lambda v, sep: sep.join(v) if isinstance(v, list) else v,
    "map": lambda v, tpl: (
        [tpl.replace("{}", item) for item in v]
        if isinstance(v, list) else v
    ),
    "prefix": lambda v, p: (
        [f"{p}{item}" for item in v]
        if isinstance(v, list) else v
    ),
    "suffix": lambda v, s: (
        [f"{item}{s}" for item in v]
        if isinstance(v, list) else v
    ),
}

FILTER_RE = re.compile(r"\|\s*(\w+)\(([^)]*)\)")

TOKEN_RE = re.compile(
    r"\{\{\s*(?P<field>\w+)(?P<filters>(?:\|\s*\w+\(.*?\))*)\s*\}\}",
    re.DOTALL
)

def apply_filters(value, filters: str):
    for fname, raw_args in FILTER_RE.findall(filters):
        args = shlex.split(raw_args)
        if fname not in FILTERS:
            raise ValueError(f"Unknown filter: {fname}")
        value = FILTERS[fname](value, *args)
    return value

def render_pattern(pattern: str, data: dict) -> str:
    def replace(match):
        field = match.group("field")
        filters = match.group("filters")

        value = data.get(field, "")
        if filters:
            value = apply_filters(value, filters)
        return str(value)
    return TOKEN_RE.sub(replace, pattern)