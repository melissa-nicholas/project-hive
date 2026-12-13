# ADR 001: Establish a deterministic baseline before LLM integration

Status: Accepted

## Context
A successful demo does not establish diagnostic reliability. We need a reproducible comparator before introducing model variability.

## Decision
Start with a dependency-free rule-based triage implementation and labeled synthetic incidents. Compare future LLM implementations on identical cases, including unknown failures.

## Alternatives
Start directly with an LLM or adopt a multi-agent framework. Both accelerate experimentation but introduce additional variables before a baseline exists.

## Consequences
The baseline cannot investigate dependencies or verify fixes. It is inexpensive, repeatable, and useful for regression testing. Expand the corpus before making performance claims.
