from data_loader import load_csv
from parser import parse_sql, SQLParseError
from engine import execute_query, QueryExecutionError

def print_result(result):
    if isinstance(result, int):
        print(result)
        return

    if not result:
        print("No rows found.")
        return

    headers = result[0].keys()
    print(" | ".join(headers))
    print("-" * 40)

    for row in result:
        print(" | ".join(str(v) for v in row.values()))

def main():
    print("Mini SQL Engine (type 'exit' to quit)")
    cache = {}

    while True:
        try:
            query = input("sql> ").strip()
            if query.lower() in ("exit", "quit"):
                break

            parsed = parse_sql(query)
            table_file = parsed["table"] + ".csv"

            if table_file not in cache:
                cache[table_file] = load_csv(table_file)

            result = execute_query(cache[table_file], parsed)
            print_result(result)

        except (SQLParseError, QueryExecutionError, FileNotFoundError) as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
