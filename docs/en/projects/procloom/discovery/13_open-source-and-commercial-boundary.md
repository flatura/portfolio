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
