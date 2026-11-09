# ADR-003: Serverless execution model

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-004](ADR-004-aws.md), [ADR-005](ADR-005-terraform.md), [ADR-009](ADR-009-harness.md)

## Context and decision question

Document publishing runs in the browser. The server is needed for authentication, AI jobs, credits, billing, and admin. Those operations are irregular, and idle cost has to stay low.

The question: which execution model fits the server operations if an always-on backend is not justified by the current load?

## Decision drivers

- The local publishing path has no document backend.
- Idle cost should not be the price of one instance.
- A long AI job should not hold the HTTP request open until the model responds.

## Decision

Server operations run on demand: an HTTP API and a WebSocket API accept the request, Lambda processes it, and a queue takes the transformation work. Always-on virtual machines and containers are not part of the current architecture.

The cloud provider is [ADR-004](ADR-004-aws.md). How the resources are described is [ADR-005](ADR-005-terraform.md).

## Alternatives considered

The record does not contain a comparison with Cloud Run, Azure Functions, or a VPS. The project constraint excluded EC2 and always-on containers until the load justifies them. Step Functions and ECS Fargate are recorded as possible later compute, not as the current model.

## Rationale

Local rendering does not need a server process. Infrequent AI jobs and admin calls are cheaper to start per request than to keep a process running. A queue separates accepting a job from calling the model.

## Consequences

- Lambda cold start and time limits become job constraints.
- Long work is bounded by the function timeout and the queue visibility timeout.
- This decision does not create multi-stage orchestration. That remains [ADR-009](ADR-009-harness.md).

## Mitigations and implementation gaps

Implemented in the product Terraform: CloudFront and a private S3 origin for the SPA, HTTP API and WebSocket API, Lambda, DynamoDB, two SQS queues (transformation and billing) with dead-letter queues, `maxReceiveCount = 2`. The transformation worker is subscribed to its queue. The configuration has no standing EC2, ECS, or Step Functions.

Step Functions and Fargate remain unimplemented. [PDR-001](PDR-001-product-freeze.md) stops adding them without external demand.

## Revisit conditions

A sustained load or a stage appears that does not fit Lambda and queue limits, and the cost of always-on compute becomes lower than the cost of working around those limits.

## References

- [`infra/lambda.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/lambda.tf)
- [`infra/ai.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/ai.tf)
- [`infra/api.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/api.tf)
- [Constraint CON-001](../03-goals-requirements-and-constraints.md)
