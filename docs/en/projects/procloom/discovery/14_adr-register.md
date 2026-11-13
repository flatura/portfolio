# ADR Register

This file is the register. Delivery should create individual ADR files for decisions marked **Accepted**.

| ADR | Decision | Status |
|---|---|---|
| ADR-001 | TickFlow is Procedures as Code, not generic automation | Accepted |
| ADR-002 | Alpha is Web Runtime only | Accepted |
| ADR-003 | TypeScript is the single implementation language for Alpha core/runtime | Accepted |
| ADR-004 | React + Vite frontend; runtime-core UI-independent | Accepted |
| ADR-005 | Modular monorepo, not microservices | Accepted |
| ADR-006 | DSL is public portable contract; IR is internal | Accepted |
| ADR-007 | Grammar-based parser; concrete library chosen by spike | Accepted / implementation pending |
| ADR-008 | Execution uses immutable procedure snapshot | Accepted |
| ADR-009 | ProcedureVersion immutable in Hosted target | Accepted |
| ADR-010 | IndexedDB is authoritative local execution storage | Accepted |
| ADR-011 | BroadcastChannel coordinates tabs; state remains in IndexedDB | Accepted |
| ADR-012 | Latest active visible tab owns short side-effect lease | Accepted |
| ADR-013 | Web timer callbacks are not authoritative | Accepted |
| ADR-014 | `wait` freezes during Pause | Accepted |
| ADR-015 | absolute/calendar targets do not shift during Pause | Accepted |
| ADR-016 | recovery replays non-human transitions and stops at human barriers | Accepted |
| ADR-017 | recurring missed events are coalesced | Accepted |
| ADR-018 | target parallel join defaults to ALL | Accepted |
| ADR-019 | no CountDownLatch-like DSL primitive without demonstrated need | Accepted |
| ADR-020 | PWA provides offline shell, not durable scheduling | Accepted |
| ADR-021 | URL sharing uses compressed DSL in fragment | Accepted |
| ADR-022 | `.tickflow` contains portable source/metadata, not ACL/secrets | Accepted |
| ADR-023 | Alpha embed uses iframe + postMessage | Accepted |
| ADR-024 | HTTP primitive is outside Alpha | Accepted |
| ADR-025 | Secrets are runtime bindings and write-only from normal UI/API | Accepted |
| ADR-026 | Alpha AWS topology is CloudFront + private S3 + ACM | Accepted |
| ADR-027 | Infrastructure managed by Terraform | Accepted |
| ADR-028 | GitHub Actions deploys via AWS OIDC | Accepted |
| ADR-029 | OSS core under Apache-2.0; cloud/commercial code proprietary | Accepted |
| ADR-030 | Alpha telemetry P1 may use Lambda → CloudWatch Logs | Accepted |
| ADR-031 | SSR/SEO optimization deferred; Alpha is SPA | Accepted |
| ADR-032 | Hosted Runtime remains serverless-first hypothesis | Proposed for future Discovery |
| ADR-033 | Hosted backend language remains TypeScript unless future evidence contradicts | Proposed |
| ADR-034 | `at/every` exact grammar deferred; execution semantics defined first | Accepted |
| ADR-035 | languageVersion added when compatibility boundary is needed | Accepted |

## ADR template

Each implementation ADR should contain:

```text
Title
Status
Context
Decision
Alternatives
Consequences
Risks
Revisit trigger
```
