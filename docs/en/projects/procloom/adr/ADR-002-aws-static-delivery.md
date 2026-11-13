# ADR-002: AWS static delivery with a private S3 origin

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

The execution model does not choose a vendor. The question is where to deliver the application with HTTPS, controlled origin access, and low operational cost.

## Selection criteria

Author preference for AWS; small initial traffic; managed TLS/CDN; one cloud access model; available Free Tier benefits.

## Decision

Use CloudFront in front of private S3 with Origin Access Control and ACM. Keep direct public bucket access disabled by policy. DNS may remain external. Treat eligible Free Tier allowances or credits as a budget benefit, not a runtime dependency or proof that AWS is the cheapest provider.

## Alternatives considered

Cloudflare Pages, GitHub Pages, other static hosts, or a VPS. No comparative benchmark or total-cost study is supplied.

## Rationale

The selected topology satisfies the baseline without an application server. The author identifies low initial spend and Free Tier as motivations; these do not establish the actual account eligibility.

## Trade-offs and limitations

AWS-specific delivery, IAM, caching, and certificate operations must be maintained. Free allowances depend on account/service terms; usage and retained resources can produce charges. A custom domain is not assumed free.

## Revisit conditions

Actual cost, data location, service access, or operator requirements justify migration including migration effort.
