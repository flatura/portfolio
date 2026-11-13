# ADR-016: SPA/PWA supports offline use, not durable scheduling

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Installation and cached resources can improve mobile and offline usage, but can be confused with a guarantee that a timer runs while the application is closed. The question is what the delivery shell promises.

## Selection criteria

Fast Alpha; offline survivability after caching; clear browser capability limits; no premature SSR.

## Decision

Deliver a SPA with a PWA shell for installability and cached assets. Local authoring/execution can operate after required resources are available. Do not use the service worker as a durable scheduler. Defer SSR/SEO optimization for Alpha rather than introducing a server render path without a validated need.

## Alternatives considered

Mandatory online SPA; native application first; SSR-first website; assume service-worker longevity provides scheduling. Retrospective alternatives.

## Rationale

Caching helps availability of code and assets; persisted state handles recovery. Neither makes the browser a continuously available runtime.

## Trade-offs and limitations

First load may need a network connection. Offline behavior depends on what was cached. New shell versions must remain compatible with stored execution state. Search acquisition and rich publisher landing pages may need a later rendering decision.

## Revisit conditions

Measured acquisition needs SSR, or a validated offline/background requirement needs native/hosted execution.
