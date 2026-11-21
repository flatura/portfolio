# Security, Quality, and Operations

## Access and Security Controls

- **Authentication and authorization.** SaaS operations use Amazon Cognito. The backend enforces permissions for `USER`, `ADMIN`, and `SUPER_ADMIN`. Local preview and PDF export are available without signing in.
- **Infrastructure.** CloudFront accesses a private S3 bucket through OAC. IAM roles are scoped to their tasks. GitHub Actions obtains temporary AWS credentials through OIDC.
- **Billing and limits.** The backend verifies Paddle webhook signatures before updating credit balances or paid access. Credits, rate limits, and job timeouts limit AI transformation costs.

## Privacy and Retention

Markdown, Mermaid diagrams, themes, local assets, and PDFs are processed in the browser. Document content is sent to the server when a user explicitly starts an AI transformation.

Transformation history is retained for 90 days by default, up to a maximum of 365 days (`ai.history.retentionDays`). Administrative trace metadata is retained for 30 days by default. Raw trace payloads may expire sooner.

## Transformation Quality Controls

Administrators can review job history and credit usage, publish prompt versions, and roll them back without redeploying the application.

The artifact contract, deterministic structure checks, semantic checks, source traceability, and bounded correction loop remained at the design stage. Proposed quality telemetry would track acceptance, edits, rejection, and regeneration by transformation version. These metrics would use events and metadata while keeping the edited text on the user's device.

## Operations and Cost

Terraform defines the AWS infrastructure. GitHub Actions builds and deploys the application. Administrators monitor jobs through the admin interface and use AWS logs and metrics.

LLM token usage is the largest variable cost. It depends on job volume and the size of inputs and outputs. Other costs include AWS services, trace storage, and Paddle fees. Local rendering uses the user's device resources.

After the project freeze, reproducible deployment remains the priority. Production secrets and privileged access details remain private.