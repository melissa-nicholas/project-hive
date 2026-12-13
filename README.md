# 🐝 Project Hive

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

## Roadmap

| Workflow | Status |
|---|---|
| dbt failure triage baseline | Initial prototype |
| LLM investigation with read-only tools | Planned |
| Historical incident replay and evaluation | Planned |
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

This is an independent personal project using synthetic data and examples. No employer systems or proprietary materials are included.
