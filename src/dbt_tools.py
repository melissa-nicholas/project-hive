"""Read-only investigation tools for dbt incidents."""

import json
from pathlib import Path


class DbtTools:
    def __init__(self, project_dir):
        self.project_dir = Path(project_dir).expanduser()
        self.target_dir = self.project_dir / "target"
        self.manifest = self._load("manifest.json")
        self.run_results = self._load("run_results.json")

    def _load(self, filename):
        return json.loads(
            (self.target_dir / filename).read_text()
        )

    def get_failed_tests(self):
        failures = []
        for result in self.run_results["results"]:
            if result["status"] not in ("fail", "error"):
                continue

            node = self.manifest["nodes"].get(
                result["unique_id"], {}
            )

            if node.get("resource_type") != "test":
                continue

            failures.append({
                "unique_id": result["unique_id"],
                "status": result["status"],
                "message": result.get("message"),
                "failures": result.get("failures"),
                "dependencies": node.get(
                    "depends_on", {}
                ).get("nodes", []),
                "test_metadata": node.get("test_metadata"),
            })

        return failures

    def get_model_sql(self, unique_id):
        node = self.manifest["nodes"][unique_id]
        return {
            "name": node["name"],
            "path": node["original_file_path"],
            "sql": node.get("raw_code"),
            "compiled_sql": node.get("compiled_code"),
        }

    def get_model_lineage(self, unique_id):
        return {
            "upstream": self.manifest[
                "parent_map"
            ].get(unique_id, []),
            "downstream": self.manifest[
                "child_map"
            ].get(unique_id, []),
        }

    def query_warehouse(self, sql, limit=100):
        import duckdb

        if not 1 <= limit <= 1000:
            raise ValueError("Invalid row limit")

        connection = duckdb.connect(
            str(self.project_dir / "ecommerce.duckdb"),
            read_only=True,
            config={"enable_external_access": "false"},
        )

        try:
            statements = connection.extract_statements(sql)
            if (
                len(statements) != 1
                or statements[0].type
                != duckdb.StatementType.SELECT
            ):
                raise ValueError("Only one SELECT is allowed")

            result = connection.execute(sql)
            return {
                "columns": [
                    col[0] for col in result.description
                ],
                "rows": result.fetchmany(limit),
            }
        finally:
            connection.close()
