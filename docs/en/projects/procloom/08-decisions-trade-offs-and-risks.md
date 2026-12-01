# Architectural Decisions and Trade-offs { #decisions-trade-offs-and-risks }

## Browser Execution

Procedures run on the user’s device without requiring an application server. This reduces infrastructure for the first version and allows an open procedure to run without a network connection.

The trade-off is browser dependency: a closed page cannot continue execution, timely audio delivery is not guaranteed, and progress does not transfer between devices. Local persistence allows a run to be restored when the user returns.

## Text-Based Procedures and an Independent Core

A text-based DSL provides a common format for creating, storing, and sharing procedures. Before execution, the description is validated and converted into an internal representation. The execution core is separate from the interface and browser capabilities.

This separation allows a CLI, server execution, and a visual editor to be added later. The cost is maintaining the language and its compatibility; procedure authors must also learn its syntax.

## Immutable Snapshots and Progress Persistence

Each run uses its own snapshot of the procedure and input parameters. Editing the draft does not affect an existing run. Progress and wait deadlines are stored locally so that elapsed time can be accounted for after a reload.

The trade-off is that procedure changes require a new run, while clearing site data removes local progress. Recovery accounts for elapsed waits but never replaces user confirmation.

The complete set of 26 decisions, considered alternatives, and review criteria is available in the [ADR index](adr/index.md).