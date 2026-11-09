# DocCompile decisions

The records below are the canonical text. [Decisions, trade-offs, and risks](../08-decisions-trade-offs-and-risks.md) renders the short formulations and the risk table. The full text is on the pages below.

The decision date on every record is **Unknown**. The source text did not record when each decision was made. Git history shows when a formulation was stored in this portfolio, not the day of the decision.

Identifiers ADR-001–ADR-010 and PDR-001 were not previously published as separate DocCompile records. This split assigns them for the first time. ADR numbers in `external/procloom_docs` belong to another project and are not reused.

The consolidated document numbered trade-offs differently:

| Former section of the consolidated document | Record |
|---|---|
| 1. Markdown as the portable source of truth | [ADR-001](ADR-001-markdown-source.md) |
| 2. Client-side-first rendering | [ADR-002](ADR-002-client-side-rendering.md) |
| No separate record. Serverless was a premise of the combined section 3 | [ADR-003](ADR-003-serverless.md) |
| 3. Terraform-managed AWS — the provider part. A draft called it ADR-4 | [ADR-004](ADR-004-aws.md) |
| 3. The same combined record — the tool part. A draft called it ADR-5 | [ADR-005](ADR-005-terraform.md) |
| 4. Cognito | [ADR-006](ADR-006-cognito.md) |
| 5. Credits | [ADR-007](ADR-007-credits.md) |
| 6. Runtime / versioned prompts | [ADR-008](ADR-008-runtime-prompts.md) |
| 7. Universal Harness | [ADR-009](ADR-009-harness.md) |
| 8. Processing layer vs cloud workspace | [ADR-010](ADR-010-processing-layer.md) |
| The investment stop lived in the overview and the outcome chapter, not as a numbered ADR | [PDR-001](PDR-001-product-freeze.md) |
| Risk table | [Risks](risks.md) |

No earlier identifier is reused for a different decision. No record is superseded.

## Records

| ID | Decision | Decision status | Implementation status |
|---|---|---|---|
| [ADR-001](ADR-001-markdown-source.md) | Markdown as the working source | Accepted | Implemented |
| [ADR-002](ADR-002-client-side-rendering.md) | Browser rendering and PDF | Accepted | Partially implemented |
| [ADR-003](ADR-003-serverless.md) | Serverless execution model | Accepted | Implemented |
| [ADR-004](ADR-004-aws.md) | AWS as the cloud provider | Accepted | Implemented |
| [ADR-005](ADR-005-terraform.md) | Terraform for infrastructure changes | Accepted | Implemented |
| [ADR-006](ADR-006-cognito.md) | Cognito for authentication | Accepted | Implemented |
| [ADR-007](ADR-007-credits.md) | Credits as compute metering | Accepted | Implemented |
| [ADR-008](ADR-008-runtime-prompts.md) | Versioned runtime prompts | Accepted | Implemented |
| [ADR-009](ADR-009-harness.md) | Universal Harness | Accepted | Not implemented |
| [ADR-010](ADR-010-processing-layer.md) | Own the transformation, not the document | Accepted | Partially implemented |
| [PDR-001](PDR-001-product-freeze.md) | Freeze further product investment | Accepted | Partially implemented |

## Evidence boundary

This portfolio repository does not contain the product code. Implementation claims were checked against [flatura/doc_forge](https://github.com/flatura/doc_forge) at commit `c67b4a7` (2026-09-15, local `main`). The remote was not fetched for this edit. Later commits are possible and are not reflected here.
