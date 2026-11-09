# ADR-001: Markdown as the portable source of truth

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-002](ADR-002-client-side-rendering.md), [ADR-010](ADR-010-processing-layer.md)

## Context and decision question

LLMs and engineers already produce structured text as Markdown. A Mermaid diagram lives in the same file as the prose, and is then often redrawn in Word or on a slide. The published PDF drifts away from the source.

The question: which format should hold the working document if the result must stay usable in Git, VS Code / Cursor, MkDocs, and ordinary Markdown tooling?

## Decision drivers

- The source already arrives as Markdown, not as a proprietary editor file.
- The diagram and the text need to stay in one file.
- PDF export must not become the only copy that can be worked on afterwards.

## Decision

The working representation is GFM / Markdown, Mermaid, diagram icons, YAML front matter, and ordinary image links. A proprietary editor format is not introduced.

LaTeX stays a possible later option, not a required source format.

## Alternatives considered

The record names two options that were not chosen: a Word-like WYSIWYG format, and a Notion-like block document as the source of truth. No comparative trial or measurement of those options is recorded.

## Rationale

A portable source opens in the tools the author already uses. The diagram is not moved to a separate canvas. Leaving the product means changing the rendering tool, not losing the file.

## Consequences

- Print fidelity is set by browser CSS and `window.print()`, not by InDesign or Word layout.
- A user who does not work in Markdown needs a different tool.
- Mermaid failures and page breaks become product work, not an external editor's problem.

## Mitigations and implementation gaps

- Professional themes, YAML front matter, and browser printing are implemented. See `src/document/metadata.ts` and `src/services/print.ts`.
- A single diagram failure returns an error status and does not reject rendering of the rest of the document. Implemented. See `src/diagrams/mermaidRenderer.ts`.
- Icons are the `logos` pack from `@iconify-json/logos`, bundled on the same origin. There is no icon CDN. Identifiers such as `logos:aws-lambda` cover the demos. A separate AWS Architecture Icons set is not wired in.
- LaTeX as a source format is not implemented, and the decision did not require it.

## Revisit conditions

A paying segment appears that needs a source other than Markdown, or a print constraint appears that the browser path cannot meet.

## References

- [flatura/doc_forge@c67b4a7](https://github.com/flatura/doc_forge/blob/c67b4a7/README.md) — client model and icon set.
- [`src/document/metadata.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/document/metadata.ts)
- [`src/diagrams/iconPacks.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/diagrams/iconPacks.ts)
- [`src/services/print.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/src/services/print.ts)
