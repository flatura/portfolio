# DocCompile retrospective

## Starting hypothesis

DocCompile started as a way to remove the last manual mile:

```text
Markdown / LLM output
→ Mermaid / architecture assets
→ professional layout
→ PDF
```

The problem existed and was clear to the author. That made dogfooding easy, and it also created the risk of confusing a personal need with a large enough external market.

## What worked

The project stopped being a demo and reached a full SaaS contour:

- local-first publishing;
- AWS serverless infrastructure;
- authentication and RBAC;
- an admin control plane;
- versioned runtime prompts;
- asynchronous AI transformations;
- credits and cost limits;
- a Paddle billing contour;
- Terraform and CI/CD.

From an engineering point of view, the hypothesis was taken much further than a usual pet project.

## What changed the assessment

A late competitive check showed mature free tools covering most of the renderer and editor problem space. Adding one more editor capability stopped being evidence of value.

The next hypothesis, a controlled AI document transformation, was architecturally stronger and still commercially unchecked.

A gap appeared:

```text
technical confidence       high
architecture depth         high
implementation speed       high

validated differentiation  low
switching evidence         low
willingness to pay         unproven
distribution               unproven
```

That was the basis for stopping further development. The record is [PDR-001](decisions/PDR-001-product-freeze.md).

## Process error

The main error was not the choice of Markdown or AWS, and not a particular architectural decision.

The error was lowering technical uncertainty too early and market uncertainty too late.

AI-assisted coding made the next epic cheap, psychologically and technically. Each next step therefore looked rational:

```text
renderer works
→ add Mermaid
→ add assets
→ add PDF
→ add auth
→ add AI
→ add credits
→ add billing
→ design the Harness
```

Accumulated capability does not replace evidence of demand.

## Main entrepreneurial conclusion

For the next solo product the order has to be different:

```text
problem
→ alternatives
→ target users
→ switching evidence
→ a manual or ugly solution
→ repeated use
→ willingness to pay
→ the smallest product
→ architecture proportional to proved demand
```

Not the reverse.

## Main architectural conclusion

An architect is responsible for more than the possibility of evolving the system.

The architect also has to see the moment when evolving the system is no longer the right investment.

In DocCompile the next architecture was clear: Artifact Contracts, an evidence model, deterministic validation, semantic verification, bounded repair, and Step Functions orchestration.

The decision not to build it is the same kind of architectural choice as using Cognito instead of custom authentication, or SQS instead of a synchronous long-running request. [ADR-009](decisions/ADR-009-harness.md) keeps the direction. It does not claim the layer was built.

## What remains valuable

The project remains a strong portfolio case because it shows:

- requirements, then architecture, then implementation, then a deployed contour;
- the client-side and server-side boundary;
- identity, authorization, and billing as separate concerns;
- the async job lifecycle;
- runtime configuration and rollback;
- the economics of variable-cost AI;
- privacy and security trade-offs;
- reproducible infrastructure;
- a product turn;
- a stop decision.

The final lesson:

> Cheap code makes product judgment more important, not less.
