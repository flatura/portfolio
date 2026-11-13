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
