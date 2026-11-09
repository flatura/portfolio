# ADR-009: Universal transformation harness

- Decision status: Accepted
- Implementation status: Not implemented
- Decision date: Unknown
- Related records: [ADR-003](ADR-003-serverless.md), [ADR-008](ADR-008-runtime-prompts.md), [ADR-010](ADR-010-processing-layer.md), [PDR-001](PDR-001-product-freeze.md)

## Context and decision question

Working transformations already exist, and each carries its own prompt and template. The next question is how to add an artifact class without writing a separate orchestration for that class.

This record fixes a direction. It does not mean that a universal Harness was built.

## Decision drivers

- A new artifact class should not require a new orchestration branch.
- Multi-stage checking should be bounded: an explicit success, warning, or failure.
- Routing should not become an open agent loop by default.

## Decision

The target orchestration is a shared Harness that executes a contract supplied by a Compiler. For a bounded multi-stage graph, Step Functions were preferred to an autonomous agent graph.

This decision does not retroactively replace the current implementation. Until a Harness exists, one worker executes jobs by template type.

## Alternatives considered

The record names two options rejected for the target, not for the code that already runs:

- Leave a separate orchestration per Compiler indefinitely.
- Take LangGraph-style routing as the default.

No trial of Step Functions or LangGraph on this product is recorded. The current code is still closer to the first option: separate prompts and one worker. [PDR-001](PDR-001-product-freeze.md) stops the move to the target. It does not choose LangGraph.

## Rationale

The planned Harness bounds the stages and puts a deterministic check ahead of a probabilistic one. An agent framework would matter only if routing itself became model-driven. Before that, it adds a loop the job does not have.

## Consequences

- Moving the existing jobs onto a shared graph is a separate cost, and it has not been spent.
- Step Functions would have added their own operational contour.
- A shared framework built before two or three stable transformations encodes stages that do not exist yet.

## Mitigations and implementation gaps

Not implemented, and absent from Terraform:

- a universal Harness with no branch per artifact type;
- Step Functions;
- an evidence model, canonical facts, Situations, and Patch Compile;
- deterministic contract validators as the definition of success.

Something else is implemented, and it should not be read as this Harness:

- four types with their own prompts: ADR, requirements, system design, and CV;
- `compilerId` is still equal to `templateId`. The comment in `backend/src/domain/compiler.ts` defers a Compiler registry to the Harness epic;
- `backend/src/services/completionHarness.ts` is a deterministic choice for one turn: accept the Markdown, request a compact re-emit, or fail. It does not execute a Compiler contract and it does not call Step Functions.

## Revisit conditions

[PDR-001](PDR-001-product-freeze.md) does not allow this layer to be built without external demand. If that demand appears, this record is revisited when routing becomes model-driven, or when Step Functions are a poor expression of the stage graph.

## References

- [`backend/src/domain/compiler.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/compiler.ts)
- [`backend/src/services/completionHarness.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/services/completionHarness.ts)
- [`backend/src/domain/promptSeeds/index.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/promptSeeds/index.ts)
- [Architecture and integrations](../06-architecture-and-integrations.md) — the target graph, not the current contour.
