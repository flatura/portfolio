# AWS Alpha Topology

## 1. Baseline

```mermaid
flowchart TB
    DNS[DNS / Route 53 or external DNS]
    ACM[ACM Certificate\nus-east-1 for CloudFront]
    CF[CloudFront]
    S3[Private S3 Static Bucket]
    OAC[Origin Access Control]
    GH[GitHub Actions]
    OIDC[AWS OIDC Role]
    TF[Terraform State S3]

    DNS --> CF
    ACM --> CF
    CF --> OAC
    OAC --> S3
    GH --> OIDC
    OIDC --> S3
    OIDC --> CF
    GH --> TF
```

## 2. No VPS in Alpha

No application VPS is required.

No Lambda is required for core Alpha execution.

No Cognito is required.

No database is required.

## 3. Terraform

Terraform owns:

- S3 static bucket;
- CloudFront distribution;
- OAC;
- ACM certificate/domain bindings where applicable;
- cache/security headers policies;
- deployment IAM role;
- remote state/bootstrap after initial setup;
- later telemetry endpoint resources.

## 4. CI/CD

Preferred:

```text
GitHub Actions
  ↓ OIDC
AWS deploy role
  ↓
build
  ↓
S3 sync
  ↓
CloudFront invalidation if required
```

No long-lived AWS access key in GitHub secrets.

## 5. Security headers

Baseline:

- CSP;
- HSTS after domain is stable;
- X-Content-Type-Options;
- Referrer-Policy;
- Permissions-Policy as appropriate;
- frame policy designed intentionally because TickFlow must support embedding.

Do not use a blanket `X-Frame-Options: DENY` for the embed application.

## 6. Cost posture

Static S3 + CloudFront is expected to have negligible fixed cost at Alpha traffic.

Avoid Secrets Manager in Alpha because no backend secret-dependent capability exists yet.

## 7. Hosted evolution hypothesis

When validated:

```text
CloudFront/S3
+
API Gateway HTTP API
+
Lambda
+
DynamoDB
+
AWS scheduler primitive / event scheduling
```

This remains a hypothesis until Hosted Runtime Discovery.

Do not choose Step Functions solely because another project used it successfully.

The persisted state-machine semantics should drive the Hosted implementation choice.
