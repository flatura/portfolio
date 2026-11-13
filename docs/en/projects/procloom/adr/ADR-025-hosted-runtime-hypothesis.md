# ADR-025: Defer Hosted Runtime topology until dedicated discovery

- Decision status: Proposed
- Implementation status: Not verified against code; outside Alpha by baseline

## Context and decision question

Execution with the browser closed is a different service from static hosting or a publisher registry. The question is which future scheduler and persistence model can provide it.

## Selection criteria

Browser-independent continuity; persistent transitions; cost evidence; avoid importing another project's stack.

## Decision

Keep Hosted Runtime outside Alpha. Evaluate a serverless-first design through dedicated discovery, with persistent execution state, wake-ups, retries, human interaction, and observability. API Gateway/Lambda/DynamoDB and an AWS scheduling primitive are candidates, not an approved deployed topology. TypeScript is a default language hypothesis subject to evidence. Do not choose Step Functions only because it worked in DocCompile.

## Alternatives considered

Always-on worker; managed workflow engine; serverless scheduler; no hosted runtime. These remain options to evaluate, not rejected solutions.

## Rationale

The persisted state-machine and timing guarantees must determine compute, scheduling, and storage rather than product names.

## Trade-offs and limitations

No hosted uptime or delivery SLA is established. Publisher control-plane features can exist while execution remains local; a hosted registry is not proof of a Cloud Runtime.

## Revisit conditions

Validated paid demand for browser-independent execution supplies concrete guarantees and an investment case.
