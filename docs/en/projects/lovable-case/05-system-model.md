# System Model

The work extended the existing domain model and the Lovable application. The concepts touched by the changes are shown below.

## Model extensions

| Area | Changes |
| --- | --- |
| Piece classification | Piece origins, makers, and motifs were added or extended |
| Production | Workflows and stages were added for painted, simple, and ready-made pieces |
| Sales | A sale was extended with several payments and an outstanding balance, which may be zero (installment) |
| Currency | A directory of currencies and their cross rates was added, together with a module that fetches exchange rates from external sources |
| Media | An optional piece video was added |

## Conceptual relationships

```mermaid
flowchart TB
  Product["Piece<br/>(extended)"]
  Sale["Sale<br/>(extended)"]
  Workflow["Production workflow<br/>(extended)"]
  Maker["Maker<br/>(added)"]
  Motif["Motif<br/>(added)"]
  Payment["Payment<br/>(extended)"]
  Rate["Rate<br/>(added)"]

  Product --> Workflow
  Product --> Maker
  Product --> Motif
  Product --> Sale
  Sale --> Payment
  Payment --> Rate
```

The diagram is conceptual. It shows only the relationships that matter for the change.

## Key invariants

- A handmade piece follows the workflow that matches its type.
- A simple piece passes only the preparation and finishing stage.
- A ready-made piece passes only the finishing stage.
- A sale may have several payments in different currencies.
- The outstanding balance reflects the recorded obligation and the payments.
- The rate used by a financial operation stays available for historical reporting.
- Corrections keep the original financial facts.

## Technical approach

The changes extend the existing model only through direct one-way migrations. Production and financial operations use protected database functions. Public views return only the data the storefront needs.
