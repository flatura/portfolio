# Delivery Entry Criteria and Alpha Acceptance

## 1. Epic 0 exit status

Discovery is complete enough to begin Delivery.

Open questions remaining are implementation-level ADRs, not product/architecture blockers.

Examples:

- concrete parser library;
- IndexedDB wrapper library;
- exact DSL grammar syntax;
- PWA plugin/tooling;
- UI component library, if any.

## 2. Recommended Delivery order

```text
E1 Engineering Foundation
↓
E2 DSL v0 + Parser + AST + Validator + IR
↓
E3 Runtime Core
↓
E4 Web Runtime UI
↓
E5 Persistence + Cross-tab + Recovery
↓
E6 AWS Production Infrastructure
↓
E7 URL/File Sharing
↓
E8 iframe Embed + postMessage
↓
E9 Product Telemetry P1
```

Do not start Hosted Runtime, Cognito, Paddle, AI, public registry, or advanced DSL until the Alpha acceptance scenario works.

## 3. Architecture acceptance scenario

Delivery is architecturally successful when the following end-to-end scenario passes.

### Authoring

1. User opens TickFlow locally or from production.
2. Writes `steak.tickflow`.
3. Parser/validator reports source-positioned errors.
4. Valid source compiles to IR.

### Execution

5. User starts execution.
6. Editor/source snapshot becomes immutable for that Execution.
7. `notify` displays and plays sound.
8. `wait` displays countdown.
9. `confirm` blocks continuation.
10. User can start another procedure concurrently.

### Pause/recovery

11. Pause freezes relative waits.
12. Browser tab/computer is suspended/closed.
13. Execution state remains in IndexedDB.
14. User reopens TickFlow.
15. Recovery calculates elapsed time.
16. Missed notifications are shown with “how long ago”.
17. Recovery never crosses an unresolved human barrier automatically.

### Cross-tab

18. Two TickFlow tabs show the same execution state.
19. The most recently active visible tab holds the side-effect lease.
20. A duplicated side effect is not emitted by two tabs.

### Portability

21. User saves `.tickflow`.
22. File can be opened again.
23. User creates a compressed fragment share URL.
24. Another device/browser can open and run it.

### Embed

25. External HTML page contains TickFlow iframe.
26. Embedded procedure runs independently.
27. Host page receives:
    - `tickflow.ready`
    - `execution.started`
    - `step.started`
    - `step.completed`
    - `execution.completed` or `execution.failed`

### Infrastructure

28. Production SPA is served by CloudFront from private S3.
29. TLS works through ACM.
30. Deployment is Terraform/GitHub Actions controlled.
31. No backend is required for core Alpha.

## 4. Required test families

### Language

- parser fixtures;
- syntax diagnostics;
- validation fixtures;
- expression/variable resolution unit tests.

### Runtime

- state transitions;
- immutable snapshot;
- Pause/Resume;
- cancel/restart;
- barrier semantics.

### Temporal

- wait countdown;
- browser sleep catch-up;
- missed notify stack;
- no replay across confirm;
- clock skew edge cases where practical.

### Persistence

- transactional snapshot update;
- schema migration;
- corrupted/incompatible state;
- crash/reopen.

### Cross-tab

- leader acquisition;
- lease expiry;
- leader takeover;
- duplicate effect suppression.

### Embed

- origin/source validation;
- event protocol;
- sandbox policy;
- same procedure as standalone and embedded.

### Security

- XSS strings rendered as text;
- decompression/source limits;
- malformed fragment;
- AST limit;
- CSP regression.

## 5. Definition of Ready for each implementation epic

Before a coding model receives an epic:

1. architecture baseline files are included in context;
2. relevant ADRs are listed;
3. repository is scanned;
4. impacted packages are identified;
5. implementation is broken into atomic tasks;
6. tests are specified per task;
7. forbidden scope is explicit;
8. migration/backward-compatibility impact is stated;
9. Definition of Done is measurable.

## 6. Role of expensive planning model

The high-capability model acts as Tech Lead / Solution Architect:

```text
scan repository
→ validate assumptions
→ identify interfaces
→ define task graph
→ specify tests
→ identify regressions
→ produce implementation-plan-E##.md
```

Lower-cost agents implement atomic tasks under that plan.

## 7. Hard stop rule

If implementation of an Alpha epic starts requiring:

- Cognito;
- billing;
- distributed messaging;
- Step Functions;
- hosted scheduler;
- PostgreSQL/DynamoDB for core execution;
- complex parallel syntax;
- generic HTTP automation;

stop and re-check scope before continuing.

The Alpha architecture is intentionally client-first.
