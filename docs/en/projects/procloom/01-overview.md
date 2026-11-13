# Overview

ProcLoom is a browser application for creating and running step-by-step procedures: cooking recipes, workouts, technical instructions, and other scenarios with a defined sequence of actions.

The application combines the instruction text, the timers, and confirmations that steps have been carried out. A procedure is written in a specialized text language and started on the same page. The source can be passed by a link or in a file, and the execution interface can be embedded in a third-party site. The current version runs in the browser without server-side execution. State is stored locally so that it can be restored after a page reload.

My area of responsibility covered the product boundary, requirements gathering, the design of the procedure language and of the application architecture, the execution model, local state recovery, procedure exchange, and the embed contract. The implementation was carried out by AI on the basis of a controlled agent cycle.
