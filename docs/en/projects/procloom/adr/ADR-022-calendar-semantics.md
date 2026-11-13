# ADR-022: Reserve distinct semantics for calendar and recurring schedules

- Decision status: Accepted
- Implementation status: Not verified against code; outside Alpha by baseline

## Context and decision question

Relative waiting, calendar instants, and recurrence behave differently under Pause and missed time. The question is how to avoid conflating them when the language expands.

## Selection criteria

Deterministic time meaning; bounded catch-up; explicit timezone; no premature scheduler implementation.

## Decision

For the target model, distinguish DELAY, WALL_CLOCK, and RECURRENCE. Freeze relative wait during Pause but do not shift resolved calendar targets or recurrence schedules. Fix an IANA timezone at execution Start. Coalesce missed recurring occurrences rather than producing an unbounded backlog. Define semantics before at/every grammar. Neither at nor every is delivered in baseline Alpha.

## Alternatives considered

Model recurrence as repeat + wait; shift every schedule by paused duration; emit every missed occurrence on resume. Retrospective alternatives.

## Rationale

Different timing intent needs different persisted state. A bounded missed-event policy avoids an alert storm without changing a relative wait into a calendar schedule.

## Trade-offs and limitations

Target semantics require explicit handling of ambiguity, timezone transitions, and clock changes. Examples in the baseline are design examples, not a valid current parser contract.

## Revisit conditions

Discovery for actual at/every procedures establishes requirements or reveals conflicts in the proposed rules.
