# ADR-004: AWS as the cloud provider

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-003](ADR-003-serverless.md), [ADR-005](ADR-005-terraform.md), [ADR-006](ADR-006-cognito.md)

## Context and decision question

[ADR-003](ADR-003-serverless.md) fixes the execution model. The remaining question is which cloud platform hosts the static application and the server components.

## Decision drivers

- Managed services are needed for a static SPA, an HTTP request, an event-driven function, a table, and identity.
- The amount of operational work for one operator.
- Cost at a small and irregular load.
- The number of integration boundaries.

A multi-cloud layout was not a requirement.

## Decision

Use AWS as the only cloud provider of the current contour.

The base topology is S3, CloudFront, and OAC for the SPA, and API Gateway plus Lambda for server operations. Further managed services of the same provider are added when a concrete requirement appears. How those resources are described and changed is [ADR-005](ADR-005-terraform.md), not part of the provider choice.

## Alternatives considered

- Another single cloud provider. The record treats it as acceptable. No requirement that would make a move necessary is recorded. There is no price comparison or functional test.
- Splitting components across several providers. That adds integration and operational boundaries without a confirmed need.

## Rationale

AWS covers the chosen serverless model with services in one account: one access model and fewer cross-platform integrations. The choice does not mean that AWS is cheaper or functionally stronger than the alternatives in every scenario.

## Consequences

- Integrations depend on AWS APIs, quotas, and IAM.
- A move to another cloud requires describing the infrastructure again and changing part of the integration code.
- Cost depends on configuration, operation count, storage, and data transfer.
- Available capabilities depend on the region. The default application region is `us-east-1`. The Terraform state bucket is in `eu-central-1`.

## Mitigations and implementation gaps

- Application logic is kept apart from AWS calls where that makes tests simpler. The LLM provider sits behind the server worker, the key is in Secrets Manager, and Terraform does not store the secret value.
- The region is chosen together with data requirements. A separate document of why `us-east-1` was chosen does not exist.
- A universal cross-cloud abstraction is not introduced.

The resources actually described belong to one AWS account: SPA delivery, HTTP and WebSocket APIs, Lambda, DynamoDB, Cognito, SQS, SNS, KMS, Secrets Manager, and logs. That is a consequence of the provider choice, not a separate decision per service.

## Revisit conditions

A data-residency, service-availability, or cost requirement appears that the chosen AWS account does not meet, and a move to another platform is justified once migration cost is included.

## References

- [`infra/main.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/main.tf)
- [`infra/variables.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/variables.tf)
- [`infra/versions.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/versions.tf)
