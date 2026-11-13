# ADR-007: IndexedDB as authoritative local execution storage

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

A page reload or closed tab must not erase acknowledged execution progress. The question is where durable local state lives and when a transition may be acknowledged.

## Selection criteria

Structured transactional persistence; restart recovery; multiple executions; no execution backend.

## Decision

Use IndexedDB for LocalDraft, ExecutionSnapshot, ExecutionBranchState, EventLedger, and RuntimeMetadata. Persist acknowledged transitions transactionally; do not call a transition durable before its commit succeeds. Give stored objects schema versions. Cookies and messages are not the authoritative execution store.

## Alternatives considered

Memory only; localStorage; cookies; server storage. These are retrospective alternatives. Cookies add request exposure and small record constraints; localStorage does not provide the intended structured transactional model.

## Rationale

A shared transactional local store supports recovery and coordination without shifting core execution to a backend.

## Trade-offs and limitations

Commit failures must remain visible. Site-data clearing, storage eviction, device loss, and origin changes can remove data. Local commit durability is conditional on browser storage survival; it is not backup or cross-device sync.

## Revisit conditions

Validated collaboration, cross-device continuity, or stronger storage guarantees require a server authority or backup service.
