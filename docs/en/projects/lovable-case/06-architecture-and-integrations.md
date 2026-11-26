# Architecture and Integrations

## Existing architecture

The application was built in Lovable on React, TanStack Start, and Supabase. That architecture remained the foundation of the project.

## Changes

| Area | Extension |
| --- | --- |
| Exchange rates | Frankfurter integration, a rate cache, and manual entry were added |
| Sales and payments | The existing sale scenario was extended with several payments and outstanding balances |
| Studio interface | Production and sales boards were added on additional UI libraries |

No separate service was introduced for these changes.

## Integration

```mermaid
C4Context
  title Existing architecture
  Person(p1, "Studio administrator", "User")
  Enterprise_Boundary(b0, "System") {
    System(s1, "Existing application", "Lovable application")
    SystemDb(db1, "Existing Supabase database", "Existing Supabase database")
  }
  System_Ext(se1, "Frankfurter", "Service that stores average exchange rates")
  Rel(p1, s1, "Uses")
  Rel(s1, db1, "Reads and writes data")
  Rel(s1, se1, "Requests exchange rates")
```

The application gets reference exchange rates from Frankfurter and stores the rates used in financial operations. If an automatic rate is unavailable, the operator can enter it manually.

## Partial payments

A sale may have several payments, including payments in different currencies. The application records the payments and calculates the outstanding balance against the fixed USD obligation.

The application records payments received outside the system. It does not send payments through a payment provider.
