# Product Scope

## 1. Product definition

TickFlow is a platform for authoring, running, sharing, and embedding executable procedures.

The central concept is **Procedure**, not Timer, Workflow, Job, or Automation.

A procedure is a portable artifact that describes a sequence of human and time-based steps which can be executed by one of several runtimes.

## 2. Primary actors

### Alpha

1. **Author / power user**
   - writes DSL;
   - runs procedures;
   - saves `.tickflow`;
   - shares via URL;
   - embeds via iframe.

2. **Consumer**
   - opens a shared procedure;
   - executes it without knowing DSL;
   - receives notifications and countdowns;
   - confirms blocking human steps.

3. **Technical user**
   - inspects source;
   - adapts/forks source manually;
   - later becomes the initial audience for OSS runtime tooling.

### Later

- Publisher
- Creator
- Business operator
- Registry user
- Hosted Runtime user
- Enterprise administrator

## 3. Initial market validation scenario

First B2B validation:

```text
Existing cooking article
        ↓
Embedded “Run steak procedure”
        ↓
Anonymous visitor
        ↓
Timed interactive execution
        ↓
Host page receives execution.completed
```

Cooking is a showcase, not a commitment to cooking as the final vertical.

## 4. Product boundaries

TickFlow does:

- describe procedures;
- execute procedures deterministically;
- involve humans in execution;
- support temporal behavior;
- share portable procedure artifacts;
- embed execution in external products.

TickFlow does not aim to become:

- Cron replacement;
- generic automation platform;
- ETL platform;
- CI/CD engine;
- arbitrary shell runner;
- general-purpose workflow/BPM suite;
- Temporal/n8n competitor.

A future machine-action primitive is accepted only when it supports a procedure involving human/time/runtime interaction.

## 5. Alpha scope

### In

- Web Runtime
- local execution
- multiple local executions
- DSL editor
- local recovery
- URL sharing
- portable file
- iframe embed
- UI notifications + sound
- blocking confirm
- countdown wait
- PWA shell

### Out

- user accounts
- registry backend
- private procedures
- hosted execution
- billing
- AI
- public community
- visual builder
- parallel execution syntax
- branching syntax
- HTTP actions
- calendar/recurring scheduler implementation

## 6. Alpha exit hypothesis

The product must demonstrate that a user can:

1. write a procedure;
2. run it;
3. leave or suspend the browser;
4. recover execution correctly;
5. share the procedure without backend storage;
6. open the same procedure on another device;
7. embed the same procedure into an external page;
8. receive execution events from the embed.

## 7. Commercial direction

Target model:

```text
Free:
portable format
local execution
public/basic embed
OSS core

Paid:
hosted registry
private procedures
managed embed
analytics
branding
Cloud Runtime
execution history
business controls
```

The first monetization candidate is managed Publisher Embed, not consumer timer subscription.
