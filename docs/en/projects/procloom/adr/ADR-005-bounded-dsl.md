# ADR-005: A bounded declarative Alpha command set

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

A public procedure language needs predictable semantics without becoming arbitrary automation. The decision is which executable primitives define Alpha, not the spelling of every token.

## Selection criteria

Deterministic behavior; small validation surface; human participation; bounded delivery scope.

## Decision

Limit Alpha execution primitives to non-blocking notify, relative wait, and blocking confirm. Support the deliberately small parameter/variable model. A confirm advances only on explicit positive action. Defer choice/input, branching, parallel syntax, at/every, subprocedures, HTTP, shell, and arbitrary scripts. Specify semantics separately from exact grammar.

## Alternatives considered

A general-purpose script language; a full workflow language initially; only a visual builder; this small declarative subset. Alternatives are retrospective.

## Rationale

These three behaviors establish an end-to-end procedure experience with time and a human barrier while keeping the runtime tractable.

## Trade-offs and limitations

Useful procedures outside this subset cannot yet run. A command reference is still required and must not silently introduce semantics absent from the runtime. A new primitive may require a capability, state, recovery, and security change.

## Revisit conditions

A concrete validated procedure cannot be expressed, and the new primitive has defined normal/error/recovery semantics.
