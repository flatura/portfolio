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
