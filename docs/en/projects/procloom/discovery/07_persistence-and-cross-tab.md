# Persistence and Cross-Tab Coordination

## 1. Local persistence

Source of truth for Alpha local state:

```text
IndexedDB
```

Do not use cookies for execution state.

Cookies are unsuitable because:

- size is small;
- they are sent with HTTP requests;
- they do not provide the desired structured transactional storage model.

## 2. Persisted objects

At minimum:

```text
LocalDraft
ExecutionSnapshot
ExecutionBranchState
EventLedger
RuntimeMetadata
```

Every stored object has `schemaVersion`.

## 3. Persistence rule

Persist after every acknowledged state transition.

A transition is not considered durable until IndexedDB commit succeeds.

Browser storage is not a backup. Clearing site data may remove:

- drafts;
- active executions;
- local metadata.

Users who need portable durability must save `.tickflow`.

## 4. Cross-tab synchronization

All TickFlow tabs in the same browser profile share local executions.

Architecture:

```text
Tab A ─┐
Tab B ─┼── IndexedDB
Tab C ─┘

Tabs exchange invalidation/activity messages through BroadcastChannel.
```

IndexedDB is authoritative. BroadcastChannel is notification/coordination only.

## 5. Side-effect leader

Only one tab should emit non-idempotent local side effects such as sound.

Leader selection policy:

> The most recently user-active, eligible, visible TickFlow tab owns a short renewable lease.

Each tab has:

```text
tabId
lastInteractionAt
visibility
heartbeatAt
```

A lease record is persisted/atomically updated.

A tab can claim leadership when:

- it receives recent user interaction;
- it becomes the active visible TickFlow tab;
- current lease expires/stales.

If a leader disappears, another eligible tab takes over.

## 6. Browser mute limitation

A browser tab muted through browser UI may not expose a reliable application-level signal.

Therefore Alpha cannot guarantee that a sound is audible if the user explicitly muted the selected tab.

Mitigations:

- prefer latest visible active tab;
- render UI notification in all synchronized tabs;
- keep missed-notification history;
- future browser notifications may provide an additional channel.

Do not introduce complex cross-tab audio duplication to solve an inherently browser-controlled mute case.

## 7. Idempotency ledger

Maintain a compact event/side-effect ledger:

```text
eventId
executionId
stepId
effectType
emittedAt
```

Purpose:

- recovery does not replay already-emitted sound incorrectly;
- multiple tabs do not emit the same effect;
- a leader takeover can determine whether an effect has already been executed.

This is not full event sourcing.

## 8. Recovery

On page load:

1. load incomplete executions;
2. validate stored schema version;
3. migrate or mark incompatible;
4. acquire/observe tab coordination;
5. calculate missed temporal transitions;
6. stop at human barrier;
7. persist recovery result;
8. show summary.

If stored execution cannot be migrated safely:

```text
This execution cannot be resumed by this version of TickFlow.
```

The application must not silently discard it.
