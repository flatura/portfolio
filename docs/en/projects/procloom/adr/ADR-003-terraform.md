# ADR-003: Terraform for reproducible infrastructure lifecycle

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

The selected resources must be deployable again without reconstructing console clicks. The question is how to describe and control creation, change, and retirement.

## Selection criteria

Repeatability; version history; inspectable changes; safe teardown; manageable bootstrap/state.

## Decision

Describe AWS resources with Terraform and the AWS provider, storing configuration in Git. Cover static delivery, policies, IAM, and applicable certificate/domain bindings. Make bootstrap and externally managed prerequisites explicit rather than promising one-command recreation of everything.

## Alternatives considered

Console-only management; CloudFormation; AWS CDK; Pulumi. These are retrospective alternatives with no supplied comparative spike.

## Rationale

A declarative graph supports reviewing intended changes and reproducing infrastructure. Terraform is the IaC tool, not the cloud provider, and does not make AWS resource definitions cloud-agnostic.

## Trade-offs and limitations

State becomes sensitive operational data. Drift, partial apply, orphaned resources, and destructive plans remain possible. Recreating infrastructure does not restore procedure files, logs, or future service data.

## Revisit conditions

The tool cannot express required resources reliably or its maintenance cost exceeds an alternative including migration.
