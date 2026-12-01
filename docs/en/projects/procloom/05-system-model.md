# System Model { #system-model }

## Domain Model

ProcLoom executes procedures: text-based instructions containing messages, waits, and user confirmations.

```mermaid
erDiagram
    EXECUTION ||--|| SNAPSHOT : "uses"
    SNAPSHOT ||--o{ STEP : "contains"
    EXECUTION ||--|{ BRANCH : "contains"
    BRANCH ||--o| WAIT_STATE : "has"
    BRANCH ||--o{ NOTIFICATION : "produces"
    STEP ||--o{ NOTIFICATION : "generates"
```

The diagram shows logical relationships, not a table structure. In Alpha, each run contains exactly one branch.

### Execution Invariants

- Editing a draft does not affect an existing run.
- A message is displayed without blocking execution.
- A wait delays progression for the specified duration.
- Confirmation requires an explicit user action.
- Pausing preserves the remaining wait duration.
- Reloading restores saved progress. Elapsed waits are accounted for, but confirmations are never performed automatically.
- Missed messages are added to the history without replaying their sounds.
- Sharing a procedure through a link or file does not transfer run state.

### Storage and Recovery

Drafts and runs are stored locally in the browser. Reloading the page preserves them; clearing site data removes them.

A closed page does not execute a procedure. When the user returns, the application accounts for elapsed time and restores execution up to the next pending wait, confirmation, blocked step, or completion.

## Procedure Language

Procedures are written in `.tickflow` files. Keywords are in English; titles and messages may be in any language.

Alpha supports three commands: `notify`, `wait`, and `confirm`.

### Document Structure

A procedure starts with `@procedure` and ends with `@end`. The title is enclosed in double quotes.

```text
@procedure "Example"
notify "Procedure started"
@end
```

One document contains one procedure. Value declarations appear after the header and before the first step.

### Message: notify

Displays a message, adds it to the history, and continues execution.

```text
notify "Start cooking"
```

The `sound` suffix requests an audible signal:

```text
notify "Turn the steak" sound
```

If audio is unavailable, the message is still displayed and execution continues.

A string parameter or environment value can be used instead of a string literal:

```text
notify message
notify env.finishMessage
```

### Wait: wait

Pauses branch progression for the specified interval.

```text
wait 2
wait 30s
wait 250ms
wait 1h
```

| Notation | Meaning |
|---|---|
| `250ms` | 250 milliseconds |
| `30s` | 30 seconds |
| `2m` | 2 minutes |
| `1h` | 1 hour |
| `2` in a `wait` command | 2 minutes |

There is no space between the number and the time-unit suffix.

A fractional duration is allowed if it represents a whole number of milliseconds:

```text
wait 0.1m
```

This waits for 6 seconds.

Negative durations, submillisecond values, and values outside the supported technical range are rejected. A zero duration introduces no delay.

A wait can reference a value of type `duration`:

```text
wait delay
wait env.extraDelay
```

The rule “a number without a suffix means minutes” applies to a literal in a `wait` command. It does not automatically apply to references to values of type `number`.

The remaining wait duration does not decrease while paused. For example, if three minutes of a ten-minute wait have elapsed, seven minutes remain after resuming.

### Confirmation: confirm

Displays a message and waits for explicit user confirmation.

```text
confirm "Remove the steak from the pan"
```

A string value can also be used:

```text
confirm env.finishMessage
```

Elapsed time, a page reload, or run recovery does not replace confirmation. Confirming an already completed step again does not advance the procedure.

### Metadata

An optional metadata block, or frontmatter, may appear before the procedure.

| Field | Purpose |
|---|---|
| `id` | Procedure identifier |
| `version` | Procedure version |
| `author` | Author name |
| `description` | Description |

An empty metadata block is allowed. The author name does not verify identity or grant access rights.

`languageVersion` is not supported in Alpha. Ownership and access-control metadata are also excluded from the portable document.

### Data Types

| Type | Purpose | Example value |
|---|---|---|
| `string` | Text | `"Ready"` |
| `number` | Number | `5` |
| `boolean` | Boolean value | True or false |
| `duration` | Duration | `5s` |

Numbers and durations are distinct types. A value of type `number` does not automatically become a duration.

### Value Declarations

All declarations share one namespace: a name cannot be redeclared as a parameter, variable, or value of another category.

| Keyword | Purpose | When the value is resolved |
|---|---|---|
| `const` | Immutable constant | During procedure preparation |
| `parameter` | Input parameter | Before the run starts |
| `variable` | Run state value | Initial value during preparation; stored in the run |
| `env` | Non-secret environment value | When the step using it is activated |

Parameter defaults and variable initial values are specified as literals. Alpha does not support expressions for calculating them.

#### Parameters

A parameter allows the same procedure to be used with different inputs.

```text
parameter message: string = "Ready"
parameter delay: duration = 5s
```

Steps reference a parameter by name, without quotes:

```text
notify message
wait delay
```

Values are resolved before execution and fixed for that run. Required parameters without defaults must be supplied before starting.

#### Environment Values

An environment declaration specifies a name and a type:

```text
env finishMessage: string
env extraDelay: duration
```

References use the `env.` prefix:

```text
wait env.extraDelay
confirm env.finishMessage
```

The value is resolved when the step is activated. If it is missing or has the wrong type, the step is blocked. Once the value is corrected, activation of the same step can be retried.

Changing the environment does not affect an already activated step; subsequent steps may use the new value.

#### Constants and Variables

`const` defines a fixed value supplied by the author. During procedure preparation, it is substituted into the steps that reference it.

`variable` declares a run state value. Alpha has no commands for changing variables, so a declaration does not imply support for assignments.

The available reference does not specify the exact syntax of `const` and `variable`. Their syntax must be checked against the language grammar before adding copyable examples.

### Complete Example

```text
@procedure "Steak"

parameter turnMessage: string = "Turn the steak"
parameter cookingTime: duration = 2m

notify "Put the steak in the pan"
wait cookingTime
notify turnMessage sound
wait cookingTime
confirm "Remove the steak from the pan"
notify "Procedure completed"

@end
```

Before starting, the user can change the message and duration. Once execution begins, these parameters are fixed for the run.

The procedure waits for the specified interval twice. The final message appears only after user confirmation.

### Environment Example

```text
@procedure "Wait with confirmation"

env finishMessage: string
env extraDelay: duration

notify "Waiting started"
wait env.extraDelay
confirm env.finishMessage

@end
```

Environment values are supplied separately from the source text. Missing values are detected when the corresponding step is activated.

### MVP Limitations

A reserved keyword does not imply an implemented capability. In particular, a `secret` declaration is rejected.

The maximum source size is 100,000 UTF-8 bytes. Parsing complexity and diagnostic output are also limited: up to 10,000 syntax-tree nodes and up to 100 diagnostic messages.

A procedure is shared as readable source text. Everything written in it, including default values and metadata, is accessible to the recipient.

### Reference Completeness

This section describes all MVP value categories and commands confirmed by the available materials.

A complete normative specification additionally requires the exact grammar for:

- `const` and `variable` declarations;
- the metadata block;
- boolean literals;
- comments, string escaping, and valid identifiers.

Until checked against the grammar, these forms must not be inferred by analogy with other languages.

## Run Controls

Application controls are not DSL instructions.

| Action | Purpose |
|---|---|
| Start | Begin a prepared run |
| Pause | Stop progression and preserve the remaining wait duration |
| Resume | Continue a paused run |
| Confirm | Complete the current confirmation step |
| Cancel | Terminate an unfinished run |
| Retry | Reactivate a blocked step after its cause has been resolved |

The system advances through steps automatically. The user controls the run through the interface, while the procedure defines the sequence of actions.