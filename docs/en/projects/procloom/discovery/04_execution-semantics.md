# Execution Semantics

## 1. State model

### ExecutionStatus

```text
CREATED
RUNNING
PAUSED
RECOVERY_REQUIRED
COMPLETED
CANCELLED
FAILED
```

### BranchStatus

```text
READY
RUNNING
WAITING_TIME
WAITING_USER
BLOCKED
COMPLETED
CANCELLED
FAILED
```

`WAITING_TIME` is generic. It does not mean only `wait` or only `at`.

Temporal state identifies semantics:

```text
DELAY
WALL_CLOCK
RECURRENCE
```

## 2. `notify`

Alpha semantics:

```text
notify
→ display UI message
→ play sound if permitted
→ record emitted event
→ complete immediately
→ execution continues
```

`notify` is non-blocking.

The message remains visible in current execution history/UI.

## 3. `confirm`

Alpha semantics:

```text
confirm
→ display blocking human interaction
→ branch = WAITING_USER
→ continue only after explicit confirmation
```

Alpha has only one positive action: Continue/Confirm.

Future `choice` and `input` are different primitives.

A human barrier blocks only its branch, not the entire Execution.

## 4. `wait`

`wait` represents relative active execution time.

Example:

```text
wait 5
```

Default Alpha unit: minutes.

During Pause:

```text
elapsed execution time stops
remaining delay is preserved
```

If 3 of 10 minutes elapsed before Pause, Resume continues with 7 minutes.

The runtime stores persisted temporal state; `setTimeout` is only a wake-up optimization.

## 5. Absolute time: target semantics

Target primitive:

```text
at 14:30
```

or a date-qualified equivalent.

When the branch enters the step, the runtime resolves it to a concrete instant using the Execution timezone.

Once resolved, the instant is immutable.

Pause does not move the absolute target.

If the target passes during Pause:

- the occurrence becomes due/missed;
- no side effects execute while globally paused;
- on Resume, recovery/catch-up applies.

A time-only `at 14:30` must have a deterministic resolution rule. Proposed target rule:

> Resolve to the next occurrence of 14:30 in the fixed Execution timezone at or after step activation.

A date-qualified `at` resolves exactly to the stated local date/time.

## 6. Recurrence: target semantics

`every` is a first-class scheduling primitive, not sugar over `repeat + wait`.

Examples:

```text
every 6h
every 6h from 12:00
every day at 14:30
every 8h for 7d
every 8h repeat 21
every 8h until 2026-10-20
```

Reason:

- `wait` is execution-time based and freezes during Pause;
- `every` is wall-clock schedule based and does not shift its schedule because of Pause.

Unbounded recurrence is allowed only when explicitly represented as “runs until stopped”.

## 7. Global Pause

Pause is global.

During Pause:

- no branch advances;
- no side effect is emitted;
- `wait` delay freezes;
- absolute/recurring schedule targets do not move;
- due occurrences are recorded as due/missed;
- Resume performs recovery according to missed-event policy.

## 8. Browser sleep/recovery

Browser Web Runtime can stop executing at any time.

Persisted state is authoritative.

On recovery:

```text
load snapshot
→ compare temporal targets with now
→ replay deterministic non-human transitions
→ collect missed notify events
→ stop at first human barrier
→ persist recovered state
→ render recovery summary
```

### Example

```text
wait 5
notify A
wait 5
notify B
wait 5
notify C
```

User returns after one hour:

```text
Missed:
A — 55 minutes ago
B — 50 minutes ago
C — 45 minutes ago

Execution completed
```

### Human barrier

```text
wait 5
notify A
wait 5
confirm X
wait 5
notify B
```

Recovery stops at:

```text
A missed
confirm X pending
```

The later wait never started because the confirm was never completed.

This invariant applies to future:

- `confirm`;
- `choice`;
- `input`.

## 9. Recurring missed events

Recurring schedules do not generate an unbounded queue.

Default target policy:

```text
missed recurring occurrences → coalesce
```

Example:

```text
Medication reminder missed 14 times.
Most recent occurrence: 2 hours ago.
```

If a recurring branch is waiting on human confirmation, later occurrences aggregate as overdue/missed rather than creating multiple confirmation dialogs.

## 10. Error model

Distinguish:

```text
BLOCKED
```

Execution/branch needs intervention and may continue.

```text
FAILED
```

An unrecovered runtime failure terminated normal execution.

Recovery UI for applicable errors may expose:

- Retry current step;
- Stop;
- Restart procedure.

Restart always creates a new Execution ID.

## 11. Parallel target model

Future:

```text
parallel {
    branch A { ... }
    branch B { ... }
    branch C { ... }
}
```

Initial join semantic:

```text
ALL branches must complete
```

Each branch has:

- independent instruction pointer;
- independent wait state;
- independent human barrier;
- observable state.

No generic latch/countdown primitive in the initial language.

## 12. Timezone

Execution fixes an IANA timezone at Start, e.g.:

```text
Europe/Istanbul
Europe/Berlin
America/New_York
```

Browser runtime defaults to browser timezone.

Timezone does not silently change because the user travels.

Calendar schedules are evaluated in the fixed Execution timezone.

Target DST semantics:

- nonexistent local time → next valid instant;
- ambiguous local time → first occurrence.

These rules must be tested before `at/every` reach Delivery.
