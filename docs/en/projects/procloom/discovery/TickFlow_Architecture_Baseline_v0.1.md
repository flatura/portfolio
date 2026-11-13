

<!-- FILE: 00_README.md -->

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


<!-- FILE: 01_product-scope.md -->

# Product Scope

## 1. Product definition

TickFlow is a platform for authoring, running, sharing, and embedding executable procedures.

The central concept is **Procedure**, not Timer, Workflow, Job, or Automation.

A procedure is a portable artifact that describes a sequence of human and time-based steps which can be executed by one of several runtimes.

## 2. Primary actors

### Alpha

1. **Author / power user**
   - writes DSL;
   - runs procedures;
   - saves `.tickflow`;
   - shares via URL;
   - embeds via iframe.

2. **Consumer**
   - opens a shared procedure;
   - executes it without knowing DSL;
   - receives notifications and countdowns;
   - confirms blocking human steps.

3. **Technical user**
   - inspects source;
   - adapts/forks source manually;
   - later becomes the initial audience for OSS runtime tooling.

### Later

- Publisher
- Creator
- Business operator
- Registry user
- Hosted Runtime user
- Enterprise administrator

## 3. Initial market validation scenario

First B2B validation:

```text
Existing cooking article
        ↓
Embedded “Run steak procedure”
        ↓
Anonymous visitor
        ↓
Timed interactive execution
        ↓
Host page receives execution.completed
```

Cooking is a showcase, not a commitment to cooking as the final vertical.

## 4. Product boundaries

TickFlow does:

- describe procedures;
- execute procedures deterministically;
- involve humans in execution;
- support temporal behavior;
- share portable procedure artifacts;
- embed execution in external products.

TickFlow does not aim to become:

- Cron replacement;
- generic automation platform;
- ETL platform;
- CI/CD engine;
- arbitrary shell runner;
- general-purpose workflow/BPM suite;
- Temporal/n8n competitor.

A future machine-action primitive is accepted only when it supports a procedure involving human/time/runtime interaction.

## 5. Alpha scope

### In

- Web Runtime
- local execution
- multiple local executions
- DSL editor
- local recovery
- URL sharing
- portable file
- iframe embed
- UI notifications + sound
- blocking confirm
- countdown wait
- PWA shell

### Out

- user accounts
- registry backend
- private procedures
- hosted execution
- billing
- AI
- public community
- visual builder
- parallel execution syntax
- branching syntax
- HTTP actions
- calendar/recurring scheduler implementation

## 6. Alpha exit hypothesis

The product must demonstrate that a user can:

1. write a procedure;
2. run it;
3. leave or suspend the browser;
4. recover execution correctly;
5. share the procedure without backend storage;
6. open the same procedure on another device;
7. embed the same procedure into an external page;
8. receive execution events from the embed.

## 7. Commercial direction

Target model:

```text
Free:
portable format
local execution
public/basic embed
OSS core

Paid:
hosted registry
private procedures
managed embed
analytics
branding
Cloud Runtime
execution history
business controls
```

The first monetization candidate is managed Publisher Embed, not consumer timer subscription.


<!-- FILE: 02_architecture-drivers.md -->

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


<!-- FILE: 03_domain-model.md -->

# Domain Model

## 1. Core concepts

```mermaid
classDiagram
    class Procedure {
      +UUID? id
      +string title
      +int? version
      +string source
      +Metadata metadata
    }

    class ProcedureVersion {
      +UUID procedureId
      +int versionNumber
      +string source
      +Instant createdAt
    }

    class CompiledProcedure {
      +IR ir
      +CapabilitySet requiredCapabilities
    }

    class Execution {
      +UUID id
      +ExecutionStatus status
      +ProcedureSnapshot snapshot
      +ExecutionContext context
      +Instant createdAt
      +Instant? completedAt
    }

    class ExecutionBranch {
      +UUID id
      +BranchStatus status
      +InstructionPointer pointer
      +TemporalState? temporalState
    }

    class RuntimeEnvironment {
      +EnvironmentVariables env
      +SecretBindings secrets
      +RuntimeCapabilities capabilities
    }

    Procedure "1" --> "0..*" ProcedureVersion
    ProcedureVersion --> CompiledProcedure
    Execution --> ProcedureVersion : logical source
    Execution --> CompiledProcedure : immutable snapshot
    Execution "1" --> "1..*" ExecutionBranch
    Execution --> RuntimeEnvironment
```

## 2. Procedure

A Procedure is the logical identity of a reusable executable procedure.

For Alpha, a `.tickflow` file may contain:

- optional stable UUID;
- optional integer version;
- title;
- descriptive metadata;
- declared author metadata;
- language version later;
- DSL source.

The author field inside frontmatter is **declared metadata**, not verified identity.

Ownership and verified authorship belong to the future Registry.

## 3. ProcedureVersion

Hosted target model:

```text
Procedure
  id = stable identity

ProcedureVersion
  procedureId
  versionNumber
  source
  createdAt
```

ProcedureVersion is immutable.

Publishing a modified procedure creates a new version.

Alpha local files do not retain historical versions; saving overwrites the local current file and increments version metadata if present.

## 4. Execution

Execution is a concrete run of one immutable procedure snapshot.

Creation:

```text
Procedure source
   ↓ compile
CompiledProcedure
   ↓ Start
immutable ProcedureSnapshot
   ↓
Execution
```

Editing the source never changes an already-started Execution.

Restart creates a new Execution ID.

Stopping an Execution sets `CANCELLED`; it cannot be resumed.

## 5. ExecutionBranch

The target execution model supports multiple branches even though Alpha creates only one root branch.

This prevents the domain model from assuming strict sequentiality.

Target parallel structure:

```text
Execution
  ├─ Branch A
  ├─ Branch B
  └─ Branch C
```

Initial join policy for future `parallel` is `ALL`.

No CountDownLatch-like DSL primitive is included. If cross-branch synchronization becomes necessary, domain-level `signal/await` or barrier constructs should be evaluated from real use cases.

## 6. Variables and bindings

Four distinct concepts:

### Constant

Defined in source and immutable.

### Parameter

Provided before Start and frozen into the Execution snapshot.

### Variable

Mutable execution state.

### Environment

Runtime-provided binding independent of procedure source.

Environment changes affect only steps that resolve the value **after** the change.

A value is resolved once when a step is activated. Active step semantics do not change retroactively.

### Secret

Runtime-managed credential binding.

A procedure can reference a secret name but must never contain or export the secret value.

Secret values are write-only from normal product UI/API perspective.

## 7. Permissions and ownership

Not part of `.tickflow`.

Future Registry stores:

- owner;
- ACL/RBAC;
- publish state;
- verified author;
- billing entitlement;
- visibility.

The portable file remains independent of Registry access controls.


<!-- FILE: 04_execution-semantics.md -->

# Execution Semantics

## 1. State model

### ExecutionStatus

```text
CREATED
RUNNING
PAUSED
RECOVERY_REQUIRED
COMPLETED
CANCELLED
FAILED
```

### BranchStatus

```text
READY
RUNNING
WAITING_TIME
WAITING_USER
BLOCKED
COMPLETED
CANCELLED
FAILED
```

`WAITING_TIME` is generic. It does not mean only `wait` or only `at`.

Temporal state identifies semantics:

```text
DELAY
WALL_CLOCK
RECURRENCE
```

## 2. `notify`

Alpha semantics:

```text
notify
→ display UI message
→ play sound if permitted
→ record emitted event
→ complete immediately
→ execution continues
```

`notify` is non-blocking.

The message remains visible in current execution history/UI.

## 3. `confirm`

Alpha semantics:

```text
confirm
→ display blocking human interaction
→ branch = WAITING_USER
→ continue only after explicit confirmation
```

Alpha has only one positive action: Continue/Confirm.

Future `choice` and `input` are different primitives.

A human barrier blocks only its branch, not the entire Execution.

## 4. `wait`

`wait` represents relative active execution time.

Example:

```text
wait 5
```

Default Alpha unit: minutes.

During Pause:

```text
elapsed execution time stops
remaining delay is preserved
```

If 3 of 10 minutes elapsed before Pause, Resume continues with 7 minutes.

The runtime stores persisted temporal state; `setTimeout` is only a wake-up optimization.

## 5. Absolute time: target semantics

Target primitive:

```text
at 14:30
```

or a date-qualified equivalent.

When the branch enters the step, the runtime resolves it to a concrete instant using the Execution timezone.

Once resolved, the instant is immutable.

Pause does not move the absolute target.

If the target passes during Pause:

- the occurrence becomes due/missed;
- no side effects execute while globally paused;
- on Resume, recovery/catch-up applies.

A time-only `at 14:30` must have a deterministic resolution rule. Proposed target rule:

> Resolve to the next occurrence of 14:30 in the fixed Execution timezone at or after step activation.

A date-qualified `at` resolves exactly to the stated local date/time.

## 6. Recurrence: target semantics

`every` is a first-class scheduling primitive, not sugar over `repeat + wait`.

Examples:

```text
every 6h
every 6h from 12:00
every day at 14:30
every 8h for 7d
every 8h repeat 21
every 8h until 2026-10-20
```

Reason:

- `wait` is execution-time based and freezes during Pause;
- `every` is wall-clock schedule based and does not shift its schedule because of Pause.

Unbounded recurrence is allowed only when explicitly represented as “runs until stopped”.

## 7. Global Pause

Pause is global.

During Pause:

- no branch advances;
- no side effect is emitted;
- `wait` delay freezes;
- absolute/recurring schedule targets do not move;
- due occurrences are recorded as due/missed;
- Resume performs recovery according to missed-event policy.

## 8. Browser sleep/recovery

Browser Web Runtime can stop executing at any time.

Persisted state is authoritative.

On recovery:

```text
load snapshot
→ compare temporal targets with now
→ replay deterministic non-human transitions
→ collect missed notify events
→ stop at first human barrier
→ persist recovered state
→ render recovery summary
```

### Example

```text
wait 5
notify A
wait 5
notify B
wait 5
notify C
```

User returns after one hour:

```text
Missed:
A — 55 minutes ago
B — 50 minutes ago
C — 45 minutes ago

Execution completed
```

### Human barrier

```text
wait 5
notify A
wait 5
confirm X
wait 5
notify B
```

Recovery stops at:

```text
A missed
confirm X pending
```

The later wait never started because the confirm was never completed.

This invariant applies to future:

- `confirm`;
- `choice`;
- `input`.

## 9. Recurring missed events

Recurring schedules do not generate an unbounded queue.

Default target policy:

```text
missed recurring occurrences → coalesce
```

Example:

```text
Medication reminder missed 14 times.
Most recent occurrence: 2 hours ago.
```

If a recurring branch is waiting on human confirmation, later occurrences aggregate as overdue/missed rather than creating multiple confirmation dialogs.

## 10. Error model

Distinguish:

```text
BLOCKED
```

Execution/branch needs intervention and may continue.

```text
FAILED
```

An unrecovered runtime failure terminated normal execution.

Recovery UI for applicable errors may expose:

- Retry current step;
- Stop;
- Restart procedure.

Restart always creates a new Execution ID.

## 11. Parallel target model

Future:

```text
parallel {
    branch A { ... }
    branch B { ... }
    branch C { ... }
}
```

Initial join semantic:

```text
ALL branches must complete
```

Each branch has:

- independent instruction pointer;
- independent wait state;
- independent human barrier;
- observable state.

No generic latch/countdown primitive in the initial language.

## 12. Timezone

Execution fixes an IANA timezone at Start, e.g.:

```text
Europe/Istanbul
Europe/Berlin
America/New_York
```

Browser runtime defaults to browser timezone.

Timezone does not silently change because the user travels.

Calendar schedules are evaluated in the fixed Execution timezone.

Target DST semantics:

- nonexistent local time → next valid instant;
- ambiguous local time → first occurrence.

These rules must be tested before `at/every` reach Delivery.


<!-- FILE: 05_dsl-ir-and-language-boundaries.md -->

# DSL, AST and IR Boundaries

## 1. Public contract

The DSL is the public portable authoring format.

The intended ecosystem is PlantUML-like:

```text
small textual source
→ easy copy/paste
→ Git-friendly
→ file-friendly
→ runtime-independent
```

The first visual builder, when introduced, becomes another authoring surface for the same semantic model.

## 2. Compilation pipeline

```text
.tickflow source
      ↓
grammar parser
      ↓
AST
      ↓
semantic validator
      ↓
compiler/normalizer
      ↓
IR
      ↓
runtime-core
```

## 3. AST

AST should preserve:

- syntactic structure;
- source ranges;
- comments/metadata where useful;
- diagnostics positions.

AST is not execution state.

## 4. IR

IR = Intermediate Representation.

IR is a normalized runtime-oriented representation.

Example:

```json
{
  "steps": [
    {
      "id": "s1",
      "type": "NOTIFY",
      "message": "Turn the steak",
      "blocking": false
    },
    {
      "id": "s2",
      "type": "WAIT",
      "durationMs": 120000
    }
  ]
}
```

Alpha policy:

- IR is internal;
- IR may be versioned internally;
- IR is not promised as a public compatibility contract;
- `.tickflow` source remains the portable public artifact.

This avoids freezing compiler internals before multiple runtimes actually need a stable binary/data contract.

## 5. Alpha primitives

Implemented:

```text
notify
wait
confirm
```

Variables/parameters are supported in the language model with deliberately small types.

Recommended baseline types:

```text
string
number
boolean
duration
```

No units type system in Alpha.

## 6. Future primitives considered by architecture

Not implemented in Alpha:

```text
choice
input
if
repeat
parallel
at
every
call/subprocedure
http
webhook
deadline
```

The parser/IR architecture must allow these without assuming a permanently flat sequential list.

## 7. Expressions

The target language supports expressions such as:

```text
wait delay
if temperature > 90
```

Expression evaluation must be isolated from parsing and must not use `eval` or arbitrary JavaScript.

## 8. Capability inference

Required runtime capabilities are inferred automatically from compiled primitives.

Example:

```text
notify sound
confirm
```

may imply:

```text
audio
user-input
```

Explicit declarations are reserved for requirements that cannot be inferred.

## 9. Subprocedures

Target supports both:

1. bundled/local reusable procedures;
2. immutable external dependency by ID/version.

Alpha implements neither.

The target dependency model must avoid silently executing “latest” mutable external source.

## 10. Language versioning

Alpha may omit explicit `languageVersion` until grammar stabilizes.

Once compatibility matters, `.tickflow` frontmatter must support:

```yaml
languageVersion: 1
```

A future runtime should reject or migrate unsupported language versions explicitly rather than guessing.


<!-- FILE: 06_runtime-capabilities.md -->

# Runtime Capability Model

## 1. Runtime families

Target:

```text
                TickFlow DSL
                     ↓
                 AST / IR
                     ↓
      ┌──────────────┼──────────────┐
      ↓              ↓              ↓
 Web Runtime    Hosted Runtime   Desktop Runtime
```

Alpha implements Web Runtime only.

## 2. Capability matrix

| Capability | Web | Hosted | Desktop |
|---|---|---|---|
| relative wait | yes | yes | yes |
| human confirm/input | yes | via client UI | yes |
| UI notify | yes | via client UI/push later | yes |
| sound | browser-limited | via client | yes |
| absolute schedule | target | yes | yes |
| recurrence | target | yes | yes |
| local persistence | IndexedDB | server | local DB/files |
| durable execution with browser closed | no | yes | yes |
| HTTP | future/conditional | reliable | allowed by policy |
| secrets | no usable secret exposure | managed | secure local store |
| local network/files | no | no | future |
| shell/script execution | no | no | not planned by default |

## 3. Capability compatibility

Compiler derives required capabilities.

Runtime evaluates:

```text
procedure requirements
    vs
runtime capabilities
```

Result may be:

```text
SUPPORTED
PARTIALLY_SUPPORTED
UNSUPPORTED
```

Unsupported behavior is never silently replaced with different business semantics.

Fallback behavior must be explicit in procedure semantics.

## 4. HTTP

HTTP is outside Alpha.

Future Web HTTP:

- subject to CORS;
- subject to explicit user consent/security model;
- cannot depend on protected secrets;
- must prevent access to dangerous local/private targets where applicable;
- cannot be advertised as server-grade reliable integration.

Hosted HTTP:

- server-side;
- durable/retriable;
- SSRF protected;
- secret binding allowed through managed runtime.

Desktop HTTP:

- controlled by desktop runtime permission model.

## 5. PWA

PWA provides:

- installability;
- cached shell/assets;
- offline local authoring/execution after required resources are cached;
- improved mobile UX.

PWA/service worker is **not** treated as a durable scheduler.

Mobile OS/browser may suspend:

- pages;
- JavaScript timers;
- service workers;
- audio.

Therefore persisted temporal state remains authoritative.

## 6. Hosted Runtime target

Hosted Execution continues without an open browser.

Conceptual model:

```text
Browser
  ↓ start
Hosted Runtime
  ↓
persistent Execution state
  ↓
scheduler / wake-up
  ↓
state transition
```

The browser is a client/observer, not the execution process.

Webhooks are not used to update browser state. Browser live updates may later use:

- polling;
- SSE;
- WebSocket;
- Web Push for notifications.


<!-- FILE: 07_persistence-and-cross-tab.md -->

# Persistence and Cross-Tab Coordination

## 1. Local persistence

Source of truth for Alpha local state:

```text
IndexedDB
```

Do not use cookies for execution state.

Cookies are unsuitable because:

- size is small;
- they are sent with HTTP requests;
- they do not provide the desired structured transactional storage model.

## 2. Persisted objects

At minimum:

```text
LocalDraft
ExecutionSnapshot
ExecutionBranchState
EventLedger
RuntimeMetadata
```

Every stored object has `schemaVersion`.

## 3. Persistence rule

Persist after every acknowledged state transition.

A transition is not considered durable until IndexedDB commit succeeds.

Browser storage is not a backup. Clearing site data may remove:

- drafts;
- active executions;
- local metadata.

Users who need portable durability must save `.tickflow`.

## 4. Cross-tab synchronization

All TickFlow tabs in the same browser profile share local executions.

Architecture:

```text
Tab A ─┐
Tab B ─┼── IndexedDB
Tab C ─┘

Tabs exchange invalidation/activity messages through BroadcastChannel.
```

IndexedDB is authoritative. BroadcastChannel is notification/coordination only.

## 5. Side-effect leader

Only one tab should emit non-idempotent local side effects such as sound.

Leader selection policy:

> The most recently user-active, eligible, visible TickFlow tab owns a short renewable lease.

Each tab has:

```text
tabId
lastInteractionAt
visibility
heartbeatAt
```

A lease record is persisted/atomically updated.

A tab can claim leadership when:

- it receives recent user interaction;
- it becomes the active visible TickFlow tab;
- current lease expires/stales.

If a leader disappears, another eligible tab takes over.

## 6. Browser mute limitation

A browser tab muted through browser UI may not expose a reliable application-level signal.

Therefore Alpha cannot guarantee that a sound is audible if the user explicitly muted the selected tab.

Mitigations:

- prefer latest visible active tab;
- render UI notification in all synchronized tabs;
- keep missed-notification history;
- future browser notifications may provide an additional channel.

Do not introduce complex cross-tab audio duplication to solve an inherently browser-controlled mute case.

## 7. Idempotency ledger

Maintain a compact event/side-effect ledger:

```text
eventId
executionId
stepId
effectType
emittedAt
```

Purpose:

- recovery does not replay already-emitted sound incorrectly;
- multiple tabs do not emit the same effect;
- a leader takeover can determine whether an effect has already been executed.

This is not full event sourcing.

## 8. Recovery

On page load:

1. load incomplete executions;
2. validate stored schema version;
3. migrate or mark incompatible;
4. acquire/observe tab coordination;
5. calculate missed temporal transitions;
6. stop at human barrier;
7. persist recovery result;
8. show summary.

If stored execution cannot be migrated safely:

```text
This execution cannot be resumed by this version of TickFlow.
```

The application must not silently discard it.


<!-- FILE: 08_nfr.md -->

# Non-Functional Requirements

## 1. Availability

### Alpha

- best-effort hobby/product-validation availability;
- no formal SLA;
- static hosting should remain highly available by construction.

### First monetization target

- target service availability: **99.9%** for hosted/registry APIs where commercially relevant.

## 2. Offline survivability invariant

Once the Web Runtime application and procedure are loaded, an active local execution must not require TickFlow backend availability to continue or recover.

This is an architectural invariant.

## 3. Durability / RPO

| Resource | Alpha expectation |
|---|---|
| local unsaved draft | best effort |
| saved `.tickflow` | user-managed file durability |
| active Web Execution | no acknowledged transition lost after successful IndexedDB commit |
| published Hosted Procedure | future target RPO approximately 0 |
| Hosted execution history | future, tier/SLA dependent |

## 4. Performance

Alpha goals:

- editor input remains responsive for normal source;
- parse/validate should feel interactive;
- execution transitions should be effectively immediate;
- countdown rendering does not drive authoritative state.

Hard limits initially:

```text
source <= 100 KB
AST nodes <= 10,000
active local executions <= 100
target nesting limit <= 32
```

Values are configuration, not permanent product promises.

## 5. Compatibility

Target browsers:

- Chrome latest: full;
- Edge latest: full;
- Firefox latest: supported;
- Safari desktop/iOS: best effort during Alpha.

PWA/background differences must not block Alpha release.

## 6. Internationalization

- UI architecture is i18n-ready from Alpha;
- DSL keywords/functions remain Latin/English;
- procedure content is Unicode and may be in any language.

## 7. Maintainability

- TypeScript strict mode;
- modular monorepo;
- runtime-core independent of React;
- grammar-based parser;
- ADR log;
- fixture-based execution tests;
- state-machine tests;
- schema migration tests.

## 8. Scalability

Do not pre-scale for millions.

Year-1 planning load:

```text
~3,000 procedure runs/day
~200 concurrent long waits in future Hosted Runtime
```

This is compatible with simple serverless infrastructure.

## 9. Cost

Alpha fixed infrastructure should be near-zero/very low.

Avoid managed components with non-trivial fixed monthly cost unless they are required by validated functionality.

## 10. Recoverability

Stored execution state must contain a schema version.

Upgrade behavior:

```text
compatible → open
migratable → migrate
incompatible → explicit error + preserve data
```

Silent data loss is forbidden.

## 11. Accessibility

Alpha UI should use semantic controls, keyboard operation, readable countdown state, and non-audio-only notification cues.

Sound may supplement UI but never be the only notification channel.


<!-- FILE: 09_security-threat-model.md -->

# Security and Threat Model

## 1. Alpha trust model

Procedure source is untrusted input.

Alpha source may control declarative procedure behavior only.

Forbidden:

- `eval`;
- arbitrary JavaScript;
- arbitrary scripts;
- raw HTML primitive;
- direct secret values;
- shell execution;
- local network/filesystem access.

## 2. Main threats

### XSS / markup injection

Mitigation:

- render procedure text as text, not raw HTML;
- React escaping defaults;
- no raw HTML primitive;
- sanitize any future rich text separately.

### Compressed URL abuse

Threats:

- extremely long fragments;
- decompression bomb;
- pathological parser input.

Mitigation:

- pre-decompression size limit;
- post-decompression size limit;
- parser/AST limits;
- nesting limit;
- fail closed.

### Parser/runtime DoS

Mitigation:

- max source size;
- max AST nodes;
- bounded validation;
- no recursive unbounded execution in Alpha;
- later limits for branches/recurrence.

### Cross-tab duplication

Mitigation:

- persisted lease;
- idempotency ledger;
- deterministic side-effect IDs.

### Embed message spoofing

Mitigation:

- strict `postMessage` schema;
- validate `event.origin`;
- validate source window;
- explicit protocol version later;
- never execute arbitrary host-supplied code.

### iframe abuse

Mitigation:

- use restrictive sandbox attributes compatible with required features;
- CSP;
- avoid top navigation privileges;
- explicit `allow` for only required browser capabilities.

## 3. Secrets

Rules:

1. secret values never appear in `.tickflow`;
2. secret values are never exported with a procedure;
3. normal APIs/UI do not read secret values back after storage;
4. Web Runtime cannot use protected secret interpolation;
5. Hosted/Desktop secrets are resolved through runtime bindings.

A future export can include secret **names**, never values.

## 4. Environment variables

Non-secret environment variables may be runtime bindings.

They are not ownership/security metadata.

A step resolves environment references when the step activates.

## 5. HTTP future threat model

Not in Alpha.

Future server-side HTTP must defend against:

- localhost;
- loopback;
- private networks;
- cloud metadata endpoints;
- DNS rebinding;
- redirect to private address;
- payload abuse;
- excessive requests.

Web HTTP is conditional and CORS-limited; it is not equivalent to Hosted HTTP.

## 6. Content sensitivity

### Public procedure

Must be treated as publicly recoverable/copyable content.

Not suitable for:

- credentials;
- confidential SOP;
- secret business data.

### Future private hosted procedure

May contain confidential business instructions, but credentials remain separate secret bindings.

### Health content

TickFlow may technically express personal reminders such as prescribed medication timing, but the product does not position Alpha as a medical system and does not claim regulated healthcare compliance.

## 7. Supply chain

Baseline:

- lockfile committed;
- automated dependency scanning;
- minimal dependency set;
- pinned CI actions where practical;
- GitHub OIDC for AWS deploy; no long-lived AWS deploy keys.


<!-- FILE: 10_c4-architecture.md -->

# C4 Architecture

## 1. System Context — Alpha

```mermaid
flowchart LR
    A[Author / Power User]
    C[Consumer]
    P[External Publisher Site]

    TF[TickFlow Web Application\nSPA/PWA + Web Runtime]
    FILE[.tickflow file]
    URL[Shared URL Fragment]

    A -->|write/run/save| TF
    C -->|open/run| TF
    TF -->|import/export| FILE
    TF -->|create/open| URL
    P -->|iframe embed| TF
    TF -->|postMessage execution events| P
```

Alpha has no application backend dependency for execution.

## 2. Container View — Alpha

```mermaid
flowchart TB
    USER[Browser]

    subgraph CDN[AWS Static Delivery]
      CF[CloudFront]
      S3[Private S3 Bucket]
      CF --> S3
    end

    subgraph WEB[Browser Application]
      UI[React UI]
      EDITOR[CodeMirror Editor]
      LANG[Language Package\nParser + Validator]
      COMP[Compiler / IR]
      CORE[Runtime Core]
      RWEB[Web Runtime Adapter]
      PERSIST[IndexedDB Persistence]
      COORD[BroadcastChannel + Tab Lease]
      EMBED[Embed Adapter]
      SW[PWA Service Worker]
    end

    USER --> CF
    CF --> UI

    UI --> EDITOR
    EDITOR --> LANG
    LANG --> COMP
    COMP --> CORE
    CORE --> RWEB
    RWEB --> PERSIST
    RWEB --> COORD
    UI --> EMBED
    SW --> UI
```

## 3. Target Evolution

```mermaid
flowchart LR
    DSL[TickFlow DSL]
    COMP[Compiler / IR]
    WEB[Web Runtime]
    HOST[Hosted Runtime]
    DESK[Desktop Runtime]
    REG[Registry]
    PUB[Publisher Embed Service]

    DSL --> COMP
    COMP --> WEB
    COMP --> HOST
    COMP --> DESK
    REG --> COMP
    PUB --> WEB
    PUB --> HOST
```

The key architectural commitment is **semantic portability**, not necessarily a single transport or persistence mechanism.

## 4. Modular monolith

Alpha is a modular monorepo, not microservices.

Suggested structure:

```text
apps/
  web/

packages/
  language/
  compiler/
  runtime-core/
  runtime-web/
  persistence-web/
  embed/
  ui/
```

Future cloud code may live in additional packages/apps without forcing the Alpha browser modules into distributed services.

## 5. Frontend stack

Baseline:

```text
TypeScript
React
Vite
CodeMirror 6
PWA/service worker tooling
IndexedDB abstraction
Vitest/Jest-style unit tests
Playwright for browser scenarios
```

Specific parser library remains an ADR implementation choice after technical spike.


<!-- FILE: 11_aws-alpha-topology.md -->

# AWS Alpha Topology

## 1. Baseline

```mermaid
flowchart TB
    DNS[DNS / Route 53 or external DNS]
    ACM[ACM Certificate\nus-east-1 for CloudFront]
    CF[CloudFront]
    S3[Private S3 Static Bucket]
    OAC[Origin Access Control]
    GH[GitHub Actions]
    OIDC[AWS OIDC Role]
    TF[Terraform State S3]

    DNS --> CF
    ACM --> CF
    CF --> OAC
    OAC --> S3
    GH --> OIDC
    OIDC --> S3
    OIDC --> CF
    GH --> TF
```

## 2. No VPS in Alpha

No application VPS is required.

No Lambda is required for core Alpha execution.

No Cognito is required.

No database is required.

## 3. Terraform

Terraform owns:

- S3 static bucket;
- CloudFront distribution;
- OAC;
- ACM certificate/domain bindings where applicable;
- cache/security headers policies;
- deployment IAM role;
- remote state/bootstrap after initial setup;
- later telemetry endpoint resources.

## 4. CI/CD

Preferred:

```text
GitHub Actions
  ↓ OIDC
AWS deploy role
  ↓
build
  ↓
S3 sync
  ↓
CloudFront invalidation if required
```

No long-lived AWS access key in GitHub secrets.

## 5. Security headers

Baseline:

- CSP;
- HSTS after domain is stable;
- X-Content-Type-Options;
- Referrer-Policy;
- Permissions-Policy as appropriate;
- frame policy designed intentionally because TickFlow must support embedding.

Do not use a blanket `X-Frame-Options: DENY` for the embed application.

## 6. Cost posture

Static S3 + CloudFront is expected to have negligible fixed cost at Alpha traffic.

Avoid Secrets Manager in Alpha because no backend secret-dependent capability exists yet.

## 7. Hosted evolution hypothesis

When validated:

```text
CloudFront/S3
+
API Gateway HTTP API
+
Lambda
+
DynamoDB
+
AWS scheduler primitive / event scheduling
```

This remains a hypothesis until Hosted Runtime Discovery.

Do not choose Step Functions solely because another project used it successfully.

The persisted state-machine semantics should drive the Hosted implementation choice.


<!-- FILE: 12_observability-and-product-telemetry.md -->

# Observability and Product Telemetry

## 1. Alpha runtime diagnostics

Client-side diagnostics should distinguish:

- parser error;
- validation error;
- persistence error;
- recovery/migration error;
- runtime failure;
- unsupported capability.

Development builds may expose structured diagnostic details.

Production UI shows user-actionable messages.

## 2. Product telemetry priority

Telemetry is **P1 immediately after core Alpha**, because market validation has the highest project priority.

Candidate events:

```text
app.opened
procedure.parsed
execution.started
execution.completed
execution.cancelled
share.created
shared_url.opened
embed.loaded
embed.execution_started
embed.execution_completed
```

Do not send:

- procedure source;
- secret values;
- user-authored content payloads by default;
- durable fingerprint IDs without a separate privacy decision.

## 3. CloudWatch Logs as initial sink

CloudWatch Logs is acceptable as a first telemetry sink.

However, the browser should **not write directly to CloudWatch Logs**, because CloudWatch APIs require AWS-authenticated/SigV4 access and browser AWS credentials would create an unnecessary security model.

Minimal P1 path:

```text
Browser
  ↓ HTTPS JSON event
API Gateway HTTP API or Lambda Function URL
  ↓
Lambda
  ↓ console structured JSON
CloudWatch Logs
```

The Lambda can perform:

- schema validation;
- payload size limit;
- rate limiting assistance;
- removal of unwanted fields;
- coarse abuse controls.

CloudWatch Logs Insights is enough for early manual analysis.

This architecture introduces the first Lambda but no database.

## 4. When CloudWatch stops being enough

Move telemetry to a dedicated store only when needed for:

- dashboards with stable dimensions;
- long retention;
- per-customer metering;
- billing-grade counts;
- high-volume analytics;
- cohort/funnel analysis.

Possible later sinks:

- DynamoDB for operational counters;
- S3/Athena for append-only analytics;
- CloudWatch Embedded Metric Format for metrics;
- external analytics platform.

## 5. Operational observability

Alpha AWS observability:

- CloudFront error rate;
- S3 origin errors;
- deployment failures;
- optional client error capture later.

Hosted Runtime later requires:

- execution state transition metrics;
- scheduler lag;
- failed wake-ups;
- retry count;
- API latency;
- DLQ/backlog if queues are introduced;
- billing/usage reconciliation.


<!-- FILE: 13_open-source-and-commercial-boundary.md -->

# Open Source and Commercial Boundary

## 1. Model

Open-core / hosted-platform.

Recommended license for open core:

```text
Apache License 2.0
```

Reasons:

- permissive adoption;
- explicit patent grant;
- friendly to tooling/ecosystem use;
- does not pretend to prohibit legitimate self-hosted local use.

## 2. Open source

Planned open components:

```text
DSL specification
parser
validator
AST types
IR types/implementation
compiler
runtime-core
Web Runtime
reference/local runner tooling
basic iframe embed
```

Important distinction:

The IR implementation can be visible in OSS while still being an **internal compatibility contract**. Public availability does not imply a promise that every IR version remains stable.

## 3. Proprietary

Keep closed:

```text
official hosted registry
Hosted/Cloud Runtime orchestration
identity/RBAC
private registry
commercial analytics
billing
publisher entitlement service
managed paid embed
business/enterprise features
```

A third party may build a local runner from OSS.

They do not receive the proprietary TickFlow Cloud implementation.

## 4. Why not “OSS but forbid self-hosting”

A license that exposes source while prohibiting normal self-hosted use is source-available, not conventional open source.

The cleaner moat is:

```text
open portable core
+
official cloud service
+
registry/corpus
+
managed embed
+
analytics
+
hosted execution
```

rather than legal ambiguity around running the open runtime.

## 5. Commercial embed target

Alpha iframe is free and autonomous.

Future managed embed:

```text
Publisher page
   ↓ public site/embed key
TickFlow API
   ↓ validate origin/domain + entitlement + quota
short-lived embed session
   ↓
TickFlow iframe
```

Public browser key is not a secret.

For stronger B2B integration:

```text
Publisher backend
   ↓ server secret
TickFlow API
   ↓
short-lived signed token
   ↓
browser/embed
```

Long-lived server secret never reaches the browser.

## 6. Browser confidentiality limitation

Any procedure definition required for client-side execution must be treated as inspectable by the end user.

Compiled IR may obscure source formatting but cannot create confidentiality.

Confidential business procedures require authenticated/private delivery and a controlled Hosted/Business architecture.


<!-- FILE: 14_adr-register.md -->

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


<!-- FILE: 15_delivery-entry-and-acceptance.md -->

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
