# PDR-002: Open portable core and separately managed commercial services

- Decision status: Accepted in baseline; licensing implementation not verified
- Implementation status: Not verified against code
- Record type: Product/distribution decision with architectural consequences

## Context and decision question

Portability and ecosystem use conflict with treating every component as a closed hosted service. The question is which parts are distributed openly and which service capabilities are commercial.

## Selection criteria

Small validation budget, portable artifacts, and a sustainable division between local capabilities and managed services.

## Decision

Follow the baseline open-core/hosted-platform direction. DSL, parser, validator, AST/IR/compiler, runtime-core, Web Runtime, reference runner tooling, and basic embed are planned open components. Official hosted registry, Cloud Runtime orchestration, identity, private registry, commercial analytics, billing, entitlements, and managed paid embed remain a separate commercial boundary. Apache-2.0 is the baseline license direction; actual license files and ownership must be checked.

## Alternatives considered

Fully closed distribution; all service code open; source-available restrictions on self-hosting. These are retrospective comparisons, not a legal review.

## Rationale

A portable reusable core can spread independently while users pay for managed services. Source availability of internal IR does not establish stable public IR compatibility.

## Trade-offs and limitations

This is a product/distribution decision with packaging consequences. The package does not grant a license to code, prove contributor rights, or certify that repository separation has been implemented. Public client-side procedures remain inspectable; a paid iframe cannot conceal them.

## Revisit conditions

Actual customer needs, contribution arrangements, or service distribution require a revised product/license boundary.
