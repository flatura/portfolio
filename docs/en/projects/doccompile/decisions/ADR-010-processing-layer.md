# ADR-010: A processing layer instead of a cloud workspace

- Decision status: Accepted
- Implementation status: Partially implemented

## Context and decision question

As the SaaS developed, a proprietary cloud store looked like the natural extension: a workspace, document management, a broader editor. That product would compete with Notion, Confluence, GitBook, Google Docs, and the user's Git repository for the place where the document lives.

The question: what does DocCompile own - the document store, or the moment of its transformation?

## Selection criteria

- A technical user already has a place for documents.
- Permanent cloud storage contradicts the local path of a draft.
- The cost of moving an entire document library is higher than the cost of one transformation.

## Decision

Do not build a proprietary document store as the center of the product. Own the transformation. The result stays where the user already works: a local file, an upload, and later Git, a CLI, and an API.

## Alternatives

1. A Notion-like workspace as the center of the product - does not fit, because competition in this segment is too high.

## Rationale

The product does not take the document library away from the tool the user already uses. Draft privacy is easier to explain when a copy is not created on the server by default. The value, if there is any, is concentrated in the transformation.

## Trade-offs and limitations

- There is no document cloud across devices by default.
- The user cannot be shown a complete library of "all DocCompile documents".
- Integration with a workflow that already exists matters more than an internal file tree.

## Revisit conditions

A buyer appears who will not accept the product without a hosted workspace. The workspace would then be an integration around the transformation, not a replacement for the Compiler.
