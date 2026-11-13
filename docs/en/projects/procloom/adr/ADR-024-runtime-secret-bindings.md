# ADR-024: Keep secrets and permissions outside portable procedures

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Portable source is copied, embedded, and inspectable. The question is where future integration credentials and access authority belong.

## Selection criteria

No credential export; separate content from authority; runtime-specific permissions.

## Decision

Never store or export secret values in .tickflow. Future procedures may reference secret names resolved through controlled runtime bindings. Normal product UI/API must not read stored secret values back. Web Runtime must not interpolate protected credentials into browser-executable source. Keep ownership, ACLs, verified authorship, and entitlements in the enforcing registry/runtime, not file metadata.

## Alternatives considered

Credentials in frontmatter; obfuscate secrets inside IR; reuse publisher public keys as server credentials; explicit runtime bindings. Retrospective alternatives.

## Rationale

Portable content cannot enforce its own confidentiality or access policy. A browser recipient can inspect everything necessary to execute locally.

## Trade-offs and limitations

Protected integrations are outside Web Alpha. Future Hosted/Desktop secret stores require their own administration and threat model. Confidential procedure content and credential secrecy are distinct requirements.

## Revisit conditions

A concrete integration needs credentials; review storage, resolution, revocation, logging, and output exposure together.
