# Architecture and Integrations

## Deployed Architecture

CloudFront serves the SPA from a private S3 bucket through Origin Access Control (OAC). Markdown and Mermaid rendering, themes, local asset handling, and PDF export run in the browser. The source document is sent to the server when the user explicitly starts an AI transformation.

```mermaid
flowchart TB
    browser["Browser"]
    browser --> cdn["CloudFront"]
    cdn -->|"OAC"| s3["Private S3"]
    browser -->|"Sign-in"| cognito["Amazon Cognito"]
    browser -->|"HTTPS / JWT"| api["API Gateway + Lambda API"]
    paddle["Paddle"] -->|"Signed webhooks"| api
    api --> db["DynamoDB"]
    api -->|"AI job"| queue["SQS"]
    queue --> worker["Lambda worker"]
    worker --> db
    worker --> llm["LLM provider"]
```

- **AI transformation.** The API accepts the job and queues it in SQS. A Lambda worker calls the LLM with the selected template's prompt and stores the status and result. The client receives a completion notification over WebSocket.
- **Billing.** Paddle processes payments. The backend updates credit balances or paid access based on verified Paddle webhooks.
- **Administration.** Administrators update runtime settings, publish and roll back prompt versions, and review job history.

Terraform defines the infrastructure. GitHub Actions deploys it using OIDC. See [ADR-003](decisions/ADR-003-serverless.md), [ADR-004](decisions/ADR-004-aws.md), and [ADR-005](decisions/ADR-005-terraform.md).

## Proposed Transformation Harness

The next design used Step Functions for orchestration. A Compiler contract would define each document type. Shared workers would extract facts with references to the source, generate the document, run deterministic and semantic checks, and trigger a bounded correction loop with final validation when needed.

A new document type would require a contract change only. The design used Lambda for standard stages and reserved ECS Fargate for workloads beyond Lambda's limits, such as deterministic PDF rendering with Chromium. See [ADR-009](decisions/ADR-009-harness.md).

## Decision to Stop

The Harness remained at the design stage. It was intended to make output easier to control and verify, but market research did not establish that users would pay for those capabilities. Development of the next layer stopped. See [PDR-001](decisions/PDR-001-product-freeze.md).