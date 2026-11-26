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
