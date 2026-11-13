# Domain Model

## 1. Core concepts

```mermaid
classDiagram
    class Procedure {
      +UUID? id
      +string title
      +int? version
      +string source
      +Metadata metadata
    }

    class ProcedureVersion {
      +UUID procedureId
      +int versionNumber
      +string source
      +Instant createdAt
    }

    class CompiledProcedure {
      +IR ir
      +CapabilitySet requiredCapabilities
    }

    class Execution {
      +UUID id
      +ExecutionStatus status
      +ProcedureSnapshot snapshot
      +ExecutionContext context
      +Instant createdAt
      +Instant? completedAt
    }

    class ExecutionBranch {
      +UUID id
      +BranchStatus status
      +InstructionPointer pointer
      +TemporalState? temporalState
    }

    class RuntimeEnvironment {
      +EnvironmentVariables env
      +SecretBindings secrets
      +RuntimeCapabilities capabilities
    }

    Procedure "1" --> "0..*" ProcedureVersion
    ProcedureVersion --> CompiledProcedure
    Execution --> ProcedureVersion : logical source
    Execution --> CompiledProcedure : immutable snapshot
    Execution "1" --> "1..*" ExecutionBranch
    Execution --> RuntimeEnvironment
```

## 2. Procedure

A Procedure is the logical identity of a reusable executable procedure.

For Alpha, a `.tickflow` file may contain:

- optional stable UUID;
- optional integer version;
- title;
- descriptive metadata;
- declared author metadata;
- language version later;
- DSL source.

The author field inside frontmatter is **declared metadata**, not verified identity.

Ownership and verified authorship belong to the future Registry.

## 3. ProcedureVersion

Hosted target model:

```text
Procedure
  id = stable identity

ProcedureVersion
  procedureId
  versionNumber
  source
  createdAt
```

ProcedureVersion is immutable.

Publishing a modified procedure creates a new version.

Alpha local files do not retain historical versions; saving overwrites the local current file and increments version metadata if present.

## 4. Execution

Execution is a concrete run of one immutable procedure snapshot.

Creation:

```text
Procedure source
   ↓ compile
CompiledProcedure
   ↓ Start
immutable ProcedureSnapshot
   ↓
Execution
```

Editing the source never changes an already-started Execution.

Restart creates a new Execution ID.

Stopping an Execution sets `CANCELLED`; it cannot be resumed.

## 5. ExecutionBranch

The target execution model supports multiple branches even though Alpha creates only one root branch.

This prevents the domain model from assuming strict sequentiality.

Target parallel structure:

```text
Execution
  ├─ Branch A
  ├─ Branch B
  └─ Branch C
```

Initial join policy for future `parallel` is `ALL`.

No CountDownLatch-like DSL primitive is included. If cross-branch synchronization becomes necessary, domain-level `signal/await` or barrier constructs should be evaluated from real use cases.

## 6. Variables and bindings

Four distinct concepts:

### Constant

Defined in source and immutable.

### Parameter

Provided before Start and frozen into the Execution snapshot.

### Variable

Mutable execution state.

### Environment

Runtime-provided binding independent of procedure source.

Environment changes affect only steps that resolve the value **after** the change.

A value is resolved once when a step is activated. Active step semantics do not change retroactively.

### Secret

Runtime-managed credential binding.

A procedure can reference a secret name but must never contain or export the secret value.

Secret values are write-only from normal product UI/API perspective.

## 7. Permissions and ownership

Not part of `.tickflow`.

Future Registry stores:

- owner;
- ACL/RBAC;
- publish state;
- verified author;
- billing entitlement;
- visibility.

The portable file remains independent of Registry access controls.
