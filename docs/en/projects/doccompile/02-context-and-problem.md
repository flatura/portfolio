# Context and Problem

## Context

A systems analyst is preparing an integration specification for approval. The description, requirements table, and Mermaid sequence diagram are already in a single Markdown file in Git. The team reviews changes in a pull request, and the client needs a polished PDF they can open and share.

## Problem

### Publishing from Markdown

If the analyst moves the text into Word and inserts the diagram as an image, they now have a separate copy to maintain. After a change in Git, they have to copy the updated text, replace the diagram, and check that the PDF reflects the right version.

With DocCompile, Markdown remains the single source of truth. In the same editor, the analyst can preview tables, code blocks, and Mermaid diagrams with AWS icons, switch document themes, and export a PDF. Preview and export run locally in the browser without sending the source document to a server. If one diagram fails to render, the rest of the document can still be previewed and exported.

### Turning a Rough Draft into a Document

A meeting transcript often mixes decisions, options the team considered, and open questions. To turn it into an architecture decision record (ADR) or a requirements specification, the analyst has to organize the material and check the wording against the transcript. DocCompile helps turn the draft into structured Markdown. The analyst reviews the result against the source and decides which changes to accept before publishing.