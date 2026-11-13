# ADR-026: Separate procedure identity, source versions, and execution snapshots

- Decision status: Accepted
- Implementation status: Not verified against code; outside Alpha by baseline

## Context and decision question

A local file can be overwritten, but a published procedure reused by others needs an identity and a reproducible version. The question is what a version means across local and hosted contexts.

## Selection criteria

Repeatable execution; stable references; honest local-file guarantees; no mutable latest dependency.

## Decision

In the Hosted target, separate Procedure identity from immutable ProcedureVersion records. A modified publication creates a new version; an execution keeps its immutable snapshot. Alpha files may have ID/version metadata but do not retain historical versions. Future external subprocedure dependencies must resolve to immutable identity/version rather than silently executing mutable latest.

## Alternatives considered

One mutable published source per ID; assume a local version number is a complete version history; copy source only without identity. Retrospective alternatives.

## Rationale

Published reuse needs reproducibility without forcing the initial portable-file workflow to implement a registry.

## Trade-offs and limitations

Immutable publication introduces storage, lifecycle, and compatibility obligations. Source version, language version, IR version, and storage schema are separate dimensions. No paid registry or subprocedure system is implied.

## Revisit conditions

Discovery for registry or subprocedures establishes actual publication/dependency requirements.
