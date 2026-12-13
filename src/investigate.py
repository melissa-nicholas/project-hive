"""Command-line interface for Hive investigation tools."""

import argparse
import json
from src.dbt_tools import DbtTools


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--project-dir",
        default="~/hive-sandbox/dbt_project"
    )

    commands = parser.add_subparsers(
        dest="command", required=True
    )

    commands.add_parser("failures")

    model = commands.add_parser("model")
    model.add_argument("unique_id")

    lineage = commands.add_parser("lineage")
    lineage.add_argument("unique_id")

    query = commands.add_parser("query")
    query.add_argument("sql")

    args = parser.parse_args()
    tools = DbtTools(args.project_dir)

    if args.command == "failures":
        result = tools.get_failed_tests()
    elif args.command == "model":
        result = tools.get_model_sql(args.unique_id)
    elif args.command == "lineage":
        result = tools.get_model_lineage(args.unique_id)
    elif args.command == "query":
        result = tools.query_warehouse(args.sql)

    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
