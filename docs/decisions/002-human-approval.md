# ADR 002: Separate investigation from write authority

Status: Accepted

## Context
Incorrect diagnoses and untrusted content in logs or source files can lead to unsafe changes.

## Decision
Begin with read-only investigation. Future write-capable adapters must enforce authorization outside the model, restrict scope, and require human approval before changes. Never grant automatic merge or production write access in the initial design.

## Alternatives
Fully autonomous remediation or permanently advisory-only operation.

## Consequences
Approval adds latency but reduces blast radius. Measure approval compliance and unsafe action attempts before expanding autonomy. These controls are design requirements, not yet implemented integrations.
