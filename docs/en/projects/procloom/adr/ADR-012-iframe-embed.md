# ADR-012: Isolate embedded execution behind iframe and postMessage

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

The primary commercial hypothesis needs interactive procedures inside an external publisher page. The question is how to integrate without coupling the runtime to each publisher's DOM and scripts.

## Selection criteria

Independent runtime UI; reusable procedure semantics; explicit host events; narrow trust boundary.

## Decision

Use a free autonomous iframe for Alpha embedding and a structured postMessage event protocol. Validate message schema, origin, and source window for incoming messages. Use restrictive iframe capabilities compatible with execution. Configure framing intentionally rather than denying all frames. Paid entitlement and short-lived sessions remain future work.

## Alternatives considered

Inject runtime code directly into the host DOM; a web component/SDK; redirect-only integration. No comparative spike is supplied.

## Rationale

An iframe separates UI and script environments while a bounded event protocol lets a publisher observe progress.

## Trade-offs and limitations

Frame isolation is not automatic safety: message validation, sandboxing, and permissions matter. Storage partitioning and autoplay policies can differ from standalone execution. Public procedure content is inspectable.

## Revisit conditions

Publisher requirements cannot be met within iframe policies, or paid managed delivery needs a separate security contract.
