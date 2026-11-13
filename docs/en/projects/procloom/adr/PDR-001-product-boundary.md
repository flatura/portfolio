# PDR-001: Procedures as Code with a bounded Web Alpha

- Decision status: Accepted
- Implementation status: Not verified against code
- Record type: Product/distribution decision with architectural consequences

## Context and decision question

An experiment can expand into a workflow platform before it reaches users. The question is which problem Alpha is meant to validate.

## Selection criteria

Small validation budget, portable artifacts, and a sustainable division between local capabilities and managed services.

## Decision

Position ProcLoom as Procedures as Code, not a cron replacement, ETL/CI engine, shell runner, or general automation suite. Validate author → run → recover → share → embed first. Defer accounts, billing, public registry, Hosted Runtime, visual authoring, AI, HTTP, branching, and parallel syntax from this baseline Alpha.

## Alternatives considered

A generic automation suite; consumer timers only; a full hosted platform first. These are retrospective alternatives, not recorded market trials.

## Rationale

A small end-to-end slice tests the publisher embed hypothesis within a solo development budget. Cooking is a showcase rather than a proven final vertical.

## Trade-offs and limitations

This is a product scope decision with architectural consequences, not proof of product-market fit. Baseline targets of 1–3 users and 5–10 runs are targets; no actual adoption or revenue is supplied.

## Revisit conditions

External evidence justifies a new scope. Record the revised boundary explicitly; do not interpret baseline exclusions as permanent prohibitions.
