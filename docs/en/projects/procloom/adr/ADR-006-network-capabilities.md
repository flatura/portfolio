# ADR-006: Keep ping out of Web Runtime and reject unsupported capabilities

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

The same procedure must not acquire different business meaning on different runtimes. The author also requires ping to be restricted to non-browser runners. The question is how network actions cross runtime boundaries.

## Selection criteria

Explicit capability contracts; browser sandbox constraints; network abuse control; portable semantics.

## Decision

Do not implement raw ICMP ping in Web Runtime and do not emulate it with fetch, image loading, or WebSocket timing. A future ping capability is eligible only for CLI/Desktop or Hosted execution after its permissions and semantics are designed. This is not approval to ship such a command. Keep HTTP outside Alpha; infer required capabilities and reject unsupported execution explicitly.

## Alternatives considered

Pretend an HTTP probe is ICMP ping; add a public server proxy for every browser request; define a separate explicit HTTP-health-check operation later. No implementation trial is recorded.

## Rationale

A reachability check over one protocol is not interchangeable with another. Runtime capability boundaries prevent a browser limitation from silently changing the procedure.

## Trade-offs and limitations

Web users cannot run procedures requiring ping. A future native/server probe creates network-scanning and access-control obligations. A CLI runtime is not evidenced by the baseline.

## Revisit conditions

A validated procedure requires network checks and a reviewed runtime-specific policy is available.
