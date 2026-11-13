# ADR-010: Share compressed source in the URL fragment

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Alpha should let someone open the same procedure on another device without accounts or server document storage. The question is how the shared artifact travels.

## Selection criteria

Anonymous sharing; no registry prerequisite; portability; bounded untrusted input.

## Decision

Encode compressed DSL in the fragment of a share URL. Decode and validate it in the receiving browser before running. Bound encoded size, decompressed size, AST size, and nesting. Fail closed on invalid input. Sharing a procedure does not transfer a running execution or its progress.

## Alternatives considered

Server short-link registry; query-string source; downloadable file only; fragment source. These are retrospective comparisons without a codec trial.

## Rationale

A fragment can carry a self-contained artifact without sending that fragment as part of the normal HTTP resource request. It avoids an Alpha sharing database.

## Trade-offs and limitations

The URL can expose its source through copying, history, scripts, or screenshots. A fragment is not encryption or access control. Long procedures may not fit practical URL/tool limits. There is no revocation or editable central version.

## Revisit conditions

Publishers need short stable links, mutable aliases, revocation, or private delivery; introduce a registry with explicit semantics.
