# ADR-005: Terraform for AWS infrastructure changes

- Decision status: Accepted
- Implementation status: Implemented
- Decision date: Unknown
- Related records: [ADR-003](ADR-003-serverless.md), [ADR-004](ADR-004-aws.md)

## Context and decision question

[ADR-004](ADR-004-aws.md) selects AWS. The remaining question is how its resources are created, changed, and rebuilt.

Production has to be reproducible from code. A change needs history, a review before it is applied, and independence from repeating the same console clicks.

## Decision drivers

- Configuration is stored in Git.
- The intended operations are visible before they are applied.
- CI does not store standing AWS keys.
- The resources that Terraform and CI themselves depend on are a separate bootstrap.

## Decision

Terraform describes the production AWS infrastructure. The configuration lives in Git. Routine applies go through GitHub Actions with OIDC.

Terraform is the tool. AWS resources are described by the `hashicorp/aws` provider. Choosing Terraform does not make those resources portable to another cloud.

The resources required by state and CI themselves are created by a separate bootstrap and are not applied by GitHub Actions.

## Alternatives considered

- The AWS console. It does not give reproducibility from Git or a view of the change before it is applied.
- CloudFormation. The record calls it an acceptable AWS-native option. Terraform was chosen for the current infrastructure. No comparative run is recorded.
- AWS CDK. Describing infrastructure in the application language was not a requirement.
- Pulumi. The record does not establish a benefit of programmatic description that would justify another tool. No trial is recorded.

## Rationale

A declarative description matches the size of the current infrastructure. `terraform plan` shows the intended operations before they are applied. A commit ties a resource change to its text.

## Consequences

- Terraform state has to be stored, access-controlled, and recoverable. It can contain sensitive values.
- Support for new AWS capabilities depends on the `hashicorp/aws` provider version, not on a "Terraform provider" as if Terraform were the cloud.
- A manual console change drifts from the code until it is written back.
- An apply error can affect several related resources.
- Rebuilding resources from code does not restore data in DynamoDB and S3.

## Mitigations and implementation gaps

- The main stack remote backend is S3, encryption is on, state-bucket versioning is on, and locking is `use_lockfile`, not a DynamoDB lock table. Implemented. See `infra/versions.tf` and `infra/bootstrap/state.tf`.
- Bootstrap keeps local state on the operator machine and is not applied by CI. That is a recorded boundary, not a temporary gap. See `infra/bootstrap/versions.tf`.
- A pull request runs `terraform plan`. Apply is a separate `workflow_dispatch` with the `production-infra` environment; the plan is built again before `apply`. Implemented. See `.github/workflows/terraform.yml`.
- CI assumes roles through OIDC. Trust is limited by `aud`, `sub`, and `job_workflow_ref`. The workflows contain no standing AWS keys. Implemented. See `infra/bootstrap/iam.tf`.
- Versions are pinned: Terraform `>= 1.13.0, < 2.0.0`, CI uses `1.15.8`; provider `hashicorp/aws` `~> 6.58`.
- DNS for `doccompile.com` stays at the registrar. The ACM certificate is passed by ARN and Terraform does not create it. Secret values are not written into state. Those are boundaries of what is described, not a rejection of the tool.

## Revisit conditions

Limitations of Terraform, or of support for the required resources, create a standing cost that another infrastructure-description tool reduces once migration cost is included.

## References

- [`infra/versions.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/versions.tf)
- [`infra/bootstrap/state.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/bootstrap/state.tf)
- [`infra/bootstrap/iam.tf`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/bootstrap/iam.tf)
- [`.github/workflows/terraform.yml`](https://github.com/flatura/doc_forge/blob/c67b4a7/.github/workflows/terraform.yml)
- [`infra/README.md`](https://github.com/flatura/doc_forge/blob/c67b4a7/infra/README.md)
