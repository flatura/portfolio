# Context and Problem

## Context

Many everyday and work procedures are a sequence of actions, waits, and checks: cook a dish, do a workout, run a strictly sequential experiment, set up equipment, or carry out maintenance. The instruction or the sequence of actions is usually kept in an article, a note, or a checklist, while time is tracked with separate timers. The user has to connect timer signals with the right actions and remember which steps are already done.

The author of such an instruction needs a way to pass on not only a description of the actions, but also the order in which they are carried out: when to start the next step, how long to wait, and where a confirmation is required.

## Problem

An ordinary text instruction describes the actions and leaves control of the execution to the user. The user starts the timers, tracks progress, and decides when to move to the next step. That creates several difficulties:

- The instruction and the timers live in different places, so the connection between a wait and an action is easy to lose.
- Durations and units of time can be written ambiguously.
- After a break, the user has to reconstruct from memory which steps are done and which intervals have already elapsed.
- Moving to the next step can require a human confirmation that a separate timer does not take into account.
- Passing the instruction to another person does not give that person a ready scenario with timers and progress tracking.
- Embedding an interactive procedure in a site requires a separate implementation of the execution interface and of the exchange of events.
