# ADR-017: A modular TypeScript application with a UI-independent runtime

- Decision status: Accepted
- Implementation status: Not verified against code

## Context and decision question

Language tooling, state transitions, browser services, and UI have different responsibilities. The question is how to separate them without distributed-service overhead for a solo Alpha.

## Selection criteria

One implementation language; testable semantics; small deployment footprint; future runtime adapters.

## Decision

Use TypeScript for Alpha, React + Vite for the frontend, and module/package boundaries for language, compiler, runtime-core, browser adapter, persistence, and embed. Keep runtime-core independent of React. Prefer a modular monorepo/application over microservices. The baseline package tree is suggested, not an assertion of actual paths.

## Alternatives considered

Microservices; runtime logic embedded in React components; separate Java backend; an unstructured frontend. Alternatives are retrospective, not performance comparisons.

## Rationale

Local modularity provides boundaries without deploying a separate service for every concern, and leaves a usable core for future adapters.

## Trade-offs and limitations

Package boundaries require dependency discipline. TypeScript does not validate untrusted runtime data automatically. Browser and cloud adapters may need different libraries despite sharing language and semantics.

## Revisit conditions

Independent scaling, teams, or deployment constraints demonstrate a distributed boundary is worth its cost.
