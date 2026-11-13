# DSL, AST and IR Boundaries

## 1. Public contract

The DSL is the public portable authoring format.

The intended ecosystem is PlantUML-like:

```text
small textual source
→ easy copy/paste
→ Git-friendly
→ file-friendly
→ runtime-independent
```

The first visual builder, when introduced, becomes another authoring surface for the same semantic model.

## 2. Compilation pipeline

```text
.tickflow source
      ↓
grammar parser
      ↓
AST
      ↓
semantic validator
      ↓
compiler/normalizer
      ↓
IR
      ↓
runtime-core
```

## 3. AST

AST should preserve:

- syntactic structure;
- source ranges;
- comments/metadata where useful;
- diagnostics positions.

AST is not execution state.

## 4. IR

IR = Intermediate Representation.

IR is a normalized runtime-oriented representation.

Example:

```json
{
  "steps": [
    {
      "id": "s1",
      "type": "NOTIFY",
      "message": "Turn the steak",
      "blocking": false
    },
    {
      "id": "s2",
      "type": "WAIT",
      "durationMs": 120000
    }
  ]
}
```

Alpha policy:

- IR is internal;
- IR may be versioned internally;
- IR is not promised as a public compatibility contract;
- `.tickflow` source remains the portable public artifact.

This avoids freezing compiler internals before multiple runtimes actually need a stable binary/data contract.

## 5. Alpha primitives

Implemented:

```text
notify
wait
confirm
```

Variables/parameters are supported in the language model with deliberately small types.

Recommended baseline types:

```text
string
number
boolean
duration
```

No units type system in Alpha.

## 6. Future primitives considered by architecture

Not implemented in Alpha:

```text
choice
input
if
repeat
parallel
at
every
call/subprocedure
http
webhook
deadline
```

The parser/IR architecture must allow these without assuming a permanently flat sequential list.

## 7. Expressions

The target language supports expressions such as:

```text
wait delay
if temperature > 90
```

Expression evaluation must be isolated from parsing and must not use `eval` or arbitrary JavaScript.

## 8. Capability inference

Required runtime capabilities are inferred automatically from compiled primitives.

Example:

```text
notify sound
confirm
```

may imply:

```text
audio
user-input
```

Explicit declarations are reserved for requirements that cannot be inferred.

## 9. Subprocedures

Target supports both:

1. bundled/local reusable procedures;
2. immutable external dependency by ID/version.

Alpha implements neither.

The target dependency model must avoid silently executing “latest” mutable external source.

## 10. Language versioning

Alpha may omit explicit `languageVersion` until grammar stabilizes.

Once compatibility matters, `.tickflow` frontmatter must support:

```yaml
languageVersion: 1
```

A future runtime should reject or migrate unsupported language versions explicitly rather than guessing.
