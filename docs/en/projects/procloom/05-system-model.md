# System Model

## Domain model

### Procedure

A **procedure** is one `.tickflow` document. The title is the `@procedure` string. The body is a single sequence. Alpha steps are `notify`, `wait`, and `confirm`. Declarations, when present, come before the first step and share one name space: `const`, `parameter`, `variable`, and `env`. Types are `string`, `number`, `boolean`, and `duration`.

Constants are folded at compile time and left out of the runtime IR. A parameter default and a variable initializer are compile-time literals on the declaration. A step that names a parameter, a variable, or `env` keeps that binding, so the default is not copied into the step. Frontmatter may carry `id`, `version`, `author`, and `description`. Empty frontmatter is valid. `languageVersion` is rejected until a compatibility boundary needs it.

### Execution

An **execution** is one stored attempt at a frozen snapshot, from creation through a terminal status. It has an id, a status, a timezone fixed at creation, and one Alpha branch (`root`). The snapshot holds the compiled procedure and the parameter values resolved at creation. Variable values live on the execution, next to the snapshot.

The branch points at an instruction index. While a step is active it stores the resolved message or duration. A `wait` also stores temporal state. In this tree that state has one kind, `DELAY`: an absolute `target` in epoch milliseconds, plus `remainingMs` only while the execution is paused.

`notify` does not park the branch. It appends a notification record and the execution continues. The record keeps the message, whether sound was requested, the logical time, the time it was observed, and a `missed` flag. `wait` parks the branch in `WAITING_TIME`. `confirm` parks it in `WAITING_USER`.

### Commands

`packages/runtime-core` applies one command at a time: `start`, `advance`, `confirm`, `pause`, `resume`, `cancel`, `retry`. `advance` takes a delivery mode. `live` may produce a sound intent. `recovery` records missed history and does not replay those intents. `confirm` carries the execution, branch, and step id. `retry` is only for a blocked activation (`RECOVERY_REQUIRED` with branch `BLOCKED`), which is how a missing or invalid `env` binding stops the step. Cancel is valid from any status that is not already terminal.

## Data model

### High-level data model

```mermaid
flowchart TD
  source[tickflow source]
  ir[Normalized IR]
  snap[Frozen snapshot]
  exec[Execution]
  branch[Root branch]
  notes[Notification history]
  idb[IndexedDB tickflow-local]

  source --> ir
  ir --> snap
  snap --> exec
  exec --> branch
  exec --> notes
  exec --> idb
```

IndexedDB database `tickflow-local` has four stores: `drafts`, `executions`, `ledger`, and `metadata`. The `executions` store holds those records. The ledger is the audio claim record. Metadata holds tab activity and the singleton lease. A draft is local source, not an execution.

### Key model idea

The durable object is the execution, not the editor buffer. The snapshot is deep-copied and deep-frozen when the execution is created. The caller's own objects are left unfrozen. After that, transitions replace the execution with a new frozen value. A transition is durable when the IndexedDB commit succeeds.

Time follows the same split. The page may call `setTimeout` to wake. A running wait is due when `now` reaches `target`. While the execution is `PAUSED`, `remainingMs` is the frozen remainder and the wait is not due. Resume sets the next target to `now` plus that remainder. Projection of the countdown does not advance the execution. A `now` earlier than `lastObservedAt` is rejected for a command and for that projection.

The model in the baseline also names wall-clock and recurrence kinds, parallel branches, and a join. Those types are not representable on `TemporalState` in `packages/runtime-core`. Alpha has one branch.

## Compilation pipeline

```mermaid
flowchart TD
  source[tickflow source]
  lex[Chevrotain lexer and parser]
  cst[Private CST]
  ast[AST]
  validate[validate]
  ir[Normalized IR]
  snap[Frozen execution snapshot]

  source --> lex
  lex --> cst
  cst --> ast
  ast --> validate
  validate --> ir
  ir --> snap
```

`parse` in `packages/language` returns an AST or diagnostics. The CST does not leave the package. `validate` is a separate pass. `compile` in `packages/compiler` is the executable entry: parse, validation, lowering, capability inference. There is no public "compile this AST" entry. An earlier failure stops the pipeline.

The steak fixture lowers `wait 2` to a duration of 120000 milliseconds. That is the check I am using for "two minutes". I did not execute the fixture in a browser for this page.

Capability inference reads the compiled steps. `notify` with `sound` asks for audio. Start records the assessment. An `UNSUPPORTED` result rejects Start. Missing audio is degraded: Start continues, the diagnostic reads `Capability "audio" is unavailable; execution proceeds without it.`, and no audio effect is produced.

## Execution and branch states

```mermaid
stateDiagram-v2
  [*] --> CREATED
  CREATED --> RUNNING: start
  RUNNING --> PAUSED: pause
  PAUSED --> RUNNING: resume
  RUNNING --> RECOVERY_REQUIRED: blocked activation
  RECOVERY_REQUIRED --> RUNNING: retry
  RUNNING --> COMPLETED: steps finished
  RUNNING --> FAILED: wait target overflow
  PAUSED --> FAILED: resume overflow
  RECOVERY_REQUIRED --> FAILED: retry overflow
  CREATED --> CANCELLED: cancel
  RUNNING --> CANCELLED: cancel
  PAUSED --> CANCELLED: cancel
  RECOVERY_REQUIRED --> CANCELLED: cancel
```

`FAILED` is the terminal status for an unrecovered runtime failure. A wait target that cannot be added safely fails the execution on activation, on resume of a paused wait, or on retry of a blocked wait. `COMPLETED` is the end of the step list. Cancel from a completed or failed execution is rejected. Cancel of an execution that is already `CANCELLED` leaves it unchanged.

```mermaid
stateDiagram-v2
  [*] --> READY
  READY --> WAITING_TIME: wait
  WAITING_TIME --> READY: target reached
  READY --> WAITING_USER: confirm
  WAITING_USER --> READY: explicit confirm
  READY --> BLOCKED: missing or invalid env
  READY --> FAILED: wait target overflow
  READY --> COMPLETED: no steps left
  READY --> CANCELLED: cancel
  WAITING_TIME --> FAILED: resume overflow
  WAITING_TIME --> CANCELLED: cancel
  WAITING_USER --> CANCELLED: cancel
  BLOCKED --> READY: retry notify
  BLOCKED --> WAITING_TIME: retry wait
  BLOCKED --> WAITING_USER: retry confirm
  BLOCKED --> FAILED: retry overflow
  BLOCKED --> CANCELLED: cancel
```

`notify` is not a parked state. `RUNNING` on the branch exists in the type and is not where a `wait` or a `confirm` sits. `BLOCKED` is the branch half of a blocked activation. The execution status beside it is `RECOVERY_REQUIRED`. `retry` activates that same step. A `notify` finishes on `READY`, a `wait` parks in `WAITING_TIME`, and a `confirm` parks in `WAITING_USER`. A still-missing or invalid `env` leaves the branch `BLOCKED`.

## Browser contracts

These are in-page contracts. Alpha has no procedure REST API.

### Compile and start

The page compiles source in the client. Start creates an execution in `CREATED` and commits that record, then a `start` command moves it to `RUNNING` when capability admission allows it. The timezone is an IANA name checked with `Intl` at creation. The browser runtime stores the browser zone from that moment. Later travel does not replace it.

### Advance, pause, confirm

The web runtime calls `advance` when a wait is due or when a non-blocking step should run. Pause and resume are execution-level. Confirm is step-level and is not implied by time. Recovery calls the same core with `mode: recovery`, one step at a time, and stops on a future wait, a confirmation, a blocked branch, a pause, or a terminal status. The web runtime commits each of those steps before it asks for the next one.

### Share transport

The fragment shape is `#tickflow=v1.` plus unpadded base64url of one gzip member. The member decompresses to canonical LF source. `v1` versions the envelope, not the DSL and not the IndexedDB schema. A fragment that does not claim the key is ignored. A wrong version is rejected. Limits are in `apps/web` (`MAX_FRAGMENT_CHARS` 16384, `MAX_COMPRESSED_BYTES` 12288, `MAX_SOURCE_BYTES` 100000).

### Embed messages

`packages/embed` defines protocol version 1 with no negotiation. Inbound messages are a closed set of keys. An invalid message gets no runtime effect. Outbound runtime events include `execution.started`, `step.started`, `step.completed`, `execution.completed`, `execution.failed`, `execution.paused`, `execution.resumed`, and `execution.cancelled`. `ready` means the procedure view initialized. It does not mean storage was admitted or that Start succeeded.
