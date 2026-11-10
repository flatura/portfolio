# ADR-002: Sensitive data

- Decision status: Accepted
- Implementation status: Partially implemented

## Context and decision question

Drafts may contain unpublished architecture, requirements, and personal career data. Requiring an upload of the document only in order to see a PDF forces that text onto the server and adds a standing processing cost.

The question: where should rendering, applying themes, Mermaid, local images, and PDF export run?

## Selection criteria

- Draft text must not go to the server by default.
- Preview and PDF must work without an account.
- Idle time with no AI jobs must not require a document backend.

## Decision

The browser loads the React application, renders the document, and opens print on the client. The server is used when the user explicitly starts an AI transformation, billing, or an administrative operation.

## Alternatives

1. A single server-side rendering pipeline (SSR) - does not fit the main conditions, and also fails on cost.
2. A static Angular app - overengineering.

## Rationale

Local processing matches the constraint on confidential drafts and does not require a document database for publishing. Server work remains a separate action with its own cost.

## Trade-offs and limitations

- PDF quality depends on the browser CPU and print CSS.
- Synchronizing a document across devices is not a platform feature.
- Any server capability requires an explicit send of the content.

## Revisit conditions

Server-side pagination is needed that the browser does not provide. A bounded worker is then considered, not a default move of the editor to the server. [PDR-001](PDR-001-product-freeze.md) stops that work without external demand.
