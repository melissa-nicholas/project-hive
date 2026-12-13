# HIVE-001 — Autonomous baseline v0.1

Model: `openai/gpt-oss-120b` via Groq. Controlled public-data incident; no production access.

## Observed execution

- Status: report_generated
- Tool calls: 10 of 12 allowed
- Tool errors: 0 observed
- Human interventions during execution: 0
- Elapsed time and API usage/cost: not instrumented

## Preliminary human assessment

6/10 on the original qualitative rubric; not an automated score. Correctly identified the failing uniqueness test, intended order grain, upstream multiplicity, diagnostic SQL, join fanout and a validation outline. Failed to quantify additive metric impact, prioritized unsupported upstream deduplication, suggested weakening the valid uniqueness contract, and misrepresented evidence.

The trace returned 547 upstream order groups with multiple reviews, 544 failing downstream groups, and 548 excess downstream rows (99,214 rows minus 98,666 distinct orders). These quantities are not interchangeable. The final sample query returned five distinct order IDs, contrary to the report's claim that the sample showed repeated IDs. Earlier queries did establish upstream multiplicity. The failing model's downstream lineage was not requested.

## Next experiments

Freeze this baseline. Build a deterministic trace evaluator and explicit human reasoning rubric before changing instructions. Compare instruction-only changes, then Git evidence tools, then alternative models. Add held-out incidents to reduce overfitting. Keep reference answers outside investigator tool scope. No remediation was applied or validated.
