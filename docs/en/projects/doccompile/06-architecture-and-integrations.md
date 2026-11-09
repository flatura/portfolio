# Architecture and integrations

## Current architecture

The implemented system is a client-side SPA with a serverless AWS backend for authentication, billing, system-behavior configuration, and AI jobs.

```text
Browser SPA
    -> CloudFront
    -> private S3 origin (OAC)

Authenticated / server-side operations:
Browser
    -> API Gateway
    -> Lambda
    -> DynamoDB / SQS / external services
```

Large document bodies are not the default backend payload. Local rendering, Mermaid, themes, assets, and PDF operations run in the user's browser. Content is sent to the server when the user explicitly starts an AI transformation.

AI processing uses an asynchronous job model around a server-side worker and an external LLM provider. The queue and the WebSocket result path are in the deployed Terraform. Step Functions are not.

Container diagram:

```mermaid
    C4Container
    title DocCompile container diagram

    Person(user, "User")
    Person(admin, "Administrator")

    System_Boundary(sys, "DocCompile") {
      Container(spa, "SPA", "Browser", "Local Markdown, Mermaid, PDF, compilation UI")
      Container(cdn, "CloudFront", "CDN", "TLS, cache, OAC to the private origin")
      Container(static, "Frontend origin", "S3", "Static assets of the client SPA")
      Container(api, "API", "API Gateway + Lambda", "Jobs, credits, admin, billing hooks")
      ContainerDb(db, "State", "DynamoDB", "Jobs, credits, config, prompts")
    }

    Boundary(ext, "External", "") {
      Container_Ext(cognito, "Cognito", "Authentication")
      Container_Ext(llm, "LLM provider", "Generation API")
      Container_Ext(paddle, "Paddle", "Payments")
    }

    Rel(user, spa, "Uses locally")
    Rel(admin, spa, "Administrative control plane")
    Rel(spa, cdn, "Loads the UI", "HTTPS")
    Rel(cdn, static, "Origin", "OAC")
    Rel(spa, cognito, "Sign-in")
    Rel(spa, api, "Authenticated calls", "HTTPS JWT")
    Rel(api, db, "Reads/writes")
    Rel(api, llm, "Transformation jobs")
    Rel(api, paddle, "Webhooks / checkout")
```

The diagram above omits SQS, the WebSocket API, and the worker Lambda so the main trust boundaries stay readable. Those resources are in `infra/ai.tf` and `infra/lambda.tf`.

```mermaid
architecture-beta
    service front(aws:cloudfront)[CloudFront]
    service static(aws:simple-storage-service)[Private S3 origin]
    service api(aws:api-gateway)[API Gateway]
    service lambda(aws:lambda)[Lambda]
    service dynamo(aws:dynamodb)[DynamoDB]
    service cognito(aws:cognito)[Cognito]
    service browser(logos:chrome)[Browser]
    service llm(logos:openai)[LLM provider]
    service paddle(logos:webhooks)[Paddle]

    browser:T --> B:front
    front:T --> B:static
    browser:R --> L:cognito
    browser:B --> T:api
    api:R --> L:lambda
    lambda:R --> L:dynamo
    lambda:B --> T:llm
    lambda:T --> B:paddle
```

Infrastructure is managed by Terraform. Deploys go through GitHub Actions with OIDC. See [ADR-003](decisions/ADR-003-serverless.md), [ADR-004](decisions/ADR-004-aws.md), and [ADR-005](decisions/ADR-005-terraform.md).

### Integration flows

**Local publishing.** The browser loads the SPA from CloudFront, renders Markdown / Mermaid locally, and exports PDF locally. There is no document upload. Anonymous telemetry and remote images are the exceptions recorded in [ADR-002](decisions/ADR-002-client-side-rendering.md).

**Authenticated compilation.** The user signs in through Cognito, submits a transformation job through API Gateway, spends credits, and receives the result when the worker finishes. The LLM provider is an implementation detail behind that job.

**Billing.** Checkout and the purchase of a subscription or credits go through Paddle. The backend trusts checked webhooks, not the browser, for paid entitlements. A live production charge was not confirmed in this review.

**Administration.** Elevated roles change runtime configuration and prompt versions, inspect transformation history, and roll back a published prompt configuration.

## Explored next architecture — not implemented

A universal Transformation Harness was designed as the next architectural step. It was not supposed to contain hardcoded branches such as `if Resume` / `if ADR` / `if Requirements`. It would execute the contract supplied by a Compiler.

```text
Source -> Suitability -> Fact / Evidence Extraction -> Generation -> Deterministic Validation -> Semantic Checking -> Repair -> Final Validation -> Artifact Contract
```

Orchestration direction:

```text
API -> Step Functions -> Generic Stages / Workers -> External LLM Provider
```

```mermaid
flowchart TB
    api[API]
    sfn[Step Functions]
    suit[Suitability]
    gen[Generate]
    val[Deterministic validate]
    sem[Semantic check]
    repair[Bounded repair]
    fin[Finalize]
    llm[LLM provider]
    art[Artifact]

    api --> sfn
    sfn --> suit
    suit --> gen
    gen --> val
    val --> sem
    sem --> repair
    repair --> fin
    gen --> llm
    sem --> llm
    repair --> llm
    fin --> art
```

Target Harness capabilities: stage execution, model invocation, deterministic validators, semantic validators, structured violation reports, bounded repair loops, retry policies, provenance, token and cost accounting, execution tracing, and safe cancellation bounds.

Invariant: adding a new Compiler should not require a change to the Harness orchestration core.

The code at `c67b4a7` does not implement this graph. Jobs run as API → SQS → one Lambda worker, with a separate prompt per template. `completionHarness.ts` only decides the outcome of one generation turn. See [ADR-009](decisions/ADR-009-harness.md).

### Future compute split

| Compute | When |
|---|---|
| Lambda | Light / serverless stages |
| ECS Fargate | Heavy bounded workers (for example Chromium / deterministic publishing), when Lambda limits are not enough |
| EC2 / GPU | Only if self-hosted inference or a sustained load later justifies it |

Principle: serverless orchestration first; specialized compute only when the load justifies it. EC2 and containers are not in the current architecture described by Terraform.

## Architectural stop

Step Functions, the generic Harness, the Evidence Model, and specialized compute were not left unimplemented because of a technical blocker. After the competitive check they stopped being a rational next investment.

The boundary:

```text
implemented architecture
-> working SaaS contour
-> next architecture designed
-> product value not validated
-> do not implement the next layer
```

The record is [PDR-001](decisions/PDR-001-product-freeze.md).
