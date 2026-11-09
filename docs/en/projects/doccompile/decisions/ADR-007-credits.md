# ADR-007: Credits as compute metering

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-002](ADR-002-client-side-rendering.md), [ADR-008](ADR-008-runtime-prompts.md), [PDR-001](PDR-001-product-freeze.md)

## Context and decision question

An LLM call has a variable cost. Charging for PDF export would stop local publishing from being fully usable without payment. Leaving model calls unlimited would leave the provider bill unbounded by a user action.

The question: which unit bounds and sells server-side AI work without degrading local rendering?

## Decision drivers

- Cost is attached to the model call, not to PDF quality.
- Local creation and publishing stay usable without credits.
- A charge has to be attributable to a user and a job.
- Repeating the same request must not charge a second credit.

## Decision

Credits meter AI and other compute-heavy operations. Local rendering and PDF do not require credits and are not degraded to push payment.

## Alternatives considered

The record names three options that were not chosen: subscription-only access with unlimited AI, a price per PDF, and hiding rendering quality behind a paywall. No price trial is recorded.

## Rationale

The unit matches what creates the variable provider bill. The local publishing last mile stays available without that bill.

## Consequences

- The user has to understand balance, reservation, and release, not a single subscription price.
- An unclear pack reduces AI use even while rendering stays free.
- Credits do not improve the text. They bound the cost.

## Mitigations and implementation gaps

- Job-level accounting is implemented. The balance is stored apart from the profile. The path is reserve on admission, consume on success, and release on failure, cancellation, and a stale reservation. Replaying the same `Idempotency-Key` with the same fingerprint does not create a second reservation. See `backend/src/domain/creditAccount.ts` and `backend/src/services/transformationAdmission.ts`.
- Duplicate SQS delivery does not call the provider twice: the `QUEUED → RUNNING` transition is conditional. Implemented.
- HTTP throttling, the worker timeout, and the reservation lease are implemented. See `docs/deployment.md` in the product repository.
- A residual gap is recorded in that same document: if the provider has already responded and the worker dies before writing `COMPLETED`, redelivery fails the job, returns the credit, and does not record the call that was already spent. Exactly one provider call is not guaranteed.
- The monthly ceiling can be exceeded by the amount of daily reservations still in flight. That is a documented bound, not a separate decision.
- Paddle is wired as merchant of record: browser checkout, a signature-checked webhook, and billing queues. The exhausted-credit UI separately says "Paid plans coming soon". A live production charge was not confirmed by this review: the code path exists, and a completed sale is unverified.

## Revisit conditions

A segment appears that wants one subscription price and no credit balance, or provider pricing appears that makes a credit pack impossible to explain.

## References

- [`backend/src/domain/creditAccount.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/creditAccount.ts)
- [`backend/src/services/transformationAdmission.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/services/transformationAdmission.ts)
- [`docs/deployment.md`](https://github.com/flatura/doc_forge/blob/c67b4a7/docs/deployment.md) — limits and the residual gap.
- [`infra/billing.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/billing.tf)
