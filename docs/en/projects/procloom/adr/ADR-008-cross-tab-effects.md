# ADR-008: Coordinate tabs through persisted leases and an effect ledger

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Two tabs can display the same execution and both attempt to advance it or play the same sound. The question is how state synchronization and ownership of external effects are separated.

## Selection criteria

Consistent views; takeover after a tab disappears; suppress duplicate sounds; recoverable authority.

## Decision

Keep IndexedDB authoritative. Use BroadcastChannel for invalidation/activity messages, not as a reliable journal. Let the most recently user-active eligible visible tab hold a short renewable persisted side-effect lease. Atomically claim/update ownership. Use deterministic effect identities and a compact ledger to recognize previously handled effects. This is not full event sourcing.

## Alternatives considered

Every tab executes independently; prohibit multiple tabs; rely on BroadcastChannel messages as state; move all coordination to a server. Retrospective comparison only.

## Rationale

The design gives effects an owner while allowing other tabs to remain synchronized observers and eligible replacements.

## Trade-offs and limitations

Browser-profile/origin/storage-partition boundaries limit sharing. Lease expiry, suspended tabs, and concurrent writers create races. A ledger and sound output cannot be committed atomically: mark-before-play may lose sound; play-before-mark may duplicate it. Exactly-once audible delivery is not claimed.

## Revisit conditions

Observed races or throttling defeat the protocol; shared-device or cross-device execution requires another authority.
