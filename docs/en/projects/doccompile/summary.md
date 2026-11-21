# Overview

DocCompile publishes technical documents from Markdown and uses AI to turn rough drafts into structured documents. Markdown remains the source of truth. Preview and PDF export run locally in the browser.

## Implemented

- **Publishing.** Rendering for Markdown, Mermaid, images, and architecture icons, including AWS icons. Document themes, print layout, and PDF export.
- **AI transformations.** A draft can be turned into an ADR, a requirements specification covering functional and non-functional requirements, business rules, and constraints, a system design document, or a résumé. Each transformation uses 1–3 LLM requests. The template ID identifies the transformation type.
- **SaaS.** Authentication and roles, credits and payments, versioned prompts, transformation history, and job monitoring for administrators.

## Architecture Design

After local publishing and server-side AI transformations went live, the product hypothesis shifted toward turning rough drafts into documents. The proposed Harness would run transformations against versioned contracts, link claims to source passages, validate the output, and correct errors within defined limits. It would also generate a set of documents from one draft using configurable templates and deliver the result to Git. The Harness remained at the design stage.

## Technology Stack

| Layer | Technologies |
|---|---|
| Client and delivery | SPA, CloudFront, private S3 origin with OAC |
| API and background jobs | API Gateway, Lambda, SQS, WebSocket notifications when results are ready |
| Data | DynamoDB for jobs, credits, configuration, and prompts |
| Authentication and roles | Amazon Cognito |
| AI and payments | OpenAI-compatible LLM API, Paddle (Merchant of Record) |
| Infrastructure and deployment | Terraform, GitHub Actions with OIDC |

## Project Outcome

Feature development stopped after market research. Mature free tools already cover much of the Markdown editing and publishing workflow. Willingness to pay for controlled AI transformations and use them regularly remained unproven.

Development would resume if a user or team had a document preparation workflow that existing tools could not support and was willing to pay for controlled transformations.