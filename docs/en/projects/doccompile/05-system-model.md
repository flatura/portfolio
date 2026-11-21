# System Model

## System Boundary

Users edit Markdown, preview documents, and export PDFs in the browser. Document content is sent to the server when a user explicitly starts an AI transformation. Administrators manage configuration and prompt versions and monitor jobs.

```mermaid
flowchart TB
    user["User"] --> dc["DocCompile"]
    admin["Administrator"] --> dc
    dc -->|"Sign-in and tokens"| cognito["Amazon Cognito"]
    dc -->|"AI transformation"| llm["LLM provider"]
    dc <-->|"Checkout and webhooks"| paddle["Paddle"]
```

## Logical Model

| Concept | Purpose |
|---|---|
| User and role | Cognito identity and permissions for `USER`, `ADMIN`, and `SUPER_ADMIN`. |
| Transformation type and version | The type determines the document category. The version specifies the runtime configuration and prompt. The current implementation identifies the type by its template ID. |
| Transformation job | Links the user to a transformation version and tracks status and cost. A successful job produces Markdown output. |
| Credit account and ledger | User balance, credits granted, and credits spent. |
| Configuration and prompt versions | Runtime settings and version publishing and rollback without redeploying the application. |
| Audit event | Records administrative actions and transformations. |

## API and Job Lifecycle

The REST/JSON API accepts jobs and returns their status and results. It also exposes credit balances, ledger entries, and administrative settings.

The API returns `202 Accepted` when it accepts a job. The job waits for processing, runs, and ends in success or failure. The owner can access the result. Administrator access depends on permissions.

User-facing routes validate Cognito JWTs. Administrative routes also check roles. Paddle webhooks are verified by signature. LLM provider keys are stored on the server.

## Proposed Compiler / Harness Model

A Compiler was designed as a contract for one document type. It defines input and output requirements, a fact schema, rules for linking claims to the source, validation checks, and permitted corrections. A custom template can change the document structure within the contract.

The Harness was designed to execute these contracts. A single source could feed a set of consistent documents or a targeted update to an existing document. This model remained at the design stage.