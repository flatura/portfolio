# Architecture Drivers

## 1. Business drivers

| Driver | Priority | Architectural consequence |
|---|---:|---|
| Validate market cheaply | Critical | Static/serverless Alpha; no backend until needed |
| Fast public Alpha | Critical | SPA/PWA, Web Runtime first |
| Publisher embed hypothesis | Critical | iframe boundary and event protocol from Alpha |
| Portable procedure ecosystem | High | DSL is public artifact; `.tickflow` import/export |
| Future Hosted Runtime | High | Execution semantics independent of browser |
| Architecture portfolio value | Medium | Explicit ADRs, state model, capability model |
| OSS distribution | Medium-low | Apache-2.0 core, cloud code proprietary |

## 2. Technical drivers

- one canonical DSL;
- grammar-based parser;
- AST with source locations;
- internal normalized IR;
- runtime-core independent from React;
- immutable Execution snapshot;
- persisted state machine;
- multiple executions per browser profile;
- cross-tab coordination;
- time semantics independent from `setTimeout`;
- target support for branching, parallelism, absolute time, recurrence, subprocedures;
- no arbitrary code execution;
- low fixed cloud cost.

## 3. Constraints

- preferred cloud: AWS;
- infrastructure as code: Terraform;
- primary language: TypeScript;
- frontend: React;
- local development must be straightforward;
- Alpha runtime: browser only;
- Alpha availability: best effort;
- monetized target availability: 99.9%;
- Alpha cost target: near-zero fixed runtime cost.

## 4. Scale envelope

### Alpha

- 1–3 users
- 5–10 total procedure runs as an initial validation scale

### Year 1 planning envelope

- ~200 paying users
- ~3,000 procedure runs/day
- ~200 simultaneously waiting long-running Hosted Executions

### Success threshold

Even ~10 active users is considered meaningful product validation for the initial experiment.

This scale is deliberately small. No architecture decision should require distributed infrastructure solely to satisfy these numbers.

## 5. Architecture invariants

1. An Execution is bound to an immutable procedure snapshot.
2. Already-resolved active step inputs do not change retroactively.
3. Web execution must survive backend unavailability after assets/procedure are loaded.
4. Browser timers are not the source of truth; persisted timestamps/state are.
5. Human barriers are never replayed automatically.
6. Secrets never belong in `.tickflow` source.
7. A portable procedure may be copied independently of the official registry.
8. Unsupported capabilities are explicit, not silently emulated.
9. Runtime implementation must not depend on React UI.
10. Alpha must not require a continuously running backend process.
