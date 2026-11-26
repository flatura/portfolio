# Overview

Watercolor on Pearl is a web application for a jewelry studio: a public portfolio storefront and a private workshop admin. This case describes the **extension of an existing Lovable project**. I gathered and formalized the requirements for the changes. Implementation was done with AI agents in a local OpenCode SDLC.

## Before and after

| Area | Original Lovable version | Extension scope |
| --- | --- | --- |
| Global | Supabase Auth, admin, piece photos, basic lifecycle | Piece filters, configurable studio name, localization, mobile boards |
| Storefront | Landing, collection, featured pieces, publication, reservation requests | Piece video and expanded card content |
| Workshop | Basic production status | Motifs, other makers, simple and ready-made pieces, selectable workflows |
| Finance | Commercial capabilities already in place | Currency directory, split and multi-currency payments, outstanding balances, exchange rates, and manual entry |

## Boundaries

The system supports individually tracked pieces, their production stages, inquiries and reservations from prospective buyers, sales, payment-receipt facts, reports, and reference exchange rates. It does not include a payment provider, a delivery or outbound-mail integration, a general ledger, or multi-studio tenancy.

## Technology

| Concern | Stack |
| --- | --- |
| Application | React 19, TypeScript, TanStack Start / Router / Query, Vite |
| Interface | Tailwind CSS 4, Radix, i18next |
| Backend | Supabase Auth, PostgreSQL / PostgREST, RLS, and SQL RPC |
| Media | Supabase Storage, private `media` bucket, and signed URLs |
| Schema | Numbered Drizzle SQL migrations and Supabase mirrors |
| Verification | Vitest, disposable-database suites, Playwright |
| Deployment | Git connected to Lovable; database migrations and frontend release are separate |

Browser code talks to Auth and Storage directly. Application operations go through Start server functions and PostgreSQL. Git sync, database migration, and frontend publication in Lovable are separate operations.
