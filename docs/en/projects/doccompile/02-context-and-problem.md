# Context and problem

## Context

LLMs and technical specialists are good at producing structured text, code, requirements, diagrams, and architecture discussions. In a docs-as-code workflow those artifacts are usually stored as Markdown. Turning that material into a professional deliverable still often requires copying it by hand into Word, Google Docs, or another document editor.

Diagrams are a typical break. A Mermaid sequence or a C4 sketch lives next to the source in Git, and then has to be redrawn or exported into a slide or into Word. The published PDF diverges from the source. The docs-as-code workflow breaks on the last mile.

The original product therefore focused on a portable path:

```text
portable Markdown
-> diagrams-as-code
-> professional rendering
-> PDF
```

Markdown remains the source of truth. The product relies on portable standards: GFM / Markdown, Mermaid, Iconify-compatible architecture icons, YAML front matter, ordinary image and asset links, and later, potentially, LaTeX. The content has to stay compatible with Git / GitHub, VS Code / Cursor, MkDocs, Mermaid tools, and ordinary Markdown tooling.

## Problem

Two problems stacked on each other.

### 1. The publishing last mile

Professionals already have the source material. They do not need another place to type. They need a reliable way to:

- keep Markdown as the working format;
- render diagrams without a proprietary canvas;
- produce a professional PDF that matches the source;
- keep one broken diagram from taking down the whole document;
- do this without uploading confidential drafts into a cloud workspace they do not control.

Raw meeting notes and transcripts make the last mile more expensive. An expert still has to turn raw source into an ADR, a requirements pack, a résumé, or a proposal. That work is repetitive, easy to get slightly wrong, and hard to check.

### 2. The pull of a cloud workspace

During product development, a proprietary cloud document store looked like the natural SaaS expansion: a workspace, document management, and a broader editor. That path would have put DocCompile into competition for where documents live, against Notion, Confluence, GitBook, Google Docs, and the user's own Git repository.

That is the wrong fight for this product. Technical users already have a home for documents. The switching cost is high. A workspace also pulls the architecture toward permanent document storage, which conflicts with the local-first privacy position. The decision is [ADR-010](decisions/ADR-010-processing-layer.md).

## Product-hypothesis check

The original last-mile problem is real, but its existence does not by itself mean a standalone market. The competitive check showed a mature category of free Markdown, PDF, and Mermaid tools with a large set of editor and publishing features. That sharply reduced the value of continuing a renderer-feature race.

The processing layer / Compiler was a stronger hypothesis than a workspace, and it remained a hypothesis: the project did not get enough external confirmation that users would switch and pay for an AI transformation on top of LLMs and local workflows they already have.

That produced the stop criterion: do not build the next layer only because it is architecturally interesting. See [PDR-001](decisions/PDR-001-product-freeze.md).

## Strategic turn

The decision:

> Do not own the document. Own the transformation.

DocCompile should not compete for the place where documents live. It should compete for the moment when raw source material becomes a correct professional artifact.

Possible persistence, inputs, and outputs stay where the user already works: local files, portable packs, Git repositories, a CLI, downloads, and later APIs and integrations.

The interesting engineering problem is not calling an LLM. It is building a controlled compilation system around that call: contracts, evidence, validation, repair, cost bounds, and measurable quality of the transformation.

## Final product conclusion

The last turn is not a new feature. It is a stop on further investment.

For the next solo product, the sequence has to start by showing that the market will pay, not by building a contour that is ready to operate.
