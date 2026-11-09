# ADR-010: Processing layer instead of a cloud workspace

- Decision status: Accepted
- Implementation status: Partially implemented
- Decision date: Unknown
- Related records: [ADR-001](ADR-001-markdown-source.md), [ADR-002](ADR-002-client-side-rendering.md), [ADR-009](ADR-009-harness.md), [PDR-001](PDR-001-product-freeze.md)

## Context and decision question

During the SaaS work, a proprietary cloud store looked like the natural expansion: a workspace, document management, and a broader editor. That product would have competed with Notion, Confluence, GitBook, Google Docs, and the user's own Git repository for the place where the document lives.

The question: what does DocCompile own — the document store, or the moment of transformation?

## Decision drivers

- A technical user already has a place for documents.
- A standing cloud store conflicts with the local draft path.
- Moving a whole document library costs more than one transformation.

## Decision

Do not build a proprietary document store as the center of the product. Own the transformation. The result stays where the user already works: a local file, a download, and later Git, a CLI, and an API.

## Alternatives considered

The record rejects a Notion-like workspace as the product center. No prototype of that workspace and no retention comparison are recorded.

## Rationale

The product does not take the document library away from the tool the user already uses. The draft privacy claim is easier to explain if a copy is not created on the server by default. The value, if it exists, is concentrated in the transformation.

## Consequences

- There is no default cross-device document cloud.
- The product cannot show a complete library of "all your DocCompile documents".
- Integration with an existing workflow matters more than an internal file tree.

## Mitigations and implementation gaps

- There is no proprietary document database. The SPA does not save user Markdown into the site bucket. Implemented. See `infra/README.md`.
- Local editing, Markdown download, and PDF through the browser print dialog are implemented.
- Git, CLI, and API as artifact sinks are not implemented. They remained a direction and were stopped by [PDR-001](PDR-001-product-freeze.md).
- The server does store the input and output of an explicitly requested AI job for history and admin. That is not a document workspace, and it is still a server-side copy of the text for the retention period of the job.

## Revisit conditions

A buyer appears who will not adopt the product without a hosted workspace. A workspace would then be an integration around the transformation, not a replacement for the Compiler.

## References

- [`infra/README.md`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/README.md) — only `dist/` is written to the site bucket.
- [Context and problem](../02-context-and-problem.md)
- [Outcome and freeze](../09-roadmap-and-demonstration.md)
