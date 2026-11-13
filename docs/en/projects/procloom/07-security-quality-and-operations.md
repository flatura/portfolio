# Security, Quality, and Operations

## Security and access model

Alpha has no accounts. Anyone who can open the page can run a procedure in their own browser profile. Anyone who can read a shared source can read the procedure. The browser that executes it has to hold that source.

### Untrusted source

Procedure text is data. The language path has no `eval` and no `new Function`. The parser spike recorded that the Chevrotain bundle used by the language package could be built for the browser without generating code from strings. I did not repeat that probe. Reserved syntax covers `secret`, `http`, and the other future words. The parser rejects them. There is no shell step and no raw HTML step. The page is expected to render messages as text. That expectation sits on React's default escaping plus the absence of an HTML primitive. I did not run an XSS pass for this write-up.

A string in the source can still contain a password a person typed. The share notes say there is no scanner that detects that. The format's rule is a user obligation: do not put secrets in the procedure. Status: the tree does not enforce it.

### Sharing and embed

Fragment decoding is bounded before decompression: length, then a single gzip member, then the source cap. Trailing garbage and a second gzip member fail closed. An unknown transport version is rejected.

Embed messages are version 1 only. Extra keys, unknown types, and overlong ids fail closed, and the sender gets no effect. Inbound host commands are presentation only: `open`, `close`, and `openFullProcedure`. They do not confirm a step. This is the closed set in `packages/embed`, not a penetration test.

The response-headers policy in `infra/production/cdn.tf` sends a content security policy, `nosniff`, `no-referrer`, and a Permissions-Policy that denies camera, microphone, geolocation, and payment. With telemetry off, `connect-src` is `'none'`. Enabling telemetry replaces that one directive with the generated API origin. `script-src` is `'self'`. `style-src` allows `'self'` and `'unsafe-inline'` for the editor. `frame-ancestors` is `https:`. There is no `X-Frame-Options` header. HSTS stays off unless `enable_hsts` is set. The enabled value is `max-age=31536000`, without `includeSubDomains` and without `preload`. I am not copying a live response into this page. The execution does not call an API to commit a step.

### Telemetry and identity

Telemetry, when built with an endpoint, posts coarse event names. The documented body has no execution id and no source. It is not authentication. There is no identity provider in the tree.

## Non-functional requirements

- Security. The boundary is the browser profile, the source caps, and procedure text staying data.
- Reliability. An acknowledged transition survives when that IndexedDB commit succeeded. Recovery writes each caught-up step the same way. A closed tab, a crashed renderer, or cleared site data ends or deletes the local execution. There is no formal SLA. The NFR note calls Alpha availability best effort.
- Maintainability. Behavior is split across the workspaces listed in the overview. `packages/runtime-core` stays free of React. The IR is internal, so the copyable artifact stays `.tickflow`.
- Performance. The language reference states the source, AST, and diagnostic caps. Embed verification notes in the tree record old lab timings and then argue about which of those timings were allowed to fail a gate. Status: Not verified here. I am not promoting those numbers to a budget I measured.
- Operability. The operating surface is a static distribution plus the user's browser storage. Optional telemetry is a log ingest path. `enable_telemetry` defaults to false, the client stays off without an endpoint, and the telemetry readme says live AWS was not provisioned.

## Failure modes

- **Tab closed.** Impact: the execution stops until a later load. Mitigation: stored targets and a recovery pass on that load. A service worker is not present to change this.
- **Document hidden or JavaScript suspended.** Impact: automatic advancement uses recovery delivery. A hidden document does this on the next pass. An observation gap strictly greater than 5,000 ms does it on the next automatic pass, including a visible page whose timer was frozen. Mitigation: missed `notify` history, no replayed tone, and a `confirm` that is still waiting.
- **Clock earlier than `lastObservedAt`.** Impact: the command is rejected, and a countdown projection is rejected. Mitigation: the core returns a clock-regression diagnostic and leaves the execution unchanged.
- **Missing `env` value.** Impact: the execution becomes `RECOVERY_REQUIRED` and the branch `BLOCKED`, with no partial step effect. Mitigation: an explicit `retry` after a value is supplied.
- **Two tabs, one tone.** Impact: the tab without the lease stays quiet. Mitigation: 6 second lease, ledger claim, history still visible after a reread.
- **Muted tab or denied audio.** Impact: silence. Mitigation: the message remains in notification history. The browser does not give the page a dependable mute flag. Status: best effort, stated in the audio adapter.
- **Claim, then crash, then no tone.** Impact: a sound is skipped. Mitigation: the claim is not replayed. History does not depend on the tone.
- **Site data cleared.** Impact: drafts and executions in `tickflow-local` go away. Mitigation: a `.tickflow` file the user saved.
- **Incompatible stored record.** Impact: that execution cannot be resumed by this version. The page says the record was preserved, and this version does not rewrite it. Status: the message is in the tree. I did not run a migration.
- **Published shell behind the local tree.** Impact: `procloom.app` can lack commits that exist only on the machine I read. Observed on 2026-11-09: shell metadata matched `dcf8169`, local head was `3f62d33`.
- **Telemetry endpoint down.** Impact: lost counts. The design says execution still commits. Status: Partial. I did not watch a failed post.

## Sizing and cost notes

The load that exists in Alpha is the visitor's browser: source size, number of local executions, and how often the page wakes. The NFR note names 100 active local executions as an initial figure. I did not load-test that figure.

The cost on the published path is static hosting. Discovery expects negligible fixed cost for CloudFront and S3 at Alpha traffic. I am not quoting an invoice. The optional telemetry module can add a Lambda, an HTTP API, and log retention when `enable_telemetry` is on. A hosted registry and stored cloud executions are not in this tree. The first paid idea in the scope note is a managed publisher embed. Status: Hypothesis. No price is attached.
