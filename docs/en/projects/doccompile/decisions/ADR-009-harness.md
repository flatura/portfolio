# ADR-009: Universal transformation Harness

- Decision status: Accepted
- Implementation status: Not implemented

## Context and decision question

Working transformations already exist, and each carries its own prompt and template. The next question is how to add an artifact class without writing a separate orchestration for that class.

## Selection criteria

- A new artifact class must not require a new orchestration branch.
- Multi-stage checking must be bounded: an explicit success, warning, or error.
- Routing must not become a free agent loop by default.

## Decision

The target orchestration is a shared Harness that executes a contract supplied by a Compiler. For a bounded multi-stage graph, Step Functions are preferred to an autonomous agent graph.

This decision does not replace the current implementation after the fact. Until the Harness is built, a single worker executes jobs by template type.

## Alternatives

1. Leaving a separate orchestration for each Compiler indefinitely - does not fit the team's constraints.
2. Taking LangGraph-style routing as the default - does not fit the team's constraints.

## Rationale

The planned harness bounds the stages and places a deterministic check before a probabilistic one. An agent framework would make sense only if routing itself came to depend on the model. Until then it adds a contour the job does not have. Step Functions and LangGraph have also not been tried on this product.

## Trade-offs and limitations

- Moving existing jobs onto a shared graph is a separate cost.
- Step Functions would add their own operational contour.
- A shared frame built before two or three stable transformations encodes stages that do not exist.

## Revisit conditions

[PDR-001](PDR-001-product-freeze.md) does not allow this layer to be built without external demand. If demand appears, the record is revisited when routing becomes dependent on the model, or when Step Functions express the stage graph poorly.
