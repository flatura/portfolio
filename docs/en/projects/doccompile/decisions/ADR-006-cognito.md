# ADR-006: Cognito for authentication

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

SaaS operations need registration, a session, and a distinction between an ordinary user and an administrator. A custom identity platform for this volume is a separate product.

The question: who issues and checks the session for authenticated routes?

## Selection criteria

- Registration and access recovery must not be a homegrown stack.
- The local editor stays available without sign-in.
- Administrator roles cannot be treated as proven only because the client displayed them.

## Decision

Amazon Cognito is the authentication provider for authenticated routes. The roles `USER`, `ADMIN`, and `SUPER_ADMIN` are stored in the DynamoDB profile and checked again by the server. Those roles are not in the Cognito token.

## Alternatives

1. Auth0 - does not fit the project constraints.
2. Issuing JWTs in-house - does not fit the team's constraints.
3. Firebase Auth - does not fit the team's constraints.

## Rationale

Authentication stays in the same AWS account as the API. The HTTP API JWT authorizer checks that the token was issued. A separate identity vendor is not added for a small contour.

## Trade-offs and limitations

- Limits of the sign-in UI, quotas, and email are set by Cognito and the chosen mail sender.
- Multi-region authentication is not built by this decision.
- Changing the authentication provider requires replacing the authorizer and the sign-in client.

## Revisit conditions

An identity requirement appears that Cognito does not meet in this contour, and the cost of another provider is justified by that requirement.
