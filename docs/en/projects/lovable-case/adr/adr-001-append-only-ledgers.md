# ADR-001: Append-only operational ledgers

## Status

Observed. Established by E07 migrations `0015`–`0018` and carried into cost, payment, and settlement facts.

## Context

Coating steps and labor minutes are evidence of work. Editing a row in place destroys the earlier evidence and can double-count imported hours. The same pressure appears later for receipts and rates: a correction is a new claim about the past, and the old claim has to remain readable.

## Decision

`coating_layers` and `time_entries` accept inserts and a one-way void. Replacement is a void plus a new row with a new sequence, in one transaction. Each call stores its request id, canonical hash, and result. The same id and payload replay. The same id and a different payload conflict. Direct DML is revoked. `products.actual_hours` is frozen imported provenance and is excluded from recorded totals.

Sale attribution, payment components, cost snapshots, and time snapshots follow the same idea. Later settlement corrections append facts that point at the fact they replace.

## Consequences

### Positive

- Totals are derivable from non-voided rows.
- A retry after a timeout does not double-apply.
- Historical reports can show the original capture and the later correction as different facts.

### Negative

- Readers must ignore voided rows. A naive `sum(*)` is wrong.
- Storage grows with every correction. That is accepted for a single studio.
- Rollback of a deployed ledger is a forward migration. Deleting the history is outside the operating rule.

## Alternatives Considered

The plans explicitly refuse two shortcuts: advancing the production stage when the coating count reaches its target, and treating imported `actual_hours` as if they were `time_entries`. Both would collapse axes that ADR-004 keeps apart.
