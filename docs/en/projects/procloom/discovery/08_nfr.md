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
