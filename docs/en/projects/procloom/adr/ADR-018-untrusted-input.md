# ADR-018: Treat procedure source as bounded untrusted declarative input

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Shared source and fragments can be malicious or simply too large. The question is which authority a procedure receives and how processing is bounded.

## Selection criteria

No arbitrary code execution; bounded client resource use; safe rendering; explicit trust boundary.

## Decision

Do not grant procedure source arbitrary JavaScript, eval, shell, raw HTML, direct secret access, or local network/filesystem privileges. Render procedure text as text. Validate and bound input before execution, including pre/post decompression limits, source size, AST size, and nesting. Apply capability checks rather than interpreting unknown commands permissively.

## Alternatives considered

Execute JavaScript snippets; trust shared URLs; sanitize arbitrary HTML as the default language; validate only after execution. Retrospective alternatives.

## Rationale

A restricted language can be inspected and bounded; a general-purpose script would require a substantially different sandbox and product promise.

## Trade-offs and limitations

Some rich content and automation features are excluded. Limits can reject legitimate large procedures and need clear errors. Browser CPU and memory are still finite; declarative does not mean harmless.

## Revisit conditions

Validated rich content or extensions require a separately reviewed trust model; adjust limits from evidence.
