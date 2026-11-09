# PDR-001: Freeze further product investment

- Decision status: Accepted
- Implementation status: Partially implemented
- Decision date: Unknown
- Related records: [ADR-009](ADR-009-harness.md), [ADR-010](ADR-010-processing-layer.md), [Risks](risks.md)

## Context and decision question

The local publisher and the serverless contour already run. The next architecture layer — a universal Harness, contracts, evidence, Git/CLI — had been designed. A competitive check showed something else: editor and renderer features are already covered by mature free tools, and willingness to pay for a controlled AI transformation was not confirmed.

The question: should the next engineering layer continue if the product differentiation is not shown?

## Decision drivers

- A race on renderer features does not create a separate market.
- The next epic is cheap to implement and expensive as an unconfirmed bet.
- Stopping investment is a different decision from turning off a service that already runs.

## Decision

Stop further feature development. Do not build the Harness, the Evidence Model, Situations, Patch Compile, or specialized compute only because they have already been designed.

This decision does not tear down the service that is already deployed. Unfreezing is allowed only on an external signal: a repeated task that current tools do not cover, and an observable willingness to pay for a controlled transformation.

## Alternatives considered

The retrospective names two continuations that were not chosen: keep adding editor capabilities, and build the next AI/infrastructure epic without evidence of demand. No formal comparison of market metrics is recorded. The basis is the competitive check and the lack of confirmed willingness to pay.

## Rationale

The architecture of the next layer was clear. Payment for it was not. Cheap implementation does not replace evidence that a user will switch, pay, and come back.

## Consequences

- [ADR-009](ADR-009-harness.md) remains an accepted direction and unimplemented code.
- The epoch roadmap stops being a delivery commitment.
- Operating the existing contour is separate work: Terraform, CI, and the services already described remain.
- The portfolio case includes both the decision to stop and the boundary of what was not stopped.

## Mitigations and implementation gaps

- Step Functions, ECS, and a proprietary workspace are not added in the Terraform of commit `c67b4a7`. That matches the stop.
- The service itself is not switched off. The deploy workflow and Terraform are in place, and the domain is described as `doccompile.com`.
- Local `main` of the product repository at this commit is dated 2026-09-15 and includes quality telemetry and compiler health. That is feature work, not only maintenance. A later state of the remote repository was not checked here.
- The date on which feature commits stopped is Unknown. The freeze is recorded in the portfolio documents. There is no infrastructure change that turns production off.

## Revisit conditions

A specific user or organization shows a repeated problem, current tools do not cover it, and there is an observable willingness to pay for a controlled transformation rather than for another Markdown editor.

## References

- [Outcome, freeze, and demonstration](../09-roadmap-and-demonstration.md)
- [Retrospective](../10-retrospective.md)
- [ADR-009](ADR-009-harness.md)
