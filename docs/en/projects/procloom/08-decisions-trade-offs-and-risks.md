# Decisions, Trade-offs, and Risks

## Key decisions

### Text as the procedure

The artifact a person can copy is `.tickflow` source. The Alpha steps are `notify`, `wait`, and `confirm`. There is no visual builder in the tree. The product notes allow one later, as another way to arrive at the same model.

### The page executes

After the static files and the procedure have loaded, `packages/runtime-core` advances the execution. A hosted runtime that continues with no tab is a hypothesis in the register, and it is not a package here.

### Compile first, then freeze

Chevrotain 13.2.0 builds a CST that stays inside `packages/language`. The public path is an AST, `validate`, a normalized IR, and then a frozen snapshot. The choice of parser is recorded in ADR-007. The IR is an internal form. The portable contract remains the source.

### A wait is a timestamp

The IndexedDB database `tickflow-local` stores the execution after a committed transition. An active `wait` holds an absolute `target`. `setTimeout` wakes the page. Pause stores `remainingMs`, and resume writes a new target from that remainder.

### One tab can make the sound

A lease of 6 seconds and a ledger that covers audio only keep two visible tabs from both playing the tone. The notification text is history on the execution. BroadcastChannel `tickflow-local-v1` only hints the other tab to reread.

### Static files, optional counters

CloudFront and a private S3 bucket serve the shell. Telemetry is a client in the tree, switched off until an endpoint is configured, and it does not commit the execution.

## Architectural trade-offs

### 1. A text DSL instead of a visual builder

#### Context

Alpha had to fit in a file and in a URL fragment. The scope note places a visual builder outside Alpha and says that a later builder would be another surface for the same semantic model. The register has no separate ADR that compares a canvas with the text form. The rejected alternative below is an analytical inference.

#### Decision

The public procedure is `.tickflow` source. Authors type `notify`, `wait`, and `confirm`, with optional declarations and a small frontmatter. `apps/web` edits that text in CodeMirror.

#### Rejected alternative

A visual builder as the only way for Alpha to create a procedure. This is an analytical inference from the scope list. The register does not record it in an alternatives section.

#### Rationale

A single text form can be hashed into a fragment, saved as a file, and run through diff. The compiler has one front door. A canvas would still have needed a saved procedure, and Alpha had no second authoring path that had to be kept honest.

#### Trade-offs

- People who will not type a small language have no canvas in this tree.
- Parallel steps, `at`, and `every` would make the text harder. They are reserved and rejected, so the sequence stays flat.
- The grammar is part of the product surface. An accidental edit of the wording breaks shared links only when the parser rejects them. A transport version does not absorb a DSL change.

#### Compensating measures

- A bare number on `wait` means minutes. `10s` and `2m` write the unit in the source.
- Diagnostics carry stable codes and source ranges. The language reference lists them (from `TF-L001` through `TF-R003`).
- Share sends the source, so the recipient's parser accepts or rejects the text.

#### Reason to revisit

Authors abandon the editor in a live trial, or a second authoring tool needs its own saved form. Either one is a new decision. Canvas status: planned.

---

### 2. Browser execution first, with no required server runtime

#### Context

The ADR register marks ADR-002 as accepted: Alpha is a web runtime only. That row has no separate file. `AGENTS.md` says Alpha must not require a continuously running backend. The rejected alternative is an analytical inference.

#### Decision

Execution, pause, confirmation, and recovery happen in the open page. `packages/runtime-core` has no network client. Persistence is IndexedDB in the visitor's profile.

#### Rejected alternative

A required server that owns the clock and the confirmation, with the browser as a thin view. An analytical inference.

#### Rationale

The Alpha demonstration in the scope note is local: write, run, reload, pass the procedure on without server storage, and embed. A server runtime would have been a second product, with the accounts and the durability that the tree deliberately leaves out.

#### Trade-offs

- A closed tab does not continue the execution.
- The page cannot promise that a `notify` will be heard at an exact second. The wake-up is a browser timer.
- Two devices do not share one execution. They can share the source.

#### Compensating measures

- The due time is a `target` in epoch milliseconds on the branch, and it is not a timer id.
- Recovery advances the core in recovery mode and stops at `confirm`.
- An optional screen wake lock can keep a visible device from sleeping. It is off by default, the user chooses it, and it is released when the page is hidden.

#### Reason to revisit

A procedure that must continue with no document open. That revisit is the hosted-runtime hypothesis (ADR-032 is marked in the register only as proposed). Status: hypothesis.

---

### 3. A separate normalized IR, and Chevrotain for the parser

#### Context

ADR-006 is an accepted register row: the DSL is the public portable contract, and the IR is internal. ADR-007 is the only separate ADR, status Accepted, date 2026-10-08. It records the parser library. The IR alternative in this section is an analytical inference. The parser alternatives are the ones ADR-007 records. The public summary is [ADR-007](adr/adr-007-parser.md).

#### Decision

`packages/language` depends on Chevrotain 13.2.0 and on nothing else. The grammar rules are TypeScript on top of the Chevrotain lexer and parser. The CST stays closed. A separate transformation builds the AST. After that comes `validate`. `packages/compiler` emits a normalized IR and is the only entry point, `compile(source)`. The runtime freezes a snapshot. No other workspace package declares Chevrotain.

#### Rejected alternative

The parsers recorded in ADR-007: Lezer, Peggy, and a handwritten recursive-descent parser. For the IR, by inference: publish the IR as the file people share, or execute the AST with no normalized form.

#### Rationale

The ADR wants typed rules, token ranges, recoverable diagnostics, and a browser bundle that does not `eval` a generated parser. A closed IR lets the lowering change before a second runtime appears that would need a frozen binary contract. Shared links remain source that the recipient can read.

#### Trade-offs

- The parser set goes into the client bundle. A spike file records sizes and timings. Those figures are not an SLA, and I did not measure them again.
- The CST child maps are untyped. The language package has to narrow them before the public AST goes out.
- Callers that need a stable IR version have no such promise. `languageVersion` in the source is not accepted yet.

#### Compensating measures

- Public parse results use the AST and the diagnostic types that the language owns.
- The ADR forbids generating code at runtime from strings, and it forbids Node built-in modules on the browser parse path.
- The version pin is exact, in `packages/language/package.json`.

#### Reason to revisit

A pinned release fails a security check, the owner rejects the measured bundle, the editor needs incremental parsing, or a second runtime needs a frozen IR. ADR-007 already says that a second grammar, including Lezer for the editor, would be a new decision. E2 did not add an adapter for a second parser.

---

### 4. An immutable snapshot, IndexedDB, and absolute wait targets

#### Context

The register accepts ADR-008 (an immutable procedure snapshot), ADR-010 (IndexedDB as local storage), and ADR-013 (web-timer callbacks are not authoritative). None of these rows has a separate ADR file. What follows is a retrospective reading of `packages/runtime-core` and `packages/persistence-web`.

#### Decision

Creating an execution deep-copies and deep-freezes the compiled procedure and the resolved parameters. Later edits of the draft do not change that object. Commands return a new frozen execution. `packages/persistence-web` writes the `tickflow-local` database. An active wait stores `target`. While the status is `PAUSED` and the branch is waiting on time, `remainingMs` is the frozen remainder, and `target` does not drive the countdown. Resume computes a new target from the remainder, so time spent paused is not consumed as if the wait had kept running.

#### Rejected alternative

The persistence note rejects cookies: they are small, they travel over HTTP, and they are a poor fit for transactional writes. A mutable procedure object shared with the editor, `localStorage` or memory as the execution record, and `setTimeout(duration)` as the authority for the due time, are an inference. An ADR alternatives section does not record them.

#### Rationale

A reload and a second tab need one saved execution. A timer handle dies with the page. Freezing the snapshot keeps the steps and the resolved parameters the execution already started with. An absolute target lets a late wake-up compare `now` with a number, including after hours away.

#### Trade-offs

- Clearing site data deletes drafts and executions.
- A backward step of the clock is a rejected command, so a jumped clock does not silently rewrite history. That also means a bad `now` stops progress until a later call.
- Pause does not keep firing the original target. Someone who reads `target` during a pause and treats it as the due time will be wrong. What is true during a pause is the remainder.

#### Compensating measures

- The user can save a `.tickflow` file. That file is a portable copy of the procedure, and it is not a copy of the execution.
- Recovery loads the committed execution, compares the target with now, replays the non-human steps, and will not confirm.
- Saved records carry a schema version. The baseline says that an incompatible execution is shown and is not discarded in silence.

#### Reason to revisit

People need the same execution on two devices, or they need a wait to survive deleted site data. Both are outside IndexedDB. A store of hosted executions would be a different decision. Status: hypothesis.

---

### 5. A tab lease only for sound side effects

#### Context

ADR-011 and ADR-012 are accepted rows: BroadcastChannel coordinates the tabs, state stays in IndexedDB, and the latest active visible tab holds a short lease on side effects. The implemented lease applies to audio. The baseline examples say "for example, sound." I do not extend that to a lease around the on-screen history. The comparison is an analytical inference plus the code in `packages/persistence-web` and `packages/runtime-web`.

#### Decision

`LEASE_DURATION_MS` is 6,000. A change of owner happens in one metadata transaction. Each durable sound effect is claimed in the ledger, then handed to the Web Audio adapter. `DELIVERY_WINDOW_MS` is 2,000. BroadcastChannel `tickflow-local-v1` hints the other tabs to reread. Notification records live on the execution and are drawn in any tab that loads it. The Notification API is not used. A service worker does not post an OS notification.

#### Rejected alternative

Every visible tab plays the tone. Or the lease also suppresses the on-screen message, and only the leader shows the text. An analytical inference. An OS notification through a worker would be a third design, and there is no worker in the tree.

#### Rationale

Two tones for one step are worse than a missed tone. The text can still be true in every tab, because it is state and not a side effect. Six seconds is enough for a heartbeat (2 seconds) to refresh the lease, and short enough for a closed leader to lose the lease.

#### Trade-offs

- Delivery is at most one attempt. IndexedDB and the audio device do not commit together. A crash between them drops the tone.
- A tab the browser has muted can hold the lease and play into silence. The page has no reliable mute bit.
- Without BroadcastChannel, the other tabs learn about new state when they reread on their own. The hint is an optimization.
- A stuck leader that missed the 2-second window suppresses the tone. A late tab does not play that same intent.

#### Compensating measures

- A failed playback is not put on a queue.
- Recovery mode does not emit sound intents for steps it marks as missed.
- History is written as core notifications, with `missed` and both timestamps, so the UI can say how long ago without asking the audio adapter.

#### Reason to revisit

A second one-shot side effect, especially an OS notification, or a fight over the lease that the 6-second limit cannot settle. That would be a change to the ADR-012 implementation, and not an edit of the React view.

---

### 6. Static CloudFront and S3 delivery, with telemetry as an optional ingest path

#### Context

ADR-026 accepts CloudFront, a private S3 bucket, and ACM for Alpha. ADR-027 and ADR-028 accept Terraform and GitHub Actions that deploy through AWS OIDC, with no long-lived cloud key in the baseline. ADR-030 accepts a small telemetry path. There are no separate ADR files for these rows. On 2026-11-09 the public shell answered HTTP 200, `Last-Modified` 2026-10-18, and the metadata matched the stored origin `dcf8169`. Local `main` was `3f62d33`, three commits ahead. I did not audit the AWS account.

#### Decision

Alpha delivery is static files. After the load, the runtime is the browser. Telemetry code can post coarse events to an endpoint baked in at build time. An empty configuration sends nothing. The client is forbidden from entering the core, compiler, language, and persistence packages. The telemetry notes say that the ingest stack is implemented in the repository and is not deployed.

#### Rejected alternative

A server-rendered application that stores executions, or a telemetry call on the path that commits a transition. An analytical inference from the Alpha exclusions and from the telemetry design notes.

#### Rationale

The execution already has storage on the device. Static hosting matches the "no backend process" rule. Discovery expects a negligibly small fixed cost for CloudFront and S3 on Alpha traffic. Counters can appear later without uploading the procedure text. The shell I fetched shows that this delivery path was in use. It does not show that the CDN is serving the newer local commits.

#### Trade-offs

- The published shell can lag the tree. On the day of this reading, it did.
- A configured telemetry endpoint can be down, blocked, or wrong. The design says Start still works. I did not demonstrate that on a live endpoint.
- There is no SLA. Availability in the NFR note is "where possible."
- Embedding has to stay allowed. A hard ban on clickjacking would remove the embed, and the embed is one of the Alpha scenarios.

#### Compensating measures

- Deploy is described as OIDC to a role, then S3 and CloudFront. The workflow files are present. I did not review the live role.
- Security headers are part of the infrastructure notes, including a content security policy and HSTS as a switch. I am not copying the live policy into this case study.
- The documented telemetry object is `schemaVersion`, `event`, and `surface`. There is no source, no title, and no execution id.

#### Reason to revisit

Executions must continue without the visitor's browser, or telemetry must become evidence for billing or a counter of unique users. Either one requires a new decision. Hosted runtime remains a hypothesis. Identity and billing remain planned, and there is no code.

## Risks

- Execution with the tab closed: absent. Status: the limit is the architecture.
- An exact notification second: absent. The authority is the stored target, and the timer is a wake-up.
- Execution state across devices: absent. Share carries the source.
- Cleared site data: local runs disappear together with the origin's storage.
- Epic verification: the reports disagree with themselves enough that I will not call the suite green from memory. Status: not verified in this pass.
- License: there is no grant file. Status: hypothesis.

See also [architecture decision records](adr/index.md).
