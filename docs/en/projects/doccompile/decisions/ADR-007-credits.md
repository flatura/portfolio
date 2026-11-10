# ADR-007: Credits as compute metering

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

An LLM call has a variable cost. Charging for PDF export would mean local publishing is no longer complete without payment. Giving away unlimited model calls would leave the provider bill unbounded by any user action.

The question: which unit limits and sells server-side AI work without degrading local rendering?

## Decision drivers

- Cost is tied to the model call, not to PDF quality.
- Local creation and publishing stay usable without credits.
- A charge must be attributable to a user and a job.
- Repeating the same request must not charge a credit a second time.

## Decision

Credits meter AI operations and other compute-heavy operations. Local rendering and PDF do not require a credit, and they are not degraded in order to push the user toward payment.

## Alternatives

1. Subscription only, with unlimited AI - there are not sufficient grounds to claim demand for such a subscription.
2. A price for every PDF - does not fit the product constraints.
3. Lower rendering quality behind a paywall - does not fit the product constraints.

## Rationale

The unit matches what creates the variable provider bill. The local last mile of publishing stays available without that bill. Metering per model call also lets the user control their own spend and avoid paying for calls they do not need.

## Trade-offs and limitations

- The user needs to understand balance, reservation, and refund, rather than a single subscription price.
- An unclear package reduces use of AI, even if rendering stays free.
- Credits do not raise the quality of the text. They limit cost.

## Revisit conditions

A segment appears that needs one subscription price and no credit balance, or a provider price appears at which a credit package cannot be explained to the user.
