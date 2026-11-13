# ADR-021: Version persisted state and preserve incompatible executions

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

A new SPA bundle can encounter an old execution or IR snapshot. The question is whether the application guesses, discards it, or performs an explicit compatibility transition.

## Selection criteria

No silent data loss; recoverable upgrades; independent source and storage compatibility.

## Decision

Include schemaVersion in persisted objects. Load compatible state; migrate when a safe migration exists; otherwise preserve data and report that the execution cannot resume. Keep storage schema, internal IR, and public language compatibility distinct. Add explicit languageVersion once a real language compatibility boundary exists; reject or explicitly migrate unsupported versions rather than guessing.

## Alternatives considered

Clear storage on release; interpret all old snapshots as current; freeze all internal formats permanently. Retrospective alternatives.

## Rationale

Explicit compatibility lets internal formats evolve without pretending every old execution is valid under new semantics.

## Trade-offs and limitations

Some old runs may become non-resumable. A source re-import is not the same as restoring its progress. Concurrent old/new tabs and cached bundles complicate migration.

## Revisit conditions

A real breaking change appears or a release cannot coexist safely with old persisted state.
