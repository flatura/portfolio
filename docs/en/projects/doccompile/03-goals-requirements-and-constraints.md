# Goals, Requirements, and Constraints

## Goals and Scope

DocCompile serves two purposes. It exports PDFs from portable Markdown and uses AI to turn rough drafts into structured documents. Markdown remains the source of truth for text and diagrams.

The project covers preparation and publication of individual documents. Users verify the accuracy of AI output. SLA, RTO, and RPO are TBD.

## Business Requirements

- **BR-001. Portable source.** Use Markdown (GFM) with Mermaid, architecture icons including AWS icons, YAML front matter, and standard image links.
- **BR-002. PDF export.** Apply the selected theme, paginate the document, and fit images within page boundaries. A diagram failure must affect only that diagram.
- **BR-003. Browser-based processing.** Render documents and diagrams, apply themes, handle local assets, and export PDFs on the client.
- **BR-004. AI transformation tracking.** Charge credits for transformations, control costs, and keep a history by user and operation type.
- **BR-005. AI configuration.** Version, publish, and roll back prompts and runtime settings without redeploying the application.
- **BR-006. Administration.** Use a managed identity service for SaaS operations. Provide an admin panel for managing configuration and monitoring AI jobs.
- **BR-007. Monetization.** Account for the variable cost of AI requests. Local publishing is free with full formatting capabilities.

### Areas Explored Before the Project Was Frozen

These areas remained at the architecture design stage.

- **BR-008. Transformation contract.** Return one of three statuses based on deterministic checks: success, warnings, or failure.
- **BR-009. Source traceability.** Link significant claims to supporting passages and flag gaps.
- **BR-010. Git and CLI integration.** Use local files as the basis for future Git and CLI workflows.

## Rules and Constraints

### Business Rules

- **RULE-001. Local workflow.** Open, edit, preview, and export documents without sending the source to the backend.
- **RULE-002. Server processing.** Send the source to the backend only when the user explicitly starts a server-side operation.
- **RULE-003. Credits.** Charge credits for server-side AI operations.
- **RULE-004. Facts and decisions.** Include facts supported by the source. Keep open questions unresolved.
- **RULE-005. Contract precedence (design rule).** Templates define document structure within the contract, which governs source traceability, validation, and permitted corrections.
- **RULE-006. Provider portability.** Keep the LLM provider integration separate from transformation logic.

### Constraints

- **CON-001. Idle cost.** Use always-on services only when justified by workload.
- **CON-002. Storage.** The core publishing workflow requires only the source document and assets on the user's device.
- **CON-003. Authentication.** Require sign-in for SaaS operations, including AI and billing. Local features are available without an account.
- **CON-004. Confidentiality.** Process drafts, including unpublished architecture and personal data, in the browser by default.
- **CON-005. Infrastructure.** Define the AWS production environment in Terraform for repeatable provisioning and teardown.