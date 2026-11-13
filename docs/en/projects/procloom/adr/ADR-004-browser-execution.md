# ADR-004: Parse and execute free procedures in the browser

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Free usage should not create a server execution charge per timer or require accounts. The question is where parsing, validation, state transitions, and waiting occur.

## Selection criteria

Low provider-side variable cost; anonymous access; offline survivability after load; quick Alpha.

## Decision

Run the DSL pipeline and Web Runtime on the client. Local execution must continue or recover without a ProcLoom backend after assets and procedure data are loaded. Defer hosted execution, accounts, registry, and billing from the baseline Alpha. Product telemetry is a separate dependency and must not gate transitions.

## Alternatives considered

Server-executed procedures; client UI with server-authoritative transitions; optional local execution with mandatory identity. No trial is documented.

## Rationale

Local execution preserves a useful free foundation while spending cloud resources only for capabilities that need them.

## Trade-offs and limitations

Work consumes user-device resources. Closing or suspending the browser stops active JavaScript; later recovery is possible, continuous execution is not promised. Browser-delivered source and IR are inspectable and cannot enforce confidentiality.

## Revisit conditions

Paid users need server-authoritative, confidential, shared, or browser-independent execution.
