# ADR-003: Internal blended reference rates

## Status

Approved 2026-11-06 as owner decision D-01 / G-FX for Frankfurter v2 blended rates. Freshness rule amended 2026-11-07: at least one included contributor within seven days, older included contributors retained. The approval text says this is an owner risk decision for internal management use, not a legal clearance.

## Context

Receipts and obligations need a USD rate on a business date, stored with the fact that used it. The studio's currencies are USD, EUR, RUB, TRY, and GEL. Inventing a rate, or rereading a live feed when a report is opened, would change history.

## Decision

The server calls Frankfurter's blended endpoint only. Observations are immutable rows in `fx_rates`, keyed so a policy change does not reuse an older policy's row. Each receipt, cost, and obligation points at the observation or the manual reference that justified it. USD uses an identity rate of 1 and does not need the network.

Current-date lookups use a four-hour lazy TTL. Historical dates read the cache first. If the provider is unavailable, the studio stores a manual reference that is labeled manual and is a different table from provider observations. A missing rate does not block a USD payment. The UI shows the equivalent as unavailable.

Provider datasets are not redistributed. The application is the studio's own tool. The E09 record says it may be shown as a portfolio case study under that limited use.

## Consequences

### Positive

- Two sales on different days keep the rates they were computed with.
- A retry does not create a second observation for the same policy, date, and pair under the identity rules then in force. Later work added explicit versions where same-day refresh had to keep both observations.
- Manual fallback is visible in the sale payload as manual provenance, so a report can tell a looked-up rate from a typed one.

### Negative

- Blended rates are reference inputs. They are not an official fixing, and contributor dates can lag the calendar date. The live check on 2026-11-15 kept a contributor anchor of 2026-11-02 on a rate resolved that day.
- Underlying provider terms still apply. The owner accepted that residual for this internal use.
- E10-B's formal owner acceptance was open in the evidence even after the schema, including manual-reference binding, was on the live database.

## Alternatives Considered

Direct use of a national-bank feed was reviewed and not selected. The E09 note says no affirmative reuse, caching, and commercial grant was found for that feed, and that "none published" is not proof of a prohibition. It can be reconsidered if a grant appears. Calling provider endpoints other than the blended Frankfurter API was excluded by the approval.
