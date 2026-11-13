# TickFlow — Epic 0 Discovery & Architecture Baseline

Status: **APPROVED FOR DELIVERY BASELINE**  
Architecture baseline version: **0.1**  
Scope: **Alpha / Web Runtime first**

## Purpose

This package is the input to Delivery. It fixes the product boundary, architectural drivers, execution semantics, Alpha scope, NFRs, security baseline, AWS topology, and ADR decisions required to implement the first public TickFlow vertical slice.

The baseline is intentionally evolutionary. It defines extension points for Hosted Runtime, Desktop Runtime, parallel execution, branching, scheduling, public registry, paid embed, and private procedures without implementing them in Alpha.

## Product thesis

**TickFlow = Procedures as Code.**

TickFlow turns human-readable procedures into deterministic executable experiences.

Primary business hypothesis:

> A publisher or product owner will pay to embed interactive procedural content into an external site or product.

Priority weighting for the project:

- Market validation: **60%**
- Architecture / portfolio value: **30%**
- Open-source traction: **10%**

Initial investment envelope:

- **2 months**
- **17–20 hours/week**
- Alpha remains intentionally small enough to reach public validation within this envelope.

## Delivery baseline

Alpha includes:

- SPA + PWA shell
- DSL editor and manual/reference
- parser, validator, AST
- internal IR
- Web Runtime
- `notify`, `wait`, `confirm`
- parameters / variables model
- local persistence in IndexedDB
- multiple concurrent local executions
- cross-tab execution manager
- browser sleep/recovery/catch-up semantics
- `.tickflow` import/export
- URL-fragment sharing
- iframe embed + `postMessage` event protocol
- i18n-ready UI
- static AWS deployment via Terraform

Alpha excludes:

- accounts / RBAC / Cognito
- Paddle / billing
- Hosted Runtime
- Cloud Runtime scheduler
- public registry backend
- Visual Builder
- AI authoring
- HTTP primitive
- parallel DSL
- branching DSL
- subprocedures
- recurring schedules (`every`) and absolute schedules (`at`) as implemented features

These excluded capabilities are considered in the target model so that Alpha does not block their later introduction.

## Package index

1. `01_product-scope.md`
2. `02_architecture-drivers.md`
3. `03_domain-model.md`
4. `04_execution-semantics.md`
5. `05_dsl-ir-and-language-boundaries.md`
6. `06_runtime-capabilities.md`
7. `07_persistence-and-cross-tab.md`
8. `08_nfr.md`
9. `09_security-threat-model.md`
10. `10_c4-architecture.md`
11. `11_aws-alpha-topology.md`
12. `12_observability-and-product-telemetry.md`
13. `13_open-source-and-commercial-boundary.md`
14. `14_adr-register.md`
15. `15_delivery-entry-and-acceptance.md`

## Architectural principle

Do not optimize the Alpha architecture for hypothetical enterprise scale. Optimize it for:

1. correct execution semantics;
2. low fixed cost;
3. browser independence after initial load;
4. portability of procedures;
5. a clean path to Hosted / Desktop runtimes;
6. measurable market validation.
