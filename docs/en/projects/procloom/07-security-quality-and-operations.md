# Security, Quality, and Operations { #security-quality-and-operations }

## Security and Access

Alpha does not include user accounts. Users work with procedures and runs within their browser profile. Access to that profile effectively provides access to the application’s local data.

Shared procedures are readable source text. Links and files do not provide content confidentiality.

### Procedure Processing

Source text must be treated as data, without executing arbitrary JavaScript, system commands, or HTML. Procedure messages must be displayed as plain text.

Limits on source size, parsing complexity, and diagnostic output protect against excessive resource consumption. Opening a shared link requires validation of the format version, size, and integrity of the encoded data.

Secrets must not be included in procedures. Automatic detection of passwords and other sensitive data is outside Alpha’s scope.

### Embedding and Page Protection

Communication with a publisher page must validate the message origin, protocol version, and structure. Unknown commands and invalid data are rejected.

Publisher commands control the embedded interface’s presentation. They must not confirm steps on the user’s behalf.

The application is designed to use:

- HTTPS delivery;
- a Content Security Policy restricting resource loading and network requests;
- disabled access to the browser’s camera, microphone, geolocation, and payment capabilities;
- suppression of the page address in the Referer header;
- embedding permitted on HTTPS pages.

Embedding policy and message-origin validation serve different purposes: permission to embed an iframe does not grant control over execution.

### Telemetry

Telemetry must be disabled by default. When enabled, it may transmit only an agreed set of events, excluding procedure source, titles, entered values, and run identifiers.

An unavailable telemetry endpoint must not block execution or progress persistence.

## Quality

| Characteristic | Design decision or criterion |
|---|---|
| Reliability | A transition is considered persisted only after a successful write to local storage |
| Recoverability | Reloading restores saved progress while accounting for elapsed time |
| Correctness | Recovery does not replace user confirmation or replay missed audio signals |
| Performance | Validation and startup of a procedure up to 100,000 bytes must take no more than 3 seconds |
| Display timing | A completed wait must be reflected on an active page within 3 seconds |
| Capacity | Support for 100 concurrently active local runs |
| Maintainability | The execution core remains independent of the interface and browser APIs |
| Service recovery | Target restoration time after an outage of the published application is no more than 24 hours |

Performance targets must be tested against an agreed set of devices and procedures. Until measured, they remain requirements rather than verified characteristics.

## Main Failure Scenarios

| Situation | Consequence | Expected behavior |
|---|---|---|
| The page is closed or suspended by the browser | Timely execution and notifications stop | Restore progress when the user returns; add missed messages to the history |
| The system clock moves backward | Timestamps become inconsistent | Reject the invalid transition, preserve state, and display a diagnostic |
| An environment value is missing or has the wrong type | The corresponding step cannot be activated | Block the step until the value is corrected and activation is retried |
| The same run is open in multiple tabs | Duplicate audio signals are possible | Assign one responsible tab and record playback attempts |
| Audio is unavailable or the tab closes before playback | A signal may be missed | Preserve the message in the history; do not repeat a recorded attempt |
| A local storage write fails | New progress is not persisted | Report the error and stop further progression |
| Site data is cleared | Drafts and runs are deleted | A user-saved file can restore the procedure definition, but not its progress |
| A saved run’s format is incompatible with the application version | The run cannot resume | Preserve the record unchanged and report the incompatibility |
| Telemetry is unavailable | Some events are lost | Continue execution without waiting for event delivery |

Audio delivery is best effort. A message is retained when its state is successfully persisted, but audio delivery cannot be guaranteed under all browser conditions.

## Quality Verification

Before publication, verification must cover:

- parsing valid and invalid procedures;
- step transitions, pause, resume, and cancellation;
- recovery after a reload or an extended interruption;
- preservation of mandatory confirmations;
- consistent behavior across multiple tabs;
- handling of untrusted text, malformed links, and embedding messages;
- saved-data compatibility during application updates;
- compliance with performance requirements.

Automated tests are supplemented by checks in supported browsers. The presence of protective mechanisms does not replace security testing.

## Operations

The core infrastructure consists of static hosting and a CDN. User drafts and runs remain in the browser and are not backed up on a server.

Each release must record the application version and verification results. Updates must account for local-data compatibility; rollbacks must account for whether the previous version can read records already saved.

Operational monitoring covers site availability, file delivery errors, and the correctness of the published version. When telemetry is enabled, monitoring also covers event ingestion failures and processing and storage costs.

## Load and Cost

Most computation takes place on the user’s device. Load depends on procedure size, the number of active runs, and the frequency of state updates.

Infrastructure costs consist of static file storage and delivery. Enabling telemetry adds request processing and log storage costs.

Actual costs should be assessed using traffic volumes and provider invoices. Server-side procedure storage and cloud execution are excluded from Alpha’s cost estimate.