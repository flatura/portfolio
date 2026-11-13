# ADR-019: Bounded product telemetry through a separate ingestion endpoint

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Local execution avoids an application backend but also hides usage from the author. Market validation still needs evidence. The question is how to collect useful signals without collecting procedure content or making runs depend on analytics.

## Selection criteria

Market-validation priority; narrow payloads; no browser AWS credentials; low early analysis cost.

## Decision

Add P1 telemetry after core Alpha as an optional-to-execution server path: browser HTTPS JSON → API Gateway HTTP API or Lambda Function URL → Lambda → structured CloudWatch Logs. The exact endpoint choice remains open. Validate schema and payload size; exclude source, secrets, user-authored payloads by default, and persistent fingerprinting without a separate privacy decision. Do not send browsers directly to authenticated CloudWatch APIs.

## Alternatives considered

No usage signals; direct browser CloudWatch access; full external analytics suite; a dedicated database from day one. Retrospective alternatives.

## Rationale

A small controlled ingress can provide early signals without expanding execution scope or distributing AWS credentials.

## Trade-offs and limitations

Telemetry adds cloud traffic, logging cost, and an abuse surface. Browser blocking, retries, offline usage, and anonymous clients make counts incomplete and potentially duplicated. These are not billing-grade metrics.

## Revisit conditions

Stable dashboards, cohorts, long retention, publisher metering, or billing reconciliation require a dedicated data model.
