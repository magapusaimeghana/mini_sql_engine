import operator
import re

OPS = {
    "=": operator.eq,
    "!=": operator.ne,
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le
}

class QueryExecutionError(Exception):
    pass

def apply_where(rows, where):
    if not where:
        return rows

    col, op, val = where["col"], where["op"], where["val"]

    if col not in rows[0]:
        raise QueryExecutionError(f"Column '{col}' does not exist.")

    filtered = []
    for row in rows:
        try:
            cell = row[col]
            cell = float(cell) if isinstance(val, (int, float)) else cell
            if OPS[op](cell, val):
                filtered.append(row)
        except:
            continue

    return filtered

def execute_query(rows, parsed):
    rows = apply_where(rows, parsed["where"])
    select = parsed["select"]

    # COUNT
    if isinstance(select, str) and select.lower().startswith("count"):
        match = re.match(r"count\s*\(\s*(\*|\w+)\s*\)", select, re.IGNORECASE)
        if not match:
            raise QueryExecutionError("Invalid COUNT syntax.")

        col = match.group(1)

        if col == "*":
            return len(rows)

        if col not in rows[0]:
            raise QueryExecutionError(f"Column '{col}' does not exist.")

        return sum(1 for r in rows if r[col])

    # SELECT *
    if select == "*":
        return rows

    # SELECT columns
    for col in select:
        if col not in rows[0]:
            raise QueryExecutionError(f"Column '{col}' does not exist.")

    return [{c: row[c] for c in select} for row in rows]
