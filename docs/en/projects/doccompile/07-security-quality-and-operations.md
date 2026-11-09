# Security, quality, and operations

## Security and access model

### Authentication

Authenticated SaaS operations use Amazon Cognito. Local rendering and PDF export do not require authentication.

The RBAC roles are USER, ADMIN, and SUPER_ADMIN. They are stored in DynamoDB `User.roles` and checked again on the server. They are not claims in the Cognito token. See [ADR-006](decisions/ADR-006-cognito.md).

### Infrastructure

* a private S3 origin for the SPA, reached through CloudFront OAC, not a public website bucket;
* least-privilege IAM for roles managed by Terraform;
* GitHub OIDC for deploys, with no long-lived deploy access keys in CI;
* Paddle webhook signature verification before credits or entitlements change;
* abuse and cost control around transformation jobs: credits and rate limits.

### Privacy

The local renderer runs Markdown, Mermaid, styles, local assets, and local PDF operations in the browser. Local document work has no mandatory upload.

Server-side processing of content happens only for explicitly requested capabilities, such as AI compilation.

Telemetry is designed as a source of sanitized operational data. Document text is not uploaded to compute quality signals. The client schema forbids document, prompt, and user-id fields. Telemetry is on by default and can be turned off; that switch does not affect authentication, billing, or AI execution. See [ADR-002](decisions/ADR-002-client-side-rendering.md).

## Quality

### Current

The current definition of transformation quality is implemented through:

* transformation history;
* administrative observability of jobs;
* prompt versioning with publish / rollback;
* handling of the output of generated artifacts, including a Markdown acceptance check on a generation turn;
* cost and credit-usage accounting.

User-visible transformation history is `ai.history.retentionDays`: default 90 days, maximum 365. Administrative trace metadata defaults to 30 days. Raw bodies in the trace bucket can expire sooner.

### Explored quality direction — not implemented

* an Artifact Contract as the definition of success;
* deterministic validators (parse, schema, required sections, diagrams that render);
* probabilistic semantic-consistency checks;
* evidence links;
* bounded repair loops;
* Compiler Health metrics in the original full sense: success rate, acceptance rate, accepted without edits, repair rate, validation failures, cost, latency.

Anonymous telemetry and an admin compiler-health query exist at `c67b4a7`. They cover outcome signals and aggregate counters. They are not the unimplemented contract and evidence model.

### Explored quality-telemetry direction

| Signal | Meaning |
|---|---|
| Pipeline | The operational path of one compile |
| Transformation result | Accept / accept with edits / reject / regenerate / export / abandon |
| Aggregate metrics | Metrics by Compiler / version / template |

## Non-functional requirements

| Attribute | Scenario | Approach |
|---|---|---|
| Privacy | An ADR draft must not be uploaded merely to preview a PDF | Local-first renderer |
| Security | A USER must not publish prompt configuration | Cognito identity, server-side authorization from DynamoDB roles |
| Cost | A failed compilation must not bill the founder without a bound | Credits, job limits, a replaceable provider. The residual gap is in [ADR-007](decisions/ADR-007-credits.md) |
| Operability | The environment must be rebuildable | Terraform, GitHub Actions OIDC |
| Change isolation | AI behavior changes without an application deploy | Runtime / versioned prompts |
| Integrity | Missing source facts must not appear as truth | Target: fail or warn instead of inventing. Not implemented as an evidence model |

## Failure modes

| Risk | Consequence | Mitigation |
|---|---|---|
| Prompt or model regression | Worse artifacts in production | Prompt versions, rollback, INTERNAL publication. Implemented |
| Unbounded LLM cost | Bill shock | Credits, limits, job timeouts. Implemented, with the residual unrecorded provider call in [ADR-007](decisions/ADR-007-credits.md) |
| Forged webhook | Fictitious credit grants | Paddle signature verification. Implemented in the billing path |
| Public S3 origin | Disclosure of assets or config | Private origin + OAC. Implemented |
| Long-lived CI keys | Credential leak | GitHub OIDC. Implemented |
| Semantic checks that only look rigorous | False confidence in the output | Separate deterministic and probabilistic checks. The semantic half is not implemented |
| Local/cloud confusion | The user thinks the content stayed local after compile | An explicit compilation action. Implemented. Telemetry and remote images are separate requests |

## Scale and cost assessment

### Main load drivers

- local rendering (client CPU; not billed as AWS compute);
- transformation-job frequency and token volume;
- administrative observability requests;
- CloudFront traffic for the SPA;
- DynamoDB reads and writes for jobs, credits, and config.

### Main cost drivers

- LLM provider usage (the dominant variable cost);
- Lambda / API Gateway;
- DynamoDB;
- CloudFront and S3;
- Cognito MAU;
- Paddle fees;
- observability storage.

### Scaling levels

See [Outcome, freeze, and demonstration](09-roadmap-and-demonstration.md). Further scaling work is stopped with the rest of the feature investment.

## Operations

* Terraform for AWS;
* GitHub Actions for build and deploy;
* logs and metrics in the AWS account (the exact backends are not fully inventoried in this pack);
* credit and cost protection on jobs;
* runtime configuration and the administrative control plane;
* prompt rollback without redeploying the application.

## Operational status after the freeze

At the freeze, priority moves from expanding capability to keeping the system reproducible and the claims transparent:

- infrastructure stays described by Terraform;
- production secrets and roles are not copied into the public documentation;
- implemented and explored items are marked separately;
- new services are not added without an external product signal.

The goal is to leave a reproducible architecture case, not to maintain the appearance of an active roadmap. The service itself is not removed by this decision. See [PDR-001](decisions/PDR-001-product-freeze.md).
