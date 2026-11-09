# ADR-006: Cognito for authentication

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-003](ADR-003-serverless.md), [ADR-004](ADR-004-aws.md), [ADR-008](ADR-008-runtime-prompts.md)

## Context and decision question

SaaS operations need registration, a session, and a distinction between an ordinary user and an administrator. A custom identity platform for that scope is a separate product.

The question: who issues and checks the session on authenticated routes?

## Decision drivers

- Registration and account recovery should not be a hand-built stack.
- The local editor stays usable without sign-in.
- An administrator role cannot be treated as proved merely because the client displayed it.

## Decision

Amazon Cognito is the identity provider for authenticated routes. The roles `USER`, `ADMIN`, and `SUPER_ADMIN` are stored on the DynamoDB profile and checked again on the server. Those roles are not in the Cognito token.

## Alternatives considered

The record names Auth0, custom JWT issuance, and Firebase Auth. They were not chosen. No trial, price comparison, or enterprise-scenario test is recorded.

## Rationale

Identity stays in the same AWS account as the API. The HTTP API JWT authorizer checks that the token was issued for this client. A separate identity vendor is not added for a small contour.

## Consequences

- Sign-in UI, quotas, and mail constraints come from Cognito and the chosen mail sender.
- This decision does not build multi-region identity.
- Replacing the identity provider means replacing the authorizer and the sign-in client.

## Mitigations and implementation gaps

- The Cognito user pool, the public SPA client, and the HTTP API JWT authorizer are implemented. See `infra/auth.tf` and `infra/api.tf`.
- The server checks the role again. Implemented. The role source is `User.roles` in DynamoDB. `admin-api` rejects an insufficient role with `FORBIDDEN_ROLE`. The first `SUPER_ADMIN` is written to the profile from a separate bootstrap list of `sub` values, and that list does not itself authorize requests. See `backend/src/domain/roles.ts`.
- Local editing, preview, and PDF without sign-in are implemented.
- Authentication mail goes through a CustomEmailSender and Resend, not the earlier SES path. That is a delivery detail, not a change of identity provider.

## Revisit conditions

An identity requirement appears that Cognito does not meet in this contour, and the cost of another provider is justified by that requirement.

## References

- [`infra/auth.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/auth.tf)
- [`infra/api.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/api.tf)
- [`backend/src/domain/roles.ts`](https://github.com/flatura/doc_forge/blob/c67b4a7/backend/src/domain/roles.ts)
- [`README.md`](https://github.com/flatura/doc_forge/blob/c67b4a7/README.md) — roles and the local mode.
