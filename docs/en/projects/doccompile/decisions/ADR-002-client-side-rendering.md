# ADR-002: Browser rendering and PDF

- Decision status: Accepted
- Implementation status: Partially implemented
- Decision date: Unknown
- Related records: [ADR-001](ADR-001-markdown-source.md), [ADR-003](ADR-003-serverless.md), [ADR-007](ADR-007-credits.md), [ADR-010](ADR-010-processing-layer.md)

## Context and decision question

Drafts contain unpublished architecture, requirements, and personal career data. Requiring an upload only so the user can see a PDF sends that text to a server and adds a standing processing cost.

The question: where should rendering, themes, Mermaid, local images, and PDF export run?

## Decision drivers

- Draft text should not leave for the server by default.
- Preview and PDF should work without an account.
- Idle time without an AI job should not require a document backend.

## Decision

The browser renders the document and opens print locally. The server is used when the user explicitly starts an AI transformation, billing, or an administrative operation.

## Alternatives considered

The record names two options that were not chosen: a server-side rendering pipeline as the only path, and storing every document in a cloud workspace in order to preview it. No comparative trial is recorded.

## Rationale

The local path matches the constraint on confidential drafts and does not need a document database for publishing. Server work stays a separate action with its own cost.

## Consequences

- PDF quality depends on browser CPU and print CSS.
- Cross-device document sync is not a platform feature.
- Any server capability requires an explicit send of the content.

## Mitigations and implementation gaps

- Local rendering, Mermaid, and PDF without authentication are implemented. PDF is `window.print()`, not a server render. See `src/services/print.ts`.
- The Markdown body is sent to the server on an explicit Transform with AI. The dialog states that the document is sent to DocCompile and then to the configured provider. See `src/components/TransformDialog.tsx`.
- Anonymous product telemetry is on by default and posts a closed field set to `POST /api/telemetry/events` without `Authorization`. Document text, the prompt, and the user id are forbidden by the schema. Turning it off stops only that telemetry. See `src/telemetry/events.ts` and `src/telemetry/preference.ts`.
- An `http(s)` image link in Markdown stays remote: the browser requests it from that host. See `src/assets/assetPath.ts`.
- Checkout loads `https://cdn.paddle.com/paddle/v2/paddle.js`. Icons and Mermaid are not loaded from a CDN; they are in the SPA bundle.
- Server-side Chromium / Fargate for pagination is not implemented. Terraform does not define that service.

The boundary: rendering and PDF are local, but the browser is not a zero-egress network. Telemetry and remote images do not upload the document body as a compilation file, and they are still extra requests.

## Revisit conditions

Server-side pagination is required at a quality the browser cannot meet. The response would be a bounded worker, not a default move of the editor to the server. [PDR-001](PDR-001-product-freeze.md) stops that work without external demand.

## References

- [`README.md`](https://github.com/flatura/doc_forge/blob/c67b4a7/README.md) — client model.
- [`src/services/print.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/services/print.ts)
- [`src/telemetry/events.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/telemetry/events.ts)
- [`src/assets/assetPath.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/assets/assetPath.ts)
