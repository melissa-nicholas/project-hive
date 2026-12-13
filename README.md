# 🐝 Project Hive

[![CI](https://github.com/melissa-nicholas/project-hive/actions/workflows/ci.yml/badge.svg)](https://github.com/melissa-nicholas/project-hive/actions/workflows/ci.yml)

Purpose-built AI agents for analytics engineering.

Project Hive explores how agentic workflows can reduce operational toil in data teams, freeing engineers to focus on strategic analysis, reliable data architecture, and business problems.

## First use case: dbt failure investigation

The initial scaffold includes a version-controlled agent specification, a synthetic incident, and a runnable deterministic triage baseline. The baseline is not an LLM agent: it provides a starting point for comparing future agent behavior against known cases.

```mermaid
flowchart LR
 A[dbt failure] --> B[Gather evidence]
 B --> C[Investigate root cause]
 C --> D[Propose remediation]
 D --> E[Human review]
 E --> F[Approved change]
```

The diagram describes the target workflow, not deployed functionality.

## Quick start

Requires Python 3.10+; no external dependencies or credentials.

```bash
python -m src.triage examples/missing_column.json
python -m unittest discover -s tests -v
```

## Example triage result

For a synthetic dbt failure reporting `Unrecognized name: order_total`, the baseline returns:

```json
{
  "model": "stg_orders",
  "evidence": ["Unrecognized name: order_total"],
  "hypothesis": "Possible column reference or schema mismatch",
  "confidence": "unverified",
  "next_steps": [
    "Inspect model SQL and upstream schema",
    "Validate proposed change in development"
  ],
  "requires_human_approval": true
}
```

The baseline proposes an investigation path rather than claiming a verified root cause. See the [expected output](examples/missing_column.expected.json).

## First investigation experiment

[HIVE-001: Order-grain violation](evals/HIVE-001.md) uses a controlled fault on public Olist data in a real dbt/DuckDB project. The failed uniqueness test identified 544 duplicate order groups. Hive now exposes read-only failure discovery, model SQL, lineage and diagnostic SQL through a CLI. A human-mediated LLM investigation has been exercised; autonomous tool execution and formal scoring are next.

With the companion dbt project built and DuckDB installed, inspect its failing artifacts:

```bash
python -m src.investigate --project-dir ~/hive-sandbox/dbt_project failures
```

The deterministic quick start above remains dependency-free. The investigation toolkit requires a built dbt project and DuckDB for warehouse queries.

## Architecture decisions

- [ADR 001: Deterministic baseline before LLM integration](docs/decisions/001-deterministic-baseline.md)
- [ADR 002: Separate investigation from write authority](docs/decisions/002-human-approval.md)

## Roadmap

| Workflow | Status |
|---|---|
| dbt failure triage baseline | Initial prototype |
| LLM investigation with read-only tools | Human-mediated prototype |
| Autonomous model-agnostic tool execution | Next |
| Historical incident replay and evaluation | First controlled case documented |
| Remediation pull requests | Planned |
| PR review and data QA | Planned |
| Email, Slack and ticket triage | Planned |
| Governed dashboard development | Planned |

## Engineering principles

- Version agent instructions alongside code.
- Separate evidence, hypotheses and verified findings.
- Use least-privilege tools and require approval for writes.
- Evaluate against reproducible incidents before expanding autonomy.
- Measure diagnostic accuracy, unsupported claims, unsafe actions and time to resolution.

This is an independent personal project using synthetic examples and public datasets. No employer systems or proprietary materials are included.
