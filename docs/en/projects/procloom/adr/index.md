# ProcLoom architecture decisions

These records describe ProcLoom, called TickFlow in the source baseline. Documents about DocCompile were used only as style examples. Its backend, infrastructure implementation, and code references are not evidence for ProcLoom.

## Evidence and status

The supplied baseline is labeled **APPROVED FOR DELIVERY BASELINE**, version 0.1. It fixes decisions and acceptance criteria; it is not an as-built report. One DSL section uses “Implemented,” but the package overall remains a delivery baseline. No product repository, CI results, deployed-state inventory, or measured costs were supplied for this task.

- **Accepted** means accepted in the baseline or explicitly constrained by the author, not verified in code.
- **Accepted / target scope** reserves future semantics; it does not mean that capability exists in Alpha.
- **Proposed** is retained for Hosted Runtime discovery.
- **Implementation status: Not verified against code** applies throughout this package. For excluded features, the baseline additionally establishes that they are outside Alpha.
- **Decision date: Unknown** avoids inventing dates. Record preparation on 2026-11-10 is not the historical decision date.
- Alternatives and analytical rationale are reconstructed unless a source records them. No comparative trial is claimed.

This is a reconstructed decision package, not a replacement for ADR history already present in the product repository. The author's draft numbering is retained for ADR-001–ADR-006; its broad remaining topics are split below. Baseline ADR identifiers belong to a different register. Importing into an existing repository requires reconciling identifiers rather than overwriting existing ADRs.

## Architecture register

| Record | Scope | Decision status |
|---|---|---|
| [ADR-001: No always-on application backend for Alpha](ADR-001-no-always-on-backend.md) | Alpha | Accepted |
| [ADR-002: AWS static delivery with a private S3 origin](ADR-002-aws-static-delivery.md) | Alpha | Accepted |
| [ADR-003: Terraform for reproducible infrastructure lifecycle](ADR-003-terraform.md) | Alpha | Accepted |
| [ADR-004: Parse and execute free procedures in the browser](ADR-004-browser-execution.md) | Alpha | Accepted |
| [ADR-005: A bounded declarative Alpha command set](ADR-005-bounded-dsl.md) | Alpha | Accepted |
| [ADR-006: Keep ping out of Web Runtime and reject unsupported capabilities](ADR-006-network-capabilities.md) | Alpha | Accepted |
| [ADR-007: IndexedDB as authoritative local execution storage](ADR-007-indexeddb-state.md) | Alpha | Accepted |
| [ADR-008: Coordinate tabs through persisted leases and an effect ledger](ADR-008-cross-tab-effects.md) | Alpha | Accepted |
| [ADR-009: Sound is a best-effort supplement to durable visual notifications](ADR-009-notification-audio.md) | Alpha | Accepted |
| [ADR-010: Share compressed source in the URL fragment](ADR-010-url-sharing.md) | Alpha | Accepted |
| [ADR-011: Portable source files exclude execution authority and secrets](ADR-011-portable-files.md) | Alpha | Accepted |
| [ADR-012: Isolate embedded execution behind iframe and postMessage](ADR-012-iframe-embed.md) | Alpha | Accepted |
| [ADR-013: Public DSL and internal IR with a separate compilation pipeline](ADR-013-dsl-ast-ir.md) | Alpha | Accepted |
| [ADR-014: Bind each execution to an immutable procedure snapshot](ADR-014-immutable-snapshot.md) | Alpha | Accepted |
| [ADR-015: Persist temporal semantics and stop recovery at human barriers](ADR-015-time-and-recovery.md) | Alpha | Accepted |
| [ADR-016: SPA/PWA supports offline use, not durable scheduling](ADR-016-pwa-offline-shell.md) | Alpha | Accepted |
| [ADR-017: A modular TypeScript application with a UI-independent runtime](ADR-017-modular-typescript-core.md) | Alpha | Accepted |
| [ADR-018: Treat procedure source as bounded untrusted declarative input](ADR-018-untrusted-input.md) | Alpha | Accepted |
| [ADR-019: Bounded product telemetry through a separate ingestion endpoint](ADR-019-product-telemetry.md) | Alpha | Accepted |
| [ADR-020: Short-lived OIDC identity for deployment automation](ADR-020-oidc-deployment.md) | Alpha | Accepted |
| [ADR-021: Version persisted state and preserve incompatible executions](ADR-021-state-compatibility.md) | Alpha | Accepted |
| [ADR-022: Reserve distinct semantics for calendar and recurring schedules](ADR-022-calendar-semantics.md) | Target; outside Alpha | Accepted |
| [ADR-023: Model independent branches without shipping parallel syntax in Alpha](ADR-023-parallel-target.md) | Alpha model / target parallel behavior | Accepted |
| [ADR-024: Keep secrets and permissions outside portable procedures](ADR-024-runtime-secret-bindings.md) | Alpha | Accepted |
| [ADR-025: Defer Hosted Runtime topology until dedicated discovery](ADR-025-hosted-runtime-hypothesis.md) | Future Hosted Runtime | Proposed |
| [ADR-026: Separate procedure identity, source versions, and execution snapshots](ADR-026-procedure-versioning.md) | Target; Alpha distinction retained | Accepted |

## Product and distribution records

- [PDR-001: Product boundary](PDR-001-product-boundary.md)
- [PDR-002: Open-core boundary](PDR-002-open-core-boundary.md)

## Mapping from the author's draft

| Draft topic | Result |
|---|---|
| ADR-001: idle cost / serverless | ADR-001: no always-on backend; avoids inventing Lambda for Alpha execution |
| ADR-002: AWS Free Tier | ADR-002: provider/static topology; Free Tier is a motivation, not a cost guarantee |
| ADR-003: reproducible Terraform lifecycle | ADR-003; CI workload identity is separated into ADR-020 |
| ADR-004: free client execution and telemetry | ADR-004: execution location; ADR-019: telemetry and privacy boundary |
| ADR-005: command pool | ADR-005: language scope; ADR-013: compilation boundaries; token spelling stays in language specification |
| ADR-006: ping outside browser | ADR-006: runtime capability boundary; future native/server ping is not delivered |
| ADR-007: tabs and recovery | ADR-007: storage; ADR-008: coordination; ADR-014: snapshots; ADR-015: time/recovery; ADR-021: compatibility |
| ADR-008: sound | ADR-009: best-effort channel and non-audio fallback |
| ADR-009: sharing | ADR-010: URL fragment; ADR-011: files; ADR-012: external embed |
| ADR-010: blank | Replaced by the explicit additional records; no presumed author decision assigned to the blank entry |

## Mapping from the baseline register

All 35 baseline entries are accounted for below. Consolidation groups decisions with a shared problem and revisit trigger. Proposed or future entries are not promoted to implemented capabilities.

| Baseline ID | Record(s) in this package |
|---|---|
| Baseline ADR-001 | PDR-001 |
| Baseline ADR-002 | ADR-004 / PDR-001 |
| Baseline ADR-003 | ADR-017 |
| Baseline ADR-004 | ADR-017 |
| Baseline ADR-005 | ADR-017 |
| Baseline ADR-006 | ADR-013 |
| Baseline ADR-007 | ADR-005 / ADR-013 |
| Baseline ADR-008 | ADR-014 |
| Baseline ADR-009 | ADR-026 |
| Baseline ADR-010 | ADR-007 |
| Baseline ADR-011 | ADR-008 |
| Baseline ADR-012 | ADR-008 |
| Baseline ADR-013 | ADR-015 |
| Baseline ADR-014 | ADR-015 |
| Baseline ADR-015 | ADR-022 |
| Baseline ADR-016 | ADR-015 |
| Baseline ADR-017 | ADR-022 |
| Baseline ADR-018 | ADR-023 |
| Baseline ADR-019 | ADR-023 |
| Baseline ADR-020 | ADR-016 |
| Baseline ADR-021 | ADR-010 |
| Baseline ADR-022 | ADR-011 |
| Baseline ADR-023 | ADR-012 |
| Baseline ADR-024 | ADR-005 / ADR-006 |
| Baseline ADR-025 | ADR-024 |
| Baseline ADR-026 | ADR-001 / ADR-002 |
| Baseline ADR-027 | ADR-003 |
| Baseline ADR-028 | ADR-020 |
| Baseline ADR-029 | PDR-002 |
| Baseline ADR-030 | ADR-019 |
| Baseline ADR-031 | ADR-016 |
| Baseline ADR-032 | ADR-025 |
| Baseline ADR-033 | ADR-025 (hypothesis retained; no separate language decision) |
| Baseline ADR-034 | ADR-005 / ADR-022 |
| Baseline ADR-035 | ADR-021 |

## Sources

- [Architecture baseline v0.1](../discovery/TickFlow_Architecture_Baseline_v0.1.md), supplied unmodified. Internal `FILE:` labels identify the original sections cited in each record; these are section identities, not claims about current repository paths.
- Author's draft supplied in this conversation: cost, AWS Free Tier motivation, Terraform lifecycle, local execution, ping restrictions, multi-tab recovery, sound, and sharing.
- [Assessment and verification notes](assessment-and-verification-ru.md)

The baseline source copy contains its original internal filenames; it is archival evidence, not an independently linked multi-file documentation tree.
