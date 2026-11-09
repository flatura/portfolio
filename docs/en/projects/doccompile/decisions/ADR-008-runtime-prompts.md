# ADR-008: Versioned runtime prompts

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-006](ADR-006-cognito.md), [ADR-007](ADR-007-credits.md), [ADR-009](ADR-009-harness.md)

## Context and decision question

Transformation quality changes more often than the application. If the prompt text is compiled into the SPA or Lambda build, a change in model behavior requires the same release as a change to the editor.

The question: how can AI behavior change and be rolled back without shipping the application?

## Decision drivers

- Publishing a prompt is separate from deploying the SPA and Lambda.
- A version has an author, a status, and a way back.
- An ordinary user does not publish a prompt.
- Behavior can be tried before it is available to everyone.

## Decision

Prompts and the related runtime configuration are stored server-side in DynamoDB. A version is published and rolled back without redeploying the application. After a one-time bootstrap, the table is the source of the text, not the file in Git.

## Alternatives considered

The record names two options that were not chosen: a prompt compiled into the build, and one unversioned shared text. No comparison of storage schemes is recorded.

## Rationale

A release of model behavior no longer coincides with a release of the editor. Rollback returns a previously published version and does not require deploying the code backwards.

## Consequences

- Runtime configuration becomes a production surface with its own access control.
- An old prompt version can require behavior the current code no longer executes.
- A bad text can be published faster than code can be shipped, and rolled back just as fast.

## Mitigations and implementation gaps

- Draft, publish, archiving the previous published version, and rollback are implemented. Rollback writes a new published version with the content of the selected older one. See `backend/src/persistence/dynamoPromptRepository.ts` and `backend/src/functions/admin-api/promptHandlers.ts`.
- Publish and rollback require a role of at least `ADMIN`. Prompt bootstrap requires `SUPER_ADMIN`. Implemented.
- The initial texts live in `backend/src/domain/promptSeeds/` and enter the table only through bootstrap. Git does not publish them after that.
- Compiler availability `PUBLIC` / `INTERNAL` / `DISABLED` is stored in runtime configuration. `INTERNAL` is visible and runnable for `ADMIN` and `SUPER_ADMIN`. That publication lifecycle is implemented, not only a target.
- Prompt keys remain per type: `transform.adr`, `transform.requirements`, `transform.system-design`, and `transform.cv`. There is no shared Compiler contract substituted into one Harness. That boundary is [ADR-009](ADR-009-harness.md).

## Revisit conditions

The transformation contract becomes a versioned code artifact, and the prompt becomes only a parameter of it. Contract and configuration versions then have to change together.

## References

- [`backend/src/persistence/dynamoPromptRepository.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/persistence/dynamoPromptRepository.ts)
- [`backend/src/functions/admin-api/promptHandlers.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/functions/admin-api/promptHandlers.ts)
- [`backend/src/domain/compiler.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/compiler.ts)
- [`backend/src/domain/promptSeeds/index.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/promptSeeds/index.ts)
