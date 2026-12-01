# Roadmap and Demonstration { #roadmap-and-demonstration }

## Roadmap

The first-version plan covers procedure creation, execution, and sharing. The stages below describe the delivery sequence, not verified completion status.

| Stage | Scope | Outcome |
|---|---|---|
| Application foundation | Project structure, build process, and automated checks | A foundation for development and deployment |
| Procedure language | Syntax, validation, and error diagnostics | Text-based procedures can be prepared for execution |
| Execution | Messages, waits, confirmations, and pause controls | Users can complete a procedure |
| Interface | Editor and execution view | Authoring and execution are available on one page |
| Persistence | Local progress, recovery, and tab coordination | Runs can resume after a page reload |
| Deployment | Static hosting and an update process | The application is available at a public URL |
| Sharing | Files and links | Other users can open and run a procedure |
| Embedding | An interface for external websites and execution events | Procedures can be embedded in published content |
| Telemetry | Optional collection of product events | Usage of core features can be assessed |

Further development includes parallel branches, server execution and a CLI, a procedure library, and publisher tools. Accounts and billing require a separately defined commercial offering.

Priorities for subsequent stages are determined through user testing.

## Demonstration

The example is a steak-cooking procedure: two waiting intervals, a message to turn the steak, and a final confirmation.

```text
@procedure "Steak"
notify "Put the steak in the pan"
wait 2m
notify "Turn the steak" sound
wait 2m
confirm "Remove the steak from the pan"
@end
```

### Scenario

1. Open the procedure in the editor and start it.
2. Wait for the message to turn the steak.
3. During the second wait, pause and resume the run: the remaining duration should be preserved.
4. Reload the page: the application should restore progress.
5. Confirm the final step to complete the procedure.
6. Share the procedure through a link or file: the recipient should start an independent run.

The scenario demonstrates timers, execution controls, recovery, and sharing. Audio delivery depends on browser permissions and capabilities.

### Example of the procedure execution screen

#### Procedure editor

<figure markdown>
![Procedure editor](../../../assets/procloom/procedure_editor.png)
<figcaption>Procedure editor</figcaption>
</figure>

#### Procedure execution screen

<figure markdown>
![Procedure execution screen](../../../assets/procloom/procedure_execution.png)
<figcaption>Procedure execution screen</figcaption>
</figure>

#### Embedding procedure

<figure markdown>
![Embedding procedure](../../../assets/procloom/procedure_embedding.png)
<figcaption>Embedding procedure</figcaption>
</figure>

#### Running procedure

<figure markdown>
![Running procedure](../../../assets/procloom/procedure_running.png)
<figcaption>Running procedure</figcaption>
</figure>