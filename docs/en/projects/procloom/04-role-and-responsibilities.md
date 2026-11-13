# Role and Responsibilities

## My role

On ProcLoom I combined the roles of product owner, systems analyst, and solution architect. My responsibility covered stating the problem, defining the requirements, designing the architecture, and organizing development with AI agents.

I decided which user tasks the product solves, what is included in the first version, and which capabilities have to be provided for later development. On that basis I formed the requirements and the architectural decisions that served as the input for the implementation that followed.

## Product analysis and requirements

My area of responsibility included:

- defining the product value: combining the instruction, the timers, and the confirmations in one executable procedure;
- describing the scenarios for creating, running, passing on, and embedding procedures;
- defining the MVP boundary and the priorities of the later stages;
- forming the business requirements, the functional and non-functional requirements, the rules, and the constraints. AI wrote up the requirements;
- agreeing the system's behavior in boundary situations: a page reload, missed notifications, pause, and confirming a step again.

## Solution architecture

I was responsible for the architectural model of the product and for consistency of the decisions across its parts.
I gave particular attention to the behavioral guarantees: a change to the source procedure must not change a run that has already started; recovery must not stand in for the user's confirmation; browser limits must be explicitly accounted for in the solution architecture.

While designing, I also took later development into account: server execution, launch through the command line (CLI), additional actions, and parallel branches. These capabilities set the extensibility requirements, and they are outside the functional scope of the MVP.

## Organizing development

I set up a process in which the requirements and the architectural decisions are passed to the developer agents through agreed plans for epics and tasks.

The process has two control points where I take part:

1. **Approval of the epic plan**, before implementation starts.
2. **Acceptance of the result**, after implementation and verification, with a separate decision on including the changes in the main branch and on publication.

Whether each point has been passed is recorded separately for each epic.

## Use of AI

AI agents were used to prepare technical materials, implement tasks, and carry out review and verification. Between the control points they could perform the agreed body of work and run correction cycles.

I set the direction of the work, the constraints, and the acceptance criteria. The agents were responsible for carrying out the tasks assigned to them within those bounds. A change to the approved architecture required a separate agreement.

A substantial part of the software implementation was done by developer agents in an agent cycle. My contribution to the project is the product and systems analysis, the architectural decisions, and the organization of the process that connects the requirements with the implementation and with checking the result.

## Documentation and presentation of the result

I was responsible for keeping the project description coherent, from the user problem and the requirements through to the architecture and the delivery boundary.

While preparing the case study, I compared the design decisions, the repository materials, and the information about the published version. Implemented capabilities, development plans, and unconfirmed check results are presented separately.

Agent reports are used as development artifacts. A successful check, acceptance of an epic, and publication of a version are separate events, and each one requires its own confirmation.
