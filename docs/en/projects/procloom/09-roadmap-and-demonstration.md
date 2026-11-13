# Roadmap and Demonstration

## Roadmap

E1 through E9 are the delivery sequence recorded in `docs/delivery/plans`. There is no later roadmap file. The exit column is the intent those plans and the tree describe. It is not a test run from 2026-11-09. Several files under `docs/delivery/verification` revise or stack verdicts (`PASS`, `FAIL`, `PENDING`, and similar) inside one report. I did not treat any of them as fresh evidence.

| Phase | Goal | Infrastructure | Exit |
| --- | --- | --- | --- |
| E1 Foundation | workspaces, strict TypeScript, an empty SPA | npm workspaces, Node 24, GitHub Actions verify | `apps/web` builds a shell |
| E2 Language | parse, validate, compile | Chevrotain 13.2.0 in `packages/language` | the steak fixture lowers to IR, `wait 2` at 120000 ms |
| E3 Runtime core | snapshot, wait, confirm, pause | `packages/runtime-core`, no React | commands advance a frozen execution |
| E4 Web UI | editor and runner | React 19, Vite 8, CodeMirror 6 | a page can edit source and start |
| E5 Persistence | reload and one tone across tabs | IndexedDB `tickflow-local` | a committed execution reloads, confirm still waits |
| E6 Static hosting | publish the shell | CloudFront, private S3, Terraform | a static ProcLoom shell is on the web |
| E7 Sharing | URL and file | `#tickflow=v1` fragment, `.tickflow` file | source round-trips; the execution stays local |
| E8 Embed | iframe | `packages/embed`, `postMessage` version 1 | a parent page can hear execution events |
| E9 Telemetry | optional counts | client off by default, ingest described in the tree | a transition commits with telemetry disabled |

E6's published result, as checked for this case study, is the shell at `procloom.app` matching `dcf8169`, not the local head `3f62d33`. E9's result in the tree is code and Terraform for ingest, with the client's own notes saying live AWS was not provisioned.

After E9 the product notes still name work that is not a scheduled phase:

- Hosted runtime, so an execution can continue with no tab. Status: Hypothesis.
- Registry and a managed publisher embed. Status: Planned as a commercial sketch, with no API in the tree.
- Accounts and billing. Status: Planned. No code.
- Branching and parallel steps. Status: Planned. The words are reserved and rejected.
- PWA shell. Status: Planned in the baseline, absent in the code.
- A public license file. Status: Hypothesis.

## Demonstration

The instructions below were written from the fixture and the runtime contracts. This pass did not operate the UI. There are no screenshots in the product tree, and this page does not invent any.

The compiler fixture `packages/language/fixtures/valid/steak.tickflow` is:

```tickflow
@procedure "Medium steak"
notify "Put steak on the pan"
wait 2
notify "Turn the steak" sound
wait 2
confirm "Remove steak from pan"
@end
```

`wait 2` and `wait 2m` are the same duration: 120000 ms. `wait 10s` is ten seconds. A bare number is minutes only when it is a numeric literal on `wait`. A `duration` value already carries its own milliseconds. A `number` reference is not read as minutes.

What a person would do in the shell:

1. Open the ProcLoom page and paste the source.
2. Start an execution. The first notify is a history line, "Put steak on the pan", with sound off.
3. Stay for two minutes, or leave and come back. The active wait's `target` is the activation time plus 120000 ms. Coming back runs recovery from that timestamp.
4. The second notify asks for sound. Web Audio plays only after a user gesture, and only if this tab claims the ledger inside the 2 second window and holds the 6 second lease. A second tab should show the same history line and should not add a second tone.
5. The confirm, "Remove steak from pan", stays at `WAITING_USER` until you confirm that step. Reloading does not confirm it. Steps after it do not run.
6. Pause during a wait if you want the remainder frozen. Resume should continue with the leftover time, not with the wall time that passed while paused.
7. Save a `.tickflow` file or copy a share link. Open it in another profile. You should see the source. You should not see the first profile's execution id, missed lines, or remaining wait.

I did not perform steps 1 through 7. Status of this demonstration: Not verified.

The same source is the one an embed host would frame. The parent should see version-1 events such as `execution.started` and, if the confirm is completed and the procedure ends, `execution.completed`. I did not load `docs/embed/example.html` either.
