# ADR-005: Terraform for changes to AWS infrastructure

- Decision status: Accepted
- Implementation status: Implemented

## Context and decision question

[ADR-004](ADR-004-aws.md) selects AWS. The remaining question is how to create, change, and restore its resources.

Production must be reproducible from code. A change must have a history, allow review before it is applied, and not depend on clicking the same settings again in the console.

## Selection criteria

- Configuration is stored in Git.
- The plan of operations is visible before a change.
- CI does not store standing AWS keys.
- Resources without which Terraform itself and CI do not work are split out into a separate bootstrap.

## Decision

Terraform describes the production AWS infrastructure. The configuration lives in Git. The regular apply path goes through GitHub Actions with OIDC.

Terraform here is a tool. AWS resources are described by the `hashicorp/aws` provider. Choosing Terraform does not make those resources portable to another cloud.

Resources required by the state itself and by CI are created by a separate bootstrap and are not applied from GitHub Actions.

## Alternatives

- The AWS console. It does not give reproducibility from Git or a review of changes before they are applied.
- CloudFormation. Does not fit the team's constraints.
- AWS CDK. Does not fit the team's constraints.
- Pulumi. Does not fit the team's constraints.

## Rationale

A declarative description matches the size of the current infrastructure. The team already has experience with Terraform and sees no benefit in moving to other tools.

## Trade-offs and limitations

- Terraform state must be stored, access to it must be limited, and it must be possible to restore it. It can contain sensitive values.
- Support for new AWS capabilities depends on the version of the `hashicorp/aws` provider, not on "the Terraform provider".
- A manual change in the console diverges from the code until it is brought back.
- An apply error can affect several related resources.
- Restoring resources from code does not restore data in DynamoDB and S3.

## Revisit conditions

Limitations of Terraform, or of support for the required resources, create a sustained cost that another infrastructure-description tool reduces once migration cost is included.
