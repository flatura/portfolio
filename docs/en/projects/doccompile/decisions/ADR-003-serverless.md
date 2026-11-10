# ADR-003: Serverless as the execution model

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

Document publishing runs in the browser. The server is needed for authentication, AI jobs, credits, billing, and admin. Load on these operations is irregular, and the cost of idle time must stay low.

The question: which runtime model fits the server operations if an always-on backend is not justified by the current load?

## Selection criteria

- Idle cost must not be the price of one instance (EC2, ECS, Fargate).

## Decision

Use the serverless model. Server operations run on an event: an HTTP API and a WebSocket accept the request, and Lambda processes it. Always-on virtual machines and containers are not part of the current architecture.

## Alternatives

1. A VPS - does not fit the project constraints.

## Rationale

Local rendering does not need a server process. Infrequent AI jobs and administrative calls are better started on request than kept running.

## Trade-offs and limitations

- Lambda cold start and time limits become constraints on the job.
- Long-running work hits the Lambda integration timeout.
- This decision does not create multi-stage orchestration. That remains a separate question.

## Revisit conditions

A sustained load or a stage appears that does not fit within Lambda and queue limits, and the cost of always-on compute becomes lower than the cost of working around those limits.
