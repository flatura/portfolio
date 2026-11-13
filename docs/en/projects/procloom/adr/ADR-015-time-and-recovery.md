# ADR-015: Persist temporal semantics and stop recovery at human barriers

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Browser callbacks can be delayed or absent during sleep and closure. Counting callback ticks would distort waits and replaying all steps could falsely acknowledge a human action. The question is how to reconstruct valid progress.

## Selection criteria

Predictable active time; pause semantics; correct catch-up; no invented human confirmation.

## Decision

Treat persisted temporal state and timestamps as authority; timer callbacks only wake evaluation. wait measures relative active execution time and freezes during global Pause. No transition or side effect advances while paused. On recovery, validate storage, evaluate elapsed time, replay deterministic non-human transitions, collect missed notifications, and stop at the first unresolved human barrier. Persist the result before presenting it as durable.

## Alternatives considered

Tick counters as authority; restart waits on reopening; blindly replay all steps; ask users to reconstruct every transition. Retrospective alternatives.

## Rationale

Temporal reconstruction can restore valid progress without pretending the browser executed continuously or the user confirmed a step while absent.

## Trade-offs and limitations

Late notification is different from on-time notification. A subsequent wait after an unresolved confirm has not started. Paused duration must not count as active wait time. Device clock changes can affect wall-time recovery; the baseline does not resolve every clock-skew case.

## Revisit conditions

Validated procedures require browser-independent punctual delivery or recovery semantics that the local model cannot provide.
