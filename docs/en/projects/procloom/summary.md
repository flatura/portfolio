# Summary

## Status

Alpha in the local tree on 2026-11-09; a static shell is published and lags that tree.

## Role

Product and architecture owner; coding agents implemented the epics between two human gates.

## Stack

TypeScript, React 19, Vite 8, CodeMirror 6, Chevrotain 13.2.0, IndexedDB, Web Audio, CloudFront, private S3.

## Project value

For a person who already has a timed procedure in prose, and for someone who should run it without learning a separate tool:

- the procedure is source: `notify`, `wait`, and `confirm` sit in one `.tickflow` text;
- a bare `wait 2` is two minutes, and the source can also say `10s` or `2m`;
- the browser stores the execution in IndexedDB (`tickflow-local`) and catches up from those records after a reload;
- a confirmation stays open until a person confirms it, including across that reload;
- a share URL or a `.tickflow` file carries source to another browser, and the execution stays in the browser that started it;
- a publisher page can frame the same source and listen for `postMessage` events.

For the professional profile:

- a compile path from a private Chevrotain tree, through an AST and `validate`, to a normalized IR and a frozen snapshot;
- a runtime core that does not import React, with the page as a client of that core;
- static CloudFront and S3 delivery, so a loaded page can keep a local execution without an account or an application server;
- an explicit gap list: no service worker in the tree, no hosted runtime, no registry, no billing, and no `LICENSE` file;
- agent implementation under `AGENTS.md` and the `.opencode` roles, with plan approval and delivery acceptance as the written human gates.

## What this demonstrates

This project demonstrates my ability to:

- define a small procedure language and the execution rules that consume it
- keep time, confirmation, and sound inside what one browser profile can do
- publish a static shell and label accounts, billing, and a hosted runtime as later work
- separate a recorded parser decision from trade-offs I reconstructed while reading the tree
