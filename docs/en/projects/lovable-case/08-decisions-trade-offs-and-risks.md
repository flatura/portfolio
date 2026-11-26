# Decisions, Trade-offs, and Risks

The changes were made in the existing Lovable application. Decisions about the inherited architecture are not included.

## Architectural decisions

| Decision | Area |
| --- | --- |
| [ADR-001. Immutable operation history](adr/adr-001-append-only-ledgers.md) | Work records, financial facts, and corrections |
| [ADR-002. Settlement in USD](adr/adr-002-usd-settlement.md) | Partial payments and the outstanding balance |
| [ADR-003. Reference exchange rates](adr/adr-003-internal-fx-reference-rates.md) | Frankfurter, cache, and manual rate entry |
| [ADR-004. Production workflows](adr/adr-004-production-workflows.md) | Different piece lifecycles |

The context, consequences, and trade-offs of each decision are in its ADR.

## Other decisions

Additional React libraries were used for the production and commercial Kanban boards.

## General risks

- Preview and the published application use one database: migrations affect both environments.
- In the evidence from 15 November 2026, some security-linter findings were still without a separate check or a fix.
