# Decisions, trade-offs, and risks

Full records and statuses are in the [decision catalog](decisions/index.md). The text below is the short form of each record.

### ADR-001. Markdown as the portable source of truth

LLMs and engineers already produce text as Markdown. The working document stays GFM, Mermaid, icons, YAML front matter, and ordinary image links. A proprietary editor format is not introduced.

[ADR-001](decisions/ADR-001-markdown-source.md)

### ADR-002. Sensitive data

Sensitive data stays in the browser. Theme, Mermaid, assets, and PDF export run on the client. Server processing is an explicit user action.

[ADR-002](decisions/ADR-002-client-side-rendering.md)

### ADR-003. Serverless as the execution model

Local publishing does not need an always-on backend. Server operations run on an event: an HTTP API and a WebSocket accept the request, and Lambda processes it. Always-on virtual machines and containers are not part of the current architecture.

[ADR-003](decisions/ADR-003-serverless.md)

### ADR-004. AWS as the cloud provider

The static application and the server operations sit with one cloud provider. AWS was chosen. Another single provider was acceptable, and no requirement to move was recorded. A multi-cloud layout is not required.

[ADR-004](decisions/ADR-004-aws.md)

### ADR-005. Terraform for changes to AWS infrastructure

Production AWS is reproduced from Git and reviewed before it is applied. The tool is Terraform. The cloud provider is AWS. Resources are described by the `hashicorp/aws` provider. Choosing Terraform does not move those resources to another cloud.

[ADR-005](decisions/ADR-005-terraform.md)

### ADR-006. Cognito for authentication

Registration and session are not built as a separate identity platform. Cognito issues them. The roles USER, ADMIN, and SUPER_ADMIN are stored in DynamoDB and checked again on the server. The local editor works without sign-in.

[ADR-006](decisions/ADR-006-cognito.md)

### ADR-007. Credits as compute metering

A model call has a variable cost. Credits meter AI operations and other compute-heavy operations, and attribute the charge to a user and a job. Local rendering and PDF do not require a credit and are not degraded to push payment.

[ADR-007](decisions/ADR-007-credits.md)

### ADR-008. Versioned runtime prompts

Transformation quality changes more often than the application. Prompts and the related runtime configuration live in DynamoDB. Publish and rollback do not require a deploy of the SPA or Lambda. After a one-time bootstrap, the source of the text is the table, not a file in Git.

[ADR-008](decisions/ADR-008-runtime-prompts.md)

### ADR-009. Universal transformation Harness

A new artifact class should not require its own orchestration. The target Harness executes a Compiler contract. For a bounded stage graph, Step Functions were preferred to an agent graph. That layer was not built: one worker runs, with a separate prompt per type.

[ADR-009](decisions/ADR-009-harness.md)

### ADR-010. Processing layer instead of a cloud workspace

The product does not compete for the place where the document lives. It owns the transformation. There is no proprietary document store. Git and CLI sinks are not implemented.

[ADR-010](decisions/ADR-010-processing-layer.md)

### ADR-011. Background execution of AI transformations through SQS

An AI transformation can take longer than the 30-second API Gateway HTTP integration limit. The provider call stays synchronous: DeepSeek V4 Flash through an OpenAI-compatible API, with no webhook. Admission and execution are two Lambdas joined by SQS. The API Lambda stores the job as `QUEUED` and returns `202` with `jobId`. The worker calls the provider and stores the result or the error. The catalog records this decision as not implemented.

[ADR-011](decisions/ADR-011-async-transform-jobs.md)

### PDR-001. Freeze further product investment

The editor and renderer are already covered by mature free tools. Willingness to pay for a controlled AI transformation was not confirmed. Further feature development stopped. This decision does not turn off the service that is already deployed.

[PDR-001](decisions/PDR-001-product-freeze.md)

## Risks

Mitigation status was checked against the product repository at commit `c67b4a7`. "Planned" means the mitigation is described and is not in the code.

| Risk | Why it matters | Mitigation | Mitigation status |
|---|---|---|---|
| The transformation is not different enough from a good prompt | People do not pay for a thin wrapper over the model | A small set of types and a Markdown check on the output. An artifact contract as the definition of success was not built | Partially implemented. Four prompts and Markdown acceptance exist. The contract is planned and stopped by [PDR-001](decisions/PDR-001-product-freeze.md) |
| A probabilistic check is presented as proof | The user trusts output that only looks checked | Separate a deterministic check from a probabilistic one. Do not mark output as "verified by AI" | Partially implemented. `completionHarness` accepts or rejects a turn's Markdown. There is no semantic check and no evidence model |
| Per-type domain work does not fit one author | Each new artifact class is a new prompt and template | Keep the set small. A shared Harness and INTERNAL → PUBLIC publication | Partially implemented. A set of four types and PUBLIC / INTERNAL / DISABLED states exist. The Harness is not implemented |
| Several artifacts of one situation diverge | The pack contradicts itself | Canonical facts and checks across artifacts | Planned. Not implemented |
| Updating an existing artifact is harder than full generation | Brownfield work is the main job, not a green field | Defer Patch Compile until identity, facts, contracts, and diffs exist | Planned. Not implemented |
| There is no data that shows compiler quality | A successful transformation cannot be told apart from one accepted after a large edit | Outcome signals and edit-distance buckets without the document text | Partially implemented. Anonymous telemetry and admin compiler health exist. That is not the full health-metric set from the original record |
| Provider price or behavior changes | Unit cost and quality change | A replaceable model call, credits, and versioned prompts | Partially implemented. Credits and prompt versions exist. [ADR-011](decisions/ADR-011-async-transform-jobs.md) chooses DeepSeek V4 Flash through a synchronous OpenAI-compatible API. Infrastructure describes a DeepSeek secret. A provider change is a code boundary; a second provider is not described |
| A technical audience will not accept locked-in documents | The user does not move a library into the product | Local Markdown and no proprietary store | Partially implemented. The local path exists. Git and CLI sinks are not implemented |
| There is no channel through which the product is found | Architecture does not replace distribution | A narrow transformation set and explicit demo artifacts | Unverified. [PDR-001](decisions/PDR-001-product-freeze.md) records the lack of confirmed demand |

A failure after the provider has responded can spend money with no result saved. The DynamoDB write and the SQS send are not atomic, so an incomplete enqueue has to be recovered. Both limits are in [ADR-011](decisions/ADR-011-async-transform-jobs.md).
