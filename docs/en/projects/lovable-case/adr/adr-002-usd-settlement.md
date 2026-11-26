# ADR-002: USD settlement of actual receipts

## Status

Approved for implementation on 2026-11-08 as owner decisions D-01 through D-05 and D-07 through D-12. D-06 was declined. Independent review of the delivered E10-A slices is recorded. Owner product acceptance of the delivered epic was still open in that evidence. The live database through migration `0088` contains the settlement objects, and a signed-in collection was exercised on 2026-11-15.

## Context

E08 records one or two receipts at the moment of sale and snapshots their USD value. The studio also takes a partial payment and collects the rest later, corrects a receipt, cancels, and refunds. A difference between the agreed price and the cash received is not, by itself, a receivable. Older sales have no obligation row.

## Decision

USD is the only debt currency. At sale the studio accepts an obligation `V` computed from the agreed amount and the rate provenance of that day. Listed price and agreed price stay stored separately. The initial sale still requires at least one positive receipt, because D-06 (sold with zero cash) was declined.

Later receipts credit the remaining USD balance at the rate of the payment date. An explicit "settled in full" confirmation may credit the remaining balance and store the signed gap as an agreed settlement difference. Cancellation posts the remaining obligation down to zero and leaves real cash to be refunded. Refunds are actual original-currency amounts, linked to the original receipt. Nothing moves automatically onto a replacement sale.

Facts carry an event date, a posting date, and a recording time. A UTC month closes after a 10-day grace period. Corrected reports read facts. They do not rewrite the original snapshot. Sales from before this model stay untracked. No debt is inferred for them.

## Consequences

### Positive

- Partial payment has an outstanding balance the sales screen can collect, which the live check demonstrated with 40 USD then 60 USD against a 100 USD obligation.
- A new exchange rate does not change a balance that was already accepted.
- Closed periods stay reproducible. A late correction is visible as a posting, with its own date.

### Negative

- The model is a sale subledger with a closed set of fact types. It will not post an arbitrary adjustment.
- Operators must accept the USD obligation on a foreign-currency agreement. There is no parallel foreign-currency debt.
- Historical sales look different from E10 sales in reports. That gap is intentional and has to be explained in the UI.
- Formal owner acceptance of the delivered settlement behavior was still open when the evidence file recorded the review verdicts. The later live smoke test covers one happy path, not the correction and refund matrix.

## Alternatives Considered

| Alternative | Recorded disposition |
| --- | --- |
| Zero-paid sale with a positive obligation | Declined (D-06) |
| Customer wallet or automatic payment transfer to a replacement sale | Rejected. Refunds are explicit |
| Restating the original E08 report in place when a later receipt arrives | Rejected. Original snapshots stay. Corrected totals are a separate read |
| Treating every price-versus-cash gap as an FX gain or loss | Rejected. The signed gap is an agreed settlement difference, including same-currency concessions |
