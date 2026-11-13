# ADR-009: Sound is a best-effort supplement to durable visual notifications

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

A timer product needs noticeable alerts, but browsers and users control audio permissions and muting. The question is whether successful procedure execution depends on audible playback.

## Selection criteria

Accessibility; user control; multi-tab behavior; no false guarantee of an alarm.

## Decision

Complete notify without waiting for an audible result. Preserve its visual/history representation and request sound only through the eligible effect owner when permitted. Treat blocked, muted, or unavailable audio as a degraded channel rather than successful audible delivery. Do not duplicate sound across tabs to work around browser mute controls.

## Alternatives considered

Audio-only notification; fail execution when audio is blocked; make all tabs play; use a mandatory native/hosted alarm service. Retrospective alternatives.

## Rationale

A procedural transition and a browser sound are different outcomes. Visual history and recovery remain useful even when sound cannot play.

## Trade-offs and limitations

Users may miss a live alert. Autoplay policies can require interaction and a muted tab may not expose a reliable signal. Background/browser-closed alerting is outside Web Alpha guarantees.

## Revisit conditions

A validated use case requires guaranteed external notification and accepts a separately designed delivery channel.
