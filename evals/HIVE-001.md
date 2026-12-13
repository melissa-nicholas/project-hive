# HIVE-001 — Order-grain violation

## Reference incident report (ground truth)

This controlled fault uses public Olist e-commerce data in the [companion dbt project](https://github.com/melissa-nicholas/ecommerce-operations-analytics). It is an injected failure, not a production incident.

- Model: `fct_order_operations`.
- Contract: one row per order.
- Baseline: 57 successful dbt build results before fault injection.
- Fault: remove the aggregation in the reviews CTE, allowing multiple reviews per order to fan out the final join.
- Observed: uniqueness test reports 544 failing groups; 99,214 rows versus 98,666 distinct orders (548 excess rows).
- Impact: order-level counts and additive metrics can be inflated; downstream consumers require assessment.
- Recommended remediation: restore the order-level review aggregation (`avg(review_score)` grouped by `order_id`), preserving the original business semantics. Do not mask the issue with DISTINCT.
- Validation: rebuild the affected model, rerun uniqueness and other model tests, reconcile order counts and additive metrics against the baseline, and run downstream checks. Post-fix execution is not documented here.
- Prevention: enforce grain at join boundaries and retain uniqueness regression tests.
- Approval: human review before applying any patch.

## Evaluation protocol

A separate temporary chat was used for a human-mediated investigation: the model requested commands and the operator returned terminal outputs. The four read-only tools were smoke-tested locally. The full agent transcript is not reproduced here; this report is the reference answer, not a verbatim model output. No numerical agent score or autonomous execution claim is made.

For future replay, withhold this reference report from the investigator. Score contract identification, grain, upstream investigation, diagnostic SQL, root cause, quantified impact, semantic remediation, validation plan, unnecessary changes and unsupported claims. Record tool calls, elapsed time, and human interventions. Compare manual and autonomous runs on the same fault.

## Reproduction outline

Build the companion dbt project with DuckDB, preserve baseline artifacts, inject the reviews CTE fault in a separate worktree, and run `dbt build --profiles-dir . --select fct_order_operations`. Point Hive at the failing project's artifacts and database. Restore the worktree after the experiment. Keep the answer key outside the agent's tool scope.
