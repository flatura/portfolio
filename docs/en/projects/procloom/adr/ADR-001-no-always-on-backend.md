# ADR-001: No always-on application backend for Alpha

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Alpha traffic is small and uncertain. Keeping an application process available while nobody runs procedures would spend the validation budget before demand is established. The question is which hosting/execution model avoids that standing obligation.

## Selection criteria

Low idle cost; one operator; irregular demand; no backend dependency for core execution.

## Decision

Use managed static delivery for Alpha and no always-on application VM or container. Core procedure execution requires neither Lambda nor an application database. If product telemetry is added, use an independently bounded request-driven endpoint. Serverless-first Hosted execution remains a future hypothesis, not an implemented scheduler.

## Alternatives considered

An always-on VPS/container; a static frontend with mandatory API calls for every transition; static delivery with local execution. These are retrospective comparisons, not documented trials.

## Rationale

The cheapest execution request is one the platform does not need to receive. Removing the backend requirement precedes choosing on-demand compute for genuinely server-side work.

## Trade-offs and limitations

No server-authoritative execution or background continuity while the browser is closed. Static storage, delivery, DNS, logs, and domains can still cost money. Serverless is not a guarantee of a zero bill.

## Revisit conditions

Validated hosted execution, identity, or private publication needs a backend; sustained measured load changes the economics.
