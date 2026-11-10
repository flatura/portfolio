# ADR-008: Versioned runtime prompts

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

Transformation quality changes more often than the application.

The question: how can AI behavior be changed and rolled back without deploying the application?

## Decision drivers

- Publishing a prompt is separate from deploying the SPA and Lambda.
- A version has an author, a status, and a path back.
- An ordinary user does not publish a prompt.
- Behavior can be checked before it becomes available to everyone.

## Decision

Prompts and the related runtime configuration are stored on the server in DynamoDB. A version is published and rolled back without redeploying the application. After a one-time bootstrap, the source of the text is the table, not a file in Git.

## Alternatives

1. A prompt baked into the build - does not fit the initial constraints.
2. One unversioned shared text - does not fit the need to improve transformation quality and develop the product.

## Rationale

A release of model behavior no longer coincides with a release of the editor. A rollback returns a previously published version and does not require a reverse code deploy. Prompts can also be checked before the results of their work become available to everyone.

## Trade-offs and limitations

- Runtime configuration becomes a production surface with its own access control.
- An old prompt version may require behavior that the current code no longer executes.
- Bad text can be published faster than code can be shipped, and rolled back just as fast.

## Revisit conditions

The transformation contract becomes a versioned code artifact, and the prompt becomes only a parameter of that contract. The contract version and the configuration then need to change together.
