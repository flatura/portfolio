# ADR-001: Markdown as the portable source of truth

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

LLMs and engineers (docs as code) already produce structured text in Markdown. A Mermaid diagram lives in the same file as the text, and is then often redrawn in Word or on a slide. The published PDF diverges from the source.

The question: in which format should the working document be stored if the result must stay usable in Git, VS Code / Cursor, MkDocs, and ordinary Markdown tooling?

## Selection criteria

- The source already arrives as Markdown, not as a file from a proprietary editor.
- The diagram and the text must stay in one file.
- PDF export must not become the only copy that can be worked on further.

## Decision

The working representation is GFM / Markdown, Mermaid, diagram icons, YAML front matter, and ordinary image links. A proprietary editor format is not introduced.

LaTeX is left as a possible later option, not a required source format.

## Alternatives

1. A Word-like WYSIWYG format - does not fit, because it is not a portable format.
2. A Notion-like block document as the source of truth - does not fit, because it is not a portable format.

## Rationale

A portable source opens in the tools the author already uses (an IDE). The diagram is not moved to a separate canvas. The cost of leaving the product is a change of rendering tool, not the loss of the file or the need to convert it into another format.

## Trade-offs and limitations

- Print fidelity is set by browser CSS and `window.print()`, not by InDesign or Word layout.
- A user who is not used to Markdown needs a different tool.
- Mermaid errors and page breaks become the product's work, not an external editor's problem.

## Revisit conditions

A paying segment appears that needs a source other than Markdown, or a print limitation appears that the browser path cannot close.
