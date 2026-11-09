# System model

## Domain model

The implemented domain is a local-first Markdown editor plus a serverless contour for authentication and AI transformations. Future Compiler / Harness concepts are listed separately and are not part of the current data model.

### Implemented concepts

| Concept | Meaning |
|---|---|
| User | Authenticated identity from Cognito |
| Role | USER, ADMIN, SUPER_ADMIN. Stored on the DynamoDB profile, not in the Cognito token |
| Compiler | Named transformation type (historically "Template") for an artifact class |
| Compiler version | Runnable revision of a Compiler / prompt configuration |
| Output template | Presentation structure of the artifact; currently less separated from Compiler logic than in the target model |
| Compile run / transformation job | Asynchronous server-side AI job with status, cost, and result handling |
| Artifact | Generated Markdown / document result of a transformation |
| Credit account | User balance for compute-heavy operations |
| Credit ledger entry | Attributable debit or credit of usage |
| Runtime configuration | Server-side settings that can change without a deploy |
| Prompt definition / prompt version | Versioned AI behavior with publish / rollback |
| Audit event | Trace of sensitive administrative actions and transformations |

Exact table names and attributes are omitted from the public pack.

### Concepts explored for the next architecture and not implemented

These must not be read as implemented entities:

| Concept | Meaning |
|---|---|
| Artifact Contract | An objective definition of success for a Compiler: parse, schema, evidence, layout constraints |
| Fact | A canonical extracted claim with a status (asserted / uncertain / conflicting / unknown) |
| Evidence | A provenance pointer from a Fact back to the source material |
| Situation | Orchestration of several Compilers around one user goal |
| Artifact pack | A set of related artifacts that must stay consistent |
| Patch Compile | A brownfield update of an existing artifact instead of full regeneration |

## Context diagram

```mermaid
    C4Context
    title DocCompile system context

    Person(author, "User")
    Person(admin, "Administrator")

    System(dc, "DocCompile", "Local-first Markdown editor and AI transformation service")

    System_Ext(llm, "LLM provider", "Replaceable generation API")
    System_Ext(paddle, "Paddle", "Merchant-of-record billing")
    System_Ext(idp, "Amazon Cognito", "Identity")

    Rel(author, dc, "Renders locally; requests compilation")
    Rel(admin, dc, "Config, prompts, observability")
    Rel(dc, idp, "Authenticates")
    Rel(dc, llm, "Transformation jobs")
    Rel(dc, paddle, "Checkout and webhooks")
```

## Data model

### High-level implemented model

```mermaid
erDiagram
    USER ||--o{ CREDIT_ACCOUNT : holds
    USER ||--o{ TRANSFORMATION_JOB : requests
    USER ||--o{ AUDIT_EVENT : generates

    CREDIT_ACCOUNT ||--o{ CREDIT_LEDGER_ENTRY : records

    COMPILER ||--o{ COMPILER_VERSION : versions
    COMPILER_VERSION ||--o{ PROMPT_VERSION : uses
    COMPILER_VERSION ||--o{ TRANSFORMATION_JOB : executes

    RUNTIME_CONFIG ||--o{ PROMPT_VERSION : publishes

    TRANSFORMATION_JOB ||--o| ARTIFACT : produces
    TRANSFORMATION_JOB }o--|| CREDIT_LEDGER_ENTRY : meters

    USER {
        string id PK
        string role
    }

    COMPILER {
        string id PK
        string name
        string publication_state
    }

    COMPILER_VERSION {
        string id PK
        string compiler_id FK
        string status
    }

    PROMPT_VERSION {
        string id PK
        string body
        string published
    }

    TRANSFORMATION_JOB {
        string id PK
        string user_id FK
        string compiler_version_id FK
        string status
        string cost_units
    }

    ARTIFACT {
        string id PK
        string job_id FK
        string format
    }

    CREDIT_ACCOUNT {
        string id PK
        string user_id FK
        int balance
    }

    CREDIT_LEDGER_ENTRY {
        string id PK
        string account_id FK
        int delta
        string reason
    }

    RUNTIME_CONFIG {
        string id PK
        string key
        string value
    }

    AUDIT_EVENT {
        string id PK
        string actor_id FK
        string action
    }
```

## Core modeling idea

The center of gravity of the implementation is the **transformation job**: an explicit, metered, asynchronous compilation request. Local documents are not the system's source of truth in the cloud. They stay with the user until a job is requested.

The explored next center of gravity is the **Compiler contract**: an input contract, a fact schema, an artifact contract, validators, repair strategies, and quality metrics. Adding a Compiler was not supposed to require a change to Harness orchestration. That Harness was not built. See [ADR-009](decisions/ADR-009-harness.md).

## Compiler concept

A Compiler is the transformation contract for a specific class of professional artifact:

Compiler

- Input Contract
- Fact Schema
- Artifact Contract
- Evidence / Grounding Rules
- Output Template
- Validators
- Repair Strategies
- Presentation Constraints
- Quality Metrics

Architectural principle, explored and not implemented: Artifact Contract = Compiler Invariants + Output Template + User Options + Organization Rules.

Examples of current or planned Compilers: ADR; Requirements Specification; Resume / CV; System Design; API Contract; Meeting Summary; Proposal; Executive Summary. The code-owned public templates at `c67b4a7` are ADR, requirements, system design, and CV. The others in that list are not implemented transformations.

A user template may change the artifact structure. It must not weaken the Compiler guarantees. That rule is a target. The current templates are code-owned.

## API contracts

Endpoint names in the public pack are illustrative. The backend provides a REST/JSON API for SaaS operations closed by authentication. Local rendering does not go through this API.

Capability groups:

* authentication through Cognito;
* submit / status / result of a transformation job;
* credit balance and the transaction journal;
* administrative runtime configuration and prompt versions;
* billing webhooks from Paddle.

Security layers:

* a Cognito JWT on authenticated routes;
* role checks for ADMIN / SUPER_ADMIN operations, read again from DynamoDB;
* LLM provider secrets and keys stay on the server;
* webhook routes check Paddle signatures;
* job results are available to the owner and, within administrative observability, to an administrator.

### Transformation job lifecycle (implemented direction)

Submit → Scheduled / Processing → Success | Failure → Result available to the owner

Status names in code may differ. The invariant: a job is attributable, metered, and inspectable.

### Error-handling pattern

Typical client and server statuses:

- 200 OK — successful read
- 202 Accepted — job accepted
- 400 Bad Request — invalid input
- 401 Unauthorized — identity missing or invalid
- 403 Forbidden — authenticated, but not allowed
- 404 Not Found — resource missing or not visible
- 409 Conflict — state conflict
- 429 Too Many Requests — rate or credit limit
