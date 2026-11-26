# Security, Quality, and Operations

## Security

The extensions use the existing Supabase authentication and access control. Sales, payment, and rate data stay available to authorized studio users.

## Verification

The changes were checked in these ways:

- Offline tests of modules and the interface.
- Selected database tests on a disposable environment.
- Browser tests, including scenarios for the mobile layout.
- A live check of a partial payment and a later payment.

## Operational considerations

- If automatic retrieval of an exchange rate fails, the operator can enter the rate manually.
- Rates used in financial operations are kept for historical reporting.
- Preview and the published application use one database.
- Database migrations and frontend publication are separate operations.

## Calculation of partial payments

- When selling a piece, the master must specify to whom the piece was sold. The system transfers the piece to the "Sold" status and sets a debt to the buyer for the agreed price of the piece.
- The master can enter any number of partial payments from the buyer.
- Partial payments can be in different currencies.
- The system automatically requests exchange rates and calculates the remaining debt in the main currency.
- The exchange rate cache is stored in the database and used to calculate subsequent payments.
- The master can fully close the debt at any time, regardless of whether the debt was fully paid, partially paid, or paid with a surplus.

More details in [ADR-002: Calculation of actual receipts in USD](adr/adr-002-usd-settlement.md).