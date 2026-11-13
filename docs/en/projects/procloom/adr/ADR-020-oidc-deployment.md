# ADR-020: Short-lived OIDC identity for deployment automation

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Deployment needs cloud permissions but storing permanent AWS keys in GitHub creates a separate long-lived credential lifecycle. The question is how automation authenticates.

## Selection criteria

Least privilege; short-lived credentials; reproducible deployment; no standing deploy keys.

## Decision

Use GitHub Actions with AWS OIDC role assumption for deployment. Limit the role to required artifact and delivery operations. Keep infrastructure identity and bootstrap responsibilities explicit; the baseline does not require that every application deploy perform a Terraform apply.

## Alternatives considered

Long-lived AWS keys in GitHub secrets; manual console upload; another workload identity provider. Retrospective alternatives.

## Rationale

Federated temporary credentials remove a stored deploy key while keeping access policies reviewable.

## Trade-offs and limitations

The trust policy and workflow are security boundaries. An overly broad subject/audience policy can defeat the intended benefit. Removing long-lived deploy keys does not secure every dependency or build artifact.

## Revisit conditions

Repository ownership, CI provider, deployment environments, or required permissions change.
