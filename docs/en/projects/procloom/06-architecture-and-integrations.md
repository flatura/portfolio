# Architecture and Integrations

## Architecture

Alpha is one static site and one browser. `apps/web` is the React 19 page, built with Vite 8. The editor is CodeMirror 6. The page depends on every workspace package in the figure. `packages/runtime-core` does not depend on React. `tests/architecture/boundaries.test.ts` has a synthetic case that flags a React import placed in that package. The scan of the real tree expects no such import. I did not run the test for this case study.

Delivery arrows run from the browser through CloudFront to the private bucket and into the page. Arrows inside the page are package dependencies.

```mermaid
flowchart TB
  user[Browser]
  subgraph cdn [Static delivery]
    cf[CloudFront]
    s3[Private S3 bucket]
  end
  subgraph page [Browser application]
    ui[React UI in apps/web]
    editor[CodeMirror editor]
    lang[packages/language]
    comp[packages/compiler]
    core[packages/runtime-core]
    rweb[packages/runtime-web]
    persist[packages/persistence-web]
    embed[packages/embed]
  end
  user --> cf
  cf --> s3
  cf --> ui
  ui --> editor
  ui --> lang
  ui --> comp
  ui --> core
  ui --> rweb
  ui --> persist
  ui --> embed
  comp --> lang
  core --> comp
  core --> lang
  persist --> core
  rweb --> core
  rweb --> persist
```

`packages/runtime-web` and `packages/persistence-web` also depend on `packages/compiler` and `packages/language`. There is no application server on the execution path. Terraform in `infra/production` describes the private bucket, the CloudFront distribution, ACM, Route 53, and the deploy role. The same module has an optional telemetry stack, off unless `enable_telemetry` is set: one Lambda, one HTTP API, and a CloudWatch log group. Workflow files exist at `.github/workflows/ci.yml`, `deploy-production.yml`, and `infra.yml`. I did not apply Terraform and I did not run those workflows while writing this.

## Integration flows

### Local persistence and recovery

On load, the web runtime lists non-dismissed executions in `tickflow-local` and checks each record's schema version. A record this version cannot read is preserved and left unadvanced. For a readable record it asks `packages/runtime-core` to advance in recovery mode. Each advance is one transition. `packages/runtime-web` reads the committed execution before the step and writes the new execution back before the next step. Missed `notify` steps show up in history with `missed` set. A `confirm` that was never answered is still waiting.

`setTimeout` is the wake-up for a live page. A running wait is due at the stored target. A hidden document advances in recovery mode. An observation gap strictly greater than 5,000 ms (`RECOVERY_OBSERVATION_GAP_MS`) also selects recovery, so those `notify` steps are recorded as missed and do not play a tone.

### Cross-tab sound

Tabs in one profile share the database. They do not share a tone.

A lease lasts 6,000 ms (`LEASE_DURATION_MS`). Eligible tabs are visible, with a heartbeat not older than that lease and not stamped in the future. Visible tabs refresh the heartbeat every 2,000 ms. Activity writes are throttled to one a second. Ranking uses the latest interaction, then tab id. The grant happens inside one IndexedDB transaction on the `metadata` store, so two tabs do not both observe an empty lease and both win.

Audio is claimed in the `ledger` store before Web Audio runs. The delivery window is 2,000 ms from commit. The claim checks the lease, the fence, and that the execution is still `RUNNING`. Only then does the adapter play a short local tone. There is no audio file and no Notification API. If the tab loses the lease during setup, the tone is cancelled. A crash after the claim and before the tone can drop the sound. The notification history is still core state.

BroadcastChannel `tickflow-local-v1` carries a hint to reread. It is not a second copy of the execution. If the channel cannot be constructed, the page keeps reconciling from IndexedDB and reports that the hint path is local.

### Share and embed

The share panel writes a fragment or downloads a `.tickflow` file. Opening a fragment decodes, compiles, and offers the source as a candidate. It does not start an execution by itself. File export uses the same source rules.

Embed is an iframe of the same application plus `postMessage`. The parent sends a connect message. The frame answers with readiness, size, and runtime events. The protocol module itself does not touch the DOM. A publisher cannot turn on telemetry or the screen wake lock by message. The wake lock stays off until the user opts in and gestures in that view. It is released when the document hides, the execution pauses, the execution ends, the user opts out, or the view unmounts. A denial shows that the screen may sleep. It does not stop the execution.

### Telemetry

The telemetry client lives beside the page, not inside `packages/runtime-core`, the compiler, the language package, or persistence. An empty endpoint disables it. A configured endpoint is an HTTPS URL ending in `/events`, with no credentials in the URL. I am not copying a live host into this page. The documented event body is a fixed object: schema version, event name, and `app` or `embed`. The notes list ten event names and forbid procedure source, titles, and execution ids. The same notes say the stack has not been provisioned in live AWS. Status: Partial, and off unless a build opts in.

## Recovery and cross-tab sequence

```mermaid
sequenceDiagram
  participant TabA
  participant Core as runtime-core
  participant IDB as IndexedDB tickflow-local
  participant BC as BroadcastChannel tickflow-local-v1
  participant TabB
  loop recovery advance
    TabA->>IDB: read committed execution
    TabA->>Core: advance in recovery mode
    Core-->>TabA: next state and missed history
    TabA->>IDB: commit this step
  end
  Note over TabA,Core: stop at confirm, pause, blocked activation, a future wait, or a terminal status
  BC-->>TabB: hint to reread
  TabB->>IDB: read execution and history
  Note over TabA,IDB: a live tone is a later path: claim the 6s lease and a ledger row, then Web Audio. Recovery does not replay the tone.
```

## Target diagram

The next figure is a hypothesis from the product notes. It is not a container in the Alpha tree. Registry, hosted runtime, desktop runtime, and a managed publisher service have no implementation here.

```mermaid
flowchart LR
  source[tickflow source]
  web[Web runtime in the browser]
  hosted[Hosted runtime hypothesis]
  desk[Desktop runtime hypothesis]
  registry[Registry hypothesis]
  managed[Managed publisher embed hypothesis]

  source --> web
  source --> hosted
  source --> desk
  registry -.-> source
  managed -.-> web
```
