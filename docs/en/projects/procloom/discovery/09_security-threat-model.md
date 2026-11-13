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
