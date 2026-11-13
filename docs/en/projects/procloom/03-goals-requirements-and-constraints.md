# Goals, Requirements, and Constraints

## Business goals

- **GOAL-001. Reduce the user's effort when carrying out timed procedures.**
  Reduce the need to switch between the instruction, the timers, and notes about completed actions.
  Metric: the number of manual actions spent organizing the execution of one procedure.

- **GOAL-002. Make procedure execution more consistent.**
  Reduce the chance of skipped steps and of moving early to actions that require the previous stage to be finished.
  Metric: the share of user runs with no skipped required actions, determined when user scenarios are checked.

- **GOAL-003. Make interactive instructions easier to distribute.**
  Give authors a way to pass finished procedures to users and to place them on sites without building a separate interface for each instruction.
  Metric: the time from preparing a procedure until it is passed on or published.

## Business requirements

- **BR-001. A single instruction for execution.**
  The user must receive the actions, the wait intervals, and the confirmation requests within one procedure.
  Link: GOAL-001, GOAL-002.

- **BR-002. Control of execution.**
  The user must see the current stage and control execution of the procedure, including pause and resume.
  Link: GOAL-001, GOAL-002.

- **BR-003. Continuation after a break.**
  The user must be able to continue a procedure that was started earlier, taking the saved progress and the elapsed time into account.
  Link: GOAL-001, GOAL-002.

- **BR-004. Independent use of a passed-on procedure.**
  An author must be able to pass a procedure to another person so that person can run it independently.
  Link: GOAL-003.

- **BR-005. Execution on a publisher's site.**
  A publisher must be able to give a visitor an interactive procedure inside the publisher's own page and receive information that it has finished.
  Link: GOAL-003.

- **BR-006. Access without registration.**
  The user must be able to create and run procedures in the browser without an account.
  Link: GOAL-001, GOAL-003.

## Alpha functional requirements

### Creating and checking a procedure

- **FR-001. Creating and editing.**
  The system must allow a text description of one procedure to be created and edited. The description contains a title and an ordered list of steps.
  Link: BR-001.

- **FR-002. Step types.**
  The system must support steps of three types: showing a message, waiting for a specified duration, and requesting confirmation from the user.
  Link: BR-001.

- **FR-003. Units of time.**
  The system must allow a wait duration to be specified in milliseconds, seconds, minutes, and hours. A number with no unit in a duration description must be interpreted as a number of minutes.
  Link: BR-001.

- **FR-004. Duration check.**
  The system must accept non-negative durations that can be represented as an integer number of milliseconds. Negative values, values finer than one millisecond, and values outside the supported technical range must be rejected.
  Link: BR-001.

- **FR-005. Procedure check.**
  Before start, the system must check that the procedure description is valid. When it finds errors, the system must forbid the start and show the reason and the location of each displayed error.
  Link: BR-001, BR-002.

- **FR-006. Start parameters.**
  If a procedure contains parameters, the system must let the user set their values before start and must check that those values match the declared types and the rules for whether they are required.
  Link: BR-001.

### Execution and control

- **FR-007. Sequential execution.**
  The system must execute the steps in the order given in the procedure.
  Link: BR-001, BR-002.

- **FR-008. Display of state.**
  The system must show the current step, the execution state, and the time remaining on the active wait.
  Link: BR-002.

- **FR-009. Waiting for confirmation.**
  When a confirmation step is reached, the system must wait for an explicit user action and must forbid moving to the next step until that confirmation is received.
  Link: BR-002; RULE-001.

- **FR-010. Confirmation check.**
  The system must accept a confirmation only for the current step of the corresponding run. A repeated or stale confirmation must not change progress.
  Link: BR-002; RULE-001.

- **FR-011. Pause and resume.**
  The system must allow an active execution to be paused and resumed. While it is paused, transitions between steps must not occur, and the remaining wait duration must not decrease.
  Link: BR-002.

- **FR-012. A started execution stays unchanged.**
  Changing the procedure text or its parameters after start must not change an execution that has already started.
  Link: BR-002.

### Saving and recovery

- **FR-013. Saving progress.**
  The system must save the information needed to restore the current step, the execution state, the run parameters, and the remaining wait.
  Link: BR-003.

- **FR-014. Restoring an execution.**
  When the application is opened again in the same browser profile, the system must provide a way to restore the saved execution.
  Link: BR-003.

- **FR-015. Accounting for elapsed time.**
  When restoring an active wait, the system must take into account the time that passed after the save. If the wait has finished, the system must determine the next current step without automatically passing through a confirmation step.
  Link: BR-003; RULE-001.

- **FR-016. Restoring a pause.**
  When restoring a paused procedure, the system must keep the paused state and the remaining wait duration.
  Link: BR-003.

- **FR-017. Missed notifications.**
  The system must display messages whose display time arrived while the user was away, with a mark that the notification was missed.
  Link: BR-003.

### Passing on and embedding

- **FR-018. Passing on through a file.**
  The system must allow a procedure description to be saved to a file and a procedure to be opened from such a file.
  Link: BR-004.

- **FR-019. Passing on through a link.**
  The system must allow a link to be created for passing a procedure on, and a procedure to be opened from a received link.
  Link: BR-004.

- **FR-020. Contents of the passed-on data.**
  A passed-on procedure must contain its description and the declared default parameter values. Progress, execution history, and values entered for a particular run must not be included in the passed-on data.
  Link: BR-004; RULE-002.

- **FR-021. Link size exceeded.**
  If a procedure exceeds the size allowed for passing it on by link, the system must report that and provide a way to save it to a file.
  Link: BR-004.

- **FR-022. Embedding in a site.**
  The system must provide a procedure-execution interface for placement inside a page of a third-party site.
  Link: BR-005.

- **FR-023. Notifying the site of completion.**
  When an embedded procedure finishes, the system must pass an event that identifies the finished run to the site page with which permitted interaction has been established.
  Link: BR-005.

### Additional capabilities

- **FR-024. Sound.**
  When the user has allowed sound, the system must try to play a signal for the corresponding notification. A failed attempt must not cause the accumulated signals to be played again.
  Link: BR-001, BR-002.

- **FR-025. No duplicate signals.**
  When one run is open in several tabs, the system must prevent the sound signal from being duplicated across those tabs.
  Link: BR-002.

- **FR-026. Preventing the screen from turning off.**
  The system must let the user turn on prevention of automatic screen turn-off if the environment supports that capability. The feature must be off by default, and it must apply only while the page is visible and execution is active.
  Link: BR-002.

## Functional requirements for later stages

The requirements in this section are provided for later development and are not part of Alpha acceptance.

### Additional execution environments

- **FR-027. Server execution.**
  The system must allow procedures to be started on a server, with execution continuing regardless of the state of the user's browser.
  Link: BR-002, BR-003.

- **FR-028. Local execution through the command line.**
  The system must allow procedures to be started on the user's device through a command-line interface, must provide state information, and must accept commands that control the execution.
  Link: BR-001, BR-002.

- **FR-029. Network reachability check.**
  In the server and local environments, the system must support a step that checks whether a specified network node is reachable and must record the result of the check.
  Link: BR-001.

- **FR-030. Running system commands and scripts.**
  In the server and local environments, the system must support starting permitted system commands and scripts, obtaining the completion result, and including that result in the execution history.

  The available commands and interpreters must be determined by the capabilities and permissions of the chosen execution environment.
  Link: BR-001, BR-002.

- **FR-031. Compatibility check against the execution environment.**
  Before start, the system must check whether the chosen environment supports every action in the procedure. If unsupported or forbidden actions are present, the start must be rejected and the reason must be stated.
  Link: BR-001, BR-002.

### Parallel execution

- **FR-032. Parallel branches.**
  The system must allow several parallel branches of one procedure to be described and executed. A wait or a confirmation request in one branch must not block execution of the other branches.
  Link: BR-001, BR-002.

- **FR-033. Branch synchronization.**
  The system must allow a step to be specified that starts only after all of the indicated preceding branches have finished.
  Link: BR-001, BR-002.

- **FR-034. Display of parallel execution.**
  The system must provide, separately for each active branch, the current step, the wait, and whether confirmation is needed.
  Link: BR-002.

## Non-functional requirements

### Independence from the network

- **NFR-001. Operation after the application has loaded.**
  After the application has loaded successfully, loss of the network connection must not prevent execution of an already open procedure, confirmation of steps, pause, or resume.
  Link: BR-002, BR-006.

### Reliability and recoverability

- **NFR-002. Preservation of confirmed progress.**
  When local storage is available and intact, recovery after a reload must preserve every confirmation that the system has reported to the user as saved.
  Link: BR-003.

- **NFR-003. Independence from optional capabilities.**
  Unavailability of sound or of screen-turn-off prevention must not block execution of the procedure or the display of its state.
  Link: BR-002.

- **NFR-004. A save result must be truthful.**
  A save or recovery failure must not be accompanied by a message that the save or the recovery succeeded.
  Link: BR-003.

### Capacity

- **NFR-005. Procedure size.**
  The system must support a procedure description of up to 100,000 bytes in UTF-8, inclusive. A size above that must be detected before start.
  Link: BR-001, BR-004.

### Security

- **NFR-006. Handling of untrusted content.**
  A procedure description must be handled as untrusted data. Text fields of a procedure must not be executed as program code.

  In Alpha, running system commands and scripts is forbidden. In later stages it is allowed only as an explicitly provided procedure action, in an environment that grants the corresponding permission.
  Link: BR-001, BR-004, BR-005; FR-030, FR-031.

- **NFR-007. Protection of interaction when embedding.**
  When the system is embedded, it must reject control messages from pages that have not established permitted interaction with the application.
  Link: BR-005.

### Compatibility

- **NFR-008. Supported environments.**
  The system must support the main user functions on the following combinations of browsers and operating systems:
  - Windows 10 and newer: Chrome 100 and newer, Firefox 160 and newer;
  - Android 13 and newer: Chrome 100 and newer, Firefox 160 and newer;
  - iOS 25 and newer: Safari 26 and newer.

  Support applies to the combinations for which the corresponding browser version is available and compatible with the operating system. Unavailability of optional browser capabilities must not block the main functions.
  Link: BR-001–BR-006.

### Performance

- **NFR-009. Check and start time.**
  For a valid procedure of up to 100,000 bytes in UTF-8, the time from the start command until the check finishes and the initial execution state is displayed must not exceed 3 seconds.

  For an invalid procedure of the same size, the check result must be displayed within 3 seconds.
  Link: FR-005, FR-007.

- **NFR-010. Delay before a finished wait is displayed.**
  While the page is open and active and the device is running, the system must display completion of a wait no later than 3 seconds after the specified time.

  The requirement does not apply while the device is asleep, while the operating system has suspended the application, or while the page is in the background.
  Link: FR-008.

- **NFR-011. Concurrent executions.**
  The browser version must support at least 100 simultaneously active independent executions in one browser profile, while meeting NFR-009 and NFR-010.

  Load checks use procedures of up to 100,000 bytes each. Opening one execution in several tabs must not count as an additional independent execution.
  Link: BR-002, BR-003.

### Restoring availability

- **NFR-012. Recovery time after an outage.**
  After an outage that made the published application unavailable, availability must be restored no later than 24 hours from the moment the unavailability began.

  This requirement does not define acceptable data loss and does not set a recovery time for an individual user execution.
  Link: BR-006.

### Durations and passing on by link

- **NFR-013. Wait duration.**
  The system must not set a product limit on wait duration.

  The technical range of representable durations must be documented. Values outside that range must be rejected before start, with a clear message. Overflow, rounding that changes the meaning, and shortening a duration without notifying the user are not allowed.
  Link: FR-003, FR-004.

- **NFR-014. Size of a link used to pass a procedure on.**
  The length of a created link must not exceed 20,480 UTF-16 code units, including the application address and every component of the link.

  The link fragment, including the leading "#" character, must not exceed 16,384 UTF-16 code units. The size of the packed procedure data, before that data is text-encoded, must not exceed 12,288 bytes.

  The system must check all three limits against the link that was actually formed. If any limit is exceeded, creation of the link must be rejected and the system must offer to save the procedure to a file.

  Whether passing the procedure on is allowed is determined by the result of packing and encoding. No fixed extra limit is set on the size of the source text for the link.
  Link: FR-019, FR-021.

### Extensibility

- **NFR-015. Extending the execution environments.**
  Adding server execution and local execution through the command line must not require changes to previously created valid procedures that use only message display, waits, and confirmation.

  For the same procedures, parameters, and sequences of user actions, the step order and the transition conditions must be preserved in every environment that supports them.
  Link: FR-027, FR-028, FR-031.

- **NFR-016. Extending the model with parallel execution.**
  Adding parallel branches must not require changes to previously created sequential procedures or change their behavior.

  Before the architecture is approved, it must be demonstrated that a scenario with two independent branches and a following shared step can be described: waiting for the broth to be ready runs at the same time as preparing the vegetables; the shared step starts after both branches have finished.
  Link: FR-032–FR-034.

## Business rules

- **RULE-001. Confirmation belongs to the user.**
  The passage of time, reopening the application, and restoring state do not replace confirmation that an action was performed.

- **RULE-002. Passing on a procedure does not pass on the execution.**
  The recipient starts their own execution and sets the required parameter values themselves.

- **RULE-003. The author attribution is declarative.**
  The author name in a procedure description is not confirmation of identity, ownership, or access rights.

## Constraints

- **CON-001. Local Alpha execution.**
  In Alpha a procedure runs on the user's device in the browser. Server-side continuation of execution while the application is closed belongs to later stages.

- **CON-002. Local scope of Alpha recovery.**
  Recovery is limited to the same browser profile, provided the local data is still there. Synchronizing the current execution across devices is not part of Alpha.

- **CON-003. Static Alpha hosting.**
  The main browser application must be placeable as static files, without an application server that runs continuously.

- **CON-004. Capabilities of the browser environment.**
  How accurate a notification is on a background or suspended page depends on the limits of the environment. There is no guarantee of a notification at a specified moment while the application is closed.

- **CON-005. Passing on long links.**
  The NFR-014 limits define the link sizes allowed inside the application. It is not guaranteed that third-party sites, messengers, and other transfer channels will keep a link unchanged.

Legal and regulatory constraints are not defined in the source materials. This does not mean that applicable legal requirements are absent.

## Outside Alpha

- Accounts, roles, and a centralized procedure registry.
- Payment, subscriptions, and management of commercial access rights.
- Server execution and local execution through the command line.
- Network checks, system commands, and scripts.
- Parallel branches and their synchronization.
- Conditional branches and repetition on a schedule.
- Synchronization of progress across devices.
- Visual creation of procedures.
- An installable application with a guaranteed restart without a network.
- Storing and passing secrets in a procedure description.

Leaving a function out of Alpha does not cancel the NFR-015 and NFR-016 requirements that later extension remain possible.
