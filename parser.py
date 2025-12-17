import re

class SQLParseError(Exception):
    pass

def parse_sql(query):
    query = query.strip().rstrip(";")

    pattern = re.compile(
        r"SELECT\s+(?P<select>.+?)\s+FROM\s+(?P<table>\w+)"
        r"(?:\s+WHERE\s+(?P<where>.+))?",
        re.IGNORECASE
    )

    match = pattern.match(query)
    if not match:
        raise SQLParseError("Invalid SQL syntax.")

    select_part = match.group("select").strip()
    table = match.group("table").strip()
    where_part = match.group("where")

    # SELECT
    if select_part.lower().startswith("count"):
        select = select_part  # KEEP original case
    elif select_part == "*":
        select = "*"
    else:
        select = [c.strip() for c in select_part.split(",")]

    # WHERE
    where = None
    if where_part:
        where_pattern = re.compile(r"(\w+)\s*(=|!=|>=|<=|>|<)\s*(.+)")
        where_match = where_pattern.match(where_part.strip())
        if not where_match:
            raise SQLParseError("Invalid WHERE clause.")

        col, op, val = where_match.groups()
        val = val.strip().strip("'\"")

        if val.replace(".", "", 1).isdigit():
            val = float(val) if "." in val else int(val)

        where = {
            "col": col,   # KEEP case
            "op": op,
            "val": val
        }

    return {
        "select": select,
        "table": table,
        "where": where
    }
