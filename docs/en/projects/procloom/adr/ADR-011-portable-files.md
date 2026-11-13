# ADR-011: Portable source files exclude execution authority and secrets

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Users need an editable artifact independent of the official service. The question is what a .tickflow file represents and what authority it must not carry.

## Selection criteria

Portability; Git-friendly content; user-managed durability; no embedded ownership or credential authority.

## Decision

Export DSL source and descriptive metadata in .tickflow files. IDs and integer versions may be optional. Treat declared author metadata as unverified. Exclude ACL/RBAC, billing entitlements, verified ownership, secret values, and active execution authority. The baseline allows overwriting a local current file and incrementing version metadata; this is not historical version storage.

## Alternatives considered

Compiled-IR-only export; proprietary registry-only documents; a file containing credentials/ACLs and progress. Retrospective comparisons.

## Rationale

Portable source remains usable without the official registry while access policy stays with the system enforcing it.

## Trade-offs and limitations

Exported files can be copied and edited. Local author/version fields cannot prove authenticity. File durability is managed by the user, and importing source does not resume someone else's execution.

## Revisit conditions

Verified provenance, migrations, or private dependency distribution justify an explicit format/version extension.
