# HIVE-001 — Investigator v0.2

## Experiment
Change instructions only; retain GPT-OSS 120B, sandbox incident, four tools and 12-call budget.

| Metric | v0.1 | v0.2 |
|---|---:|---:|
| Tool calls | 10 | 7 |
| Tool errors | 0 | 1 |
| Deterministic checks passed | 5/5 | 4/5 |
| Preliminary human reasoning score | 6/10 | 7/10 |

## Findings
The preferred remediation improved: aggregate reviews to order grain while retaining the uniqueness contract. The agent proposed AVG(review_score) grouped by order_id, conditional on business semantics.

However, the key-level reconciliation query failed with a DuckDB GROUP BY binder error and was not retried. The report overstated confidence, conflated 544 failing groups with 548 excess rows, omitted lineage and quantified additive metric impact, and still suggested unsupported upstream uniqueness constraints and weakening the fact test.

## Assessment
Pass: failed contract, intended grain, upstream investigation, diagnostic SQL, fanout mechanism, primary remediation, validation outline.
Fail: quantified additive impact, avoidance of unnecessary changes, evidence accuracy.

Scores are qualitative, not automated. One run per version cannot establish consistent improvement. No proposed patch was applied or validated. Retain the original local trace (20261213T181300548940Z.json) for reproducibility.

## Next session
1. Add read-only Git history and diff evidence, without exposing evaluation answer keys.
2. Add a bounded investigation completion gate and error recovery.
3. Add independent report QA.
4. Compare repeated runs and alternative models, then evaluate held-out incidents.
