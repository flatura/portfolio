# ADR-014: Bind each execution to an immutable procedure snapshot

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Authors may edit a procedure while a run is waiting. Parameters and environment bindings can also change. The question is which changes may affect work already in progress.

## Selection criteria

Reproducible runs; stable active waits; separation of authoring and execution; clear restart semantics.

## Decision

At Start, bind an execution to an immutable compiled procedure snapshot and freeze supplied parameters. Editing source never mutates that execution. Resolve step inputs once on activation; later environment changes affect only steps activated afterward. Keep mutable execution variables distinct from constants, parameters, and environment. Restart creates a new execution ID; cancellation cannot be resumed.

## Alternatives considered

Always execute the latest editor source; resolve every active input repeatedly; freeze all future environment values at Start. Retrospective alternatives.

## Rationale

The snapshot stabilizes procedure structure, while activation-time binding avoids retroactively changing an active step.

## Trade-offs and limitations

A corrected source requires a new run rather than silently repairing an old one. Recovery must retain the exact snapshot and resolved active inputs. This does not by itself make arbitrary future network actions replay-safe.

## Revisit conditions

Validated live-patching requirements justify a new explicit migration/patch protocol rather than implicit mutation.
