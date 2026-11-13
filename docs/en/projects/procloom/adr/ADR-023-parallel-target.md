# ADR-023: Model independent branches without shipping parallel syntax in Alpha

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

A permanently flat state model could make later parallel procedures expensive to introduce. The question is how much extension space is justified before real demand.

## Selection criteria

Future branch semantics; small Alpha; no generic concurrency toolkit in the DSL.

## Decision

Allow an execution model with branch-specific state and pointers, while baseline Alpha creates only one root branch. For target parallel execution, choose ALL as the initial join policy. A human barrier blocks its branch; global Pause stops all branches. Do not add a CountDownLatch-like language primitive without demonstrated need.

## Alternatives considered

Assume the domain is permanently sequential; deliver full parallelism now; introduce generic locks/latches in the DSL. Retrospective alternatives.

## Rationale

A minimal branch boundary avoids a hard sequential assumption without incurring the language and runtime work of parallel delivery.

## Trade-offs and limitations

Target ALL joins can wait indefinitely for a blocked branch. Cancellation, failure propagation, shared-variable races, and signal semantics need design before implementation.

## Revisit conditions

A validated procedure requires parallel work; evaluate concrete branch coordination rather than generic primitives.
