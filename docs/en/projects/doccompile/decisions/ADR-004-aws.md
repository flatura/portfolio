# ADR-004: AWS as the cloud provider

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

[ADR-003](ADR-003-serverless.md) fixes the execution model. The remaining question is which cloud platform hosts the static application and the server components.

## Decision drivers

- Managed services are needed for a static SPA, an HTTP request, an event-driven function, a table, and identity.
- The amount of operational work for one operator.
- Cost at a small and irregular load.
- The number of integration boundaries between services.

## Decision

Use AWS as the only cloud provider of the current contour.

## Alternatives

- Another single cloud provider. The record treats it as acceptable. No requirement that would make a move necessary is recorded. There is no price comparison or functional test.
- Splitting components across several providers. That adds integration and operational boundaries without a confirmed need.

## Rationale

AWS covers the chosen serverless model with services in one account: a shared access model and fewer cross-platform integrations. The choice does not mean that AWS is cheaper or functionally stronger than the alternatives in every scenario. The project can also be started within the Free Tier.

## Trade-offs and limitations

- Integrations depend on AWS APIs, quotas, and IAM.
- A move to another cloud requires describing the infrastructure again and changing part of the integration code.
- Cost depends on configuration, the number of operations, storage, and data transfer.
- Available capabilities depend on the region. The default application region is `us-east-1`.

## Revisit conditions

Data-residency, service-availability, or cost requirements appear that the chosen AWS account does not meet, and a move to another platform is justified once migration cost is included.
