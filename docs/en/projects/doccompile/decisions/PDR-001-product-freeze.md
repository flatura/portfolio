# PDR-001: Freeze further product investment

- Decision status: Accepted
- Implementation status: Partially implemented

## Context and decision question

The local publisher and the serverless contour already work. The next architecture layer - a universal Harness, contracts, evidence, Git/CLI - had been designed. A competitive check showed something else: editor and renderer features are already covered by mature free tools, and willingness to pay for a controlled AI transformation has not been confirmed.

The question: should the next engineering layer continue if product differentiation is not proven?

## Decision drivers

- A race on renderer features does not create a separate market.
- The next epic is cheap to build and expensive as an unconfirmed bet.
- Stopping investment is a separate decision from shutting down a service that already works.

## Decision

Stop further feature development. Do not build the Harness, Evidence Model, Situations, Patch Compile, or specialized compute only because they have already been designed.

A service that is already deployed is not removed by this decision. Unfreezing is allowed only on an external signal: a repeatable task that current tools do not cover, and an observed willingness to pay for a controlled transformation.

## Alternatives considered

The retrospective names two continuations that were not chosen: keep growing the editor's capabilities, and build the next AI and infrastructure epic without confirmed demand. The record contains no formal comparison of market metrics. The basis is the competitive check and the lack of a confirmed willingness to pay.

## Rationale

The architecture of the next layer was clear. What stayed unclear was payment for it. A cheap implementation does not replace proof that a user will switch, pay, and come back.

## Consequences

- [ADR-009](ADR-009-harness.md) remains an accepted direction and unimplemented code.
- The epoch roadmap ceases to be a delivery commitment.
- Operating the existing contour is separate work: Terraform, CI, and the services already described stay in place.
- The portfolio case includes both the decision to stop and the boundary of what was not stopped.

## Mitigations and implementation gaps

- New Step Functions services, ECS, and a proprietary workspace are not added in the Terraform of commit `c67b4a7`. That matches the stop.
- The service itself is not switched off. The deploy workflow and Terraform are in place, and the domain is described as `doccompile.com`.
- Local `main` of the product repository at this commit is dated 2026-09-15 and includes quality telemetry and compiler health. That is feature work, not maintenance alone. A later state of the remote repository was not checked here.
- The date from which feature commits stopped is Unknown. The freeze is recorded in the portfolio documents. There is no separate infrastructure change that shuts production down.

## Revisit conditions

A specific user or organization shows a repeatable problem, current tools do not cover it, and there is an observed willingness to pay for a controlled transformation rather than for another Markdown editor.

## Sources

- [Outcome, freeze, and demonstration](../09-roadmap-and-demonstration.md)
- [Retrospective](../10-retrospective.md)
- [ADR-009](ADR-009-harness.md)
