# ADR-013: Public DSL and internal IR with a separate compilation pipeline

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Authoring syntax, diagnostics, and execution should evolve independently. The question is which representation is portable and what the runtime consumes.

## Selection criteria

Source diagnostics; semantic portability; runtime independence; avoid premature public IR compatibility.

## Decision

Use a grammar-based parser producing AST with source locations, then semantic validation and normalization into internal runtime-oriented IR. Execute IR in a UI-independent core. DSL source is the public portable contract; IR is internal and may evolve. Keep expression evaluation separate and never delegate it to eval or arbitrary JavaScript.

## Alternatives considered

Execute editor text directly; use AST as mutable execution state; publish IR as a permanently stable interchange format; use arbitrary JavaScript. Retrospective alternatives.

## Rationale

The pipeline separates source-level errors from execution concerns without freezing compiler internals before multiple runtimes require it.

## Trade-offs and limitations

Compiler mappings and diagnostics need tests. Exposing IR in open source does not make every IR schema a compatibility promise. New language features can require coordinated compiler and runtime work.

## Revisit conditions

Independent external runtimes require a public IR protocol and its compatibility cost is justified.
