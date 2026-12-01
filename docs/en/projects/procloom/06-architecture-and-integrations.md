# Architecture and Integrations { #architecture-and-integrations }

## Architectural Approach

The first version of ProcLoom is designed as a browser application with static hosting. Procedure validation, step execution, and progress storage take place on the user’s device.

Once the application has loaded, executing an open procedure does not require a server. This reduces infrastructure costs but limits execution to browser capabilities: a closed page cannot continue running a procedure.

The execution core must remain independent of the user interface and browser APIs. This separation will allow server execution and a CLI to be added later while preserving shared language semantics.

## System Context

Users create and run procedures directly in ProcLoom or open them on a publisher’s website. Publishers embed the execution interface and receive procedure events.

```mermaid
C4Context
    title ProcLoom — System Context

    Person(user, "User", "Creates, shares, and runs procedures")
    Person(publisher, "Publisher", "Publishes interactive instructions")

    System(procloom, "ProcLoom", "Editing and execution of text-based procedures")
    System_Ext(website, "Publisher Website", "Publishes instructions with an embedded interface")

    Rel(user, procloom, "Creates and runs procedures")
    Rel(user, website, "Opens instructions")
    Rel(publisher, website, "Embeds procedures")
    Rel(website, procloom, "Embeds the interface", "iframe")
    Rel(procloom, website, "Sends execution events", "postMessage")
```

## Application Components

The application is divided into components for procedure preparation, execution, storage, and integrations.

```mermaid
C4Component
    title ProcLoom — Browser Application Components

    System_Ext(website, "Publisher Website", "Hosts an embedded procedure")

    Container_Boundary(web, "Browser Application") {
        Component(ui, "User Interface", "React, CodeMirror", "Procedure editing and run controls")
        Component(language, "Language Processing", "TypeScript", "Parsing, validation, and procedure preparation")
        Component(core, "Execution Core", "TypeScript", "Steps, states, and transitions")
        Component(runtime, "Browser Adapter", "Browser API", "Timing, recovery, audio, and tab coordination")

        Component(persistence, "Persistence", "TypeScript", "Drafts and run state")
        Component(sharing, "Procedure Sharing", "TypeScript", "File and link import and export")
        Component(embed, "Embedding", "postMessage", "Communication with the publisher page")
    }

    ContainerDb(storage, "Local Storage", "IndexedDB", "Data stored in the browser profile")

    Rel(ui, language, "Validates and prepares source text")
    Rel(ui, runtime, "Passes prepared procedures and commands")
    Rel(runtime, core, "Computes state transitions")
    Rel(runtime, ui, "Provides progress and notifications")
    Rel(ui, persistence, "Saves and loads drafts")
    Rel(runtime, persistence, "Saves and restores runs")
    Rel(persistence, storage, "Reads and writes data")
    Rel(ui, sharing, "Imports and exports source text")
    Rel(website, embed, "Sends messages")
    Rel(embed, runtime, "Passes permitted commands")
    Rel(runtime, embed, "Provides events")
    Rel(embed, website, "Reports execution progress")
```

The core determines the next run state, while the browser adapter handles persistence and external effects. Audio and browser capability availability must not change procedure execution rules.

## Hosting

Static application files are to be stored in a private Amazon S3 bucket and served through CloudFront over HTTPS. Direct public access to the bucket must be disabled.

Infrastructure is defined using Terraform. Application checks, builds, and deployment are handled through CI/CD.

An application server and a server-side database are outside the core scope of the first version.

## Persistence and Recovery

Drafts and runs are stored in IndexedDB. Persisted state is the source of truth for recovery and tab coordination.

When the application is reopened, it must check whether each saved record is compatible with the current version. An incompatible record is preserved without automatic continuation, and the user is notified.

For a compatible run, the system accounts for elapsed time and restores progress through successive transitions. Each transition is persisted before the next one is processed.

```mermaid
sequenceDiagram
    participant App as Browser Adapter
    participant Store as Local Storage
    participant Core as Execution Core

    App->>Store: Load run
    Store-->>App: Persisted state

    alt Record format is incompatible
        App->>App: Preserve the record and display an error
    else Record format is supported
        loop While a transition can proceed without user input
            App->>Core: Compute transition using elapsed time
            Core-->>App: New state and missed messages
            App->>Store: Persist transition
            Store-->>App: Confirm persistence
        end
        Note over App,Core: Stop at a future wait, confirmation, blocked step, pause, or completion
    end
```

Recovery must stop if persistence fails. Missed messages are added to the history without playing their sounds. User confirmation must never be performed automatically.

The browser timer triggers timely state checks. A wait expires according to its persisted deadline, not the number of timer callbacks.

## Tab Coordination and Audio

Tabs within the same browser profile share local storage. Coordination must prevent lost updates and duplicate application of the same transition.

Audio delivery uses one designated tab for a limited period. Before playing a sound, that tab must verify its ownership and record the delivery attempt.

This approach prioritizes avoiding duplicate signals. If the tab fails between recording the attempt and playing the sound, the sound may be lost, but the message remains in the history.

BroadcastChannel notifies other tabs of changes. Upon receiving a notification, a tab rereads persisted state. Channel unavailability must not prevent operation through shared storage.

## Procedure Sharing and Embedding

### Files and Links

A procedure is shared as source text in a `.tickflow` file or a URL fragment. Encoding rules and size limits are defined in a separate sharing contract.

An opened procedure must first be validated and previewed. Importing must not automatically replace the draft or start execution.

Run state, history, and user-supplied values are excluded from the shared data.

### Embedding

Embedding uses an iframe and a versioned `postMessage` protocol.

The application must validate the origin and structure of incoming messages. Permitted commands and events are defined by the integration contract.

The publisher website can receive information about interface readiness, dimensions, and procedure execution. Interface readiness does not imply a successful start.

Audio and screen wake prevention remain subject to user control and browser restrictions. The publisher page must not enable them by bypassing these conditions.

## Telemetry

Telemetry is optional and disabled by default. Its unavailability must not affect procedure execution.

Event collection remains outside the execution core. Only agreed technical and product events are transmitted, excluding procedure source, titles, entered values, and run identifiers.

If needed, event ingestion can be implemented as a separate serverless service using API Gateway, Lambda, and CloudWatch.

## Future Development

The architecture must accommodate:

- server and local CLI execution adapters;
- parallel branches with independent waits;
- a procedure version registry;
- embedding management for publishers.

These capabilities are outside the first version. Adding them must preserve existing procedure behavior and keep the core independent of any particular execution environment.