# Architecture

Keep agent instructions, execution logic, tool adapters and evaluation cases separate. The first implementation is a local deterministic baseline. Future adapters may expose read-only dbt artifacts and GitHub context through MCP or APIs. Write-capable tools should be separately permissioned and gated by explicit approval. Record tool calls and evaluation outcomes without storing credentials or sensitive data.
