# DocCompile Retrospective

## Hypothesis and Outcome

I built DocCompile to remove the manual formatting step between a Markdown draft and a shareable PDF. The project grew into a working SaaS application with local publishing, asynchronous AI transformations, versioned prompts, and usage-based billing.

I used DocCompile in my own work, which made the problem easy to test firsthand. The size of the external market was still unknown.

## Why I Stopped

Late competitive research showed that mature free tools already covered much of the Markdown editing and publishing workflow. Controlled AI transformation was a potential differentiator, but I had insufficient evidence that users would switch, pay, return for subsequent documents, or that I could reliably reach them.

AI-assisted development made each new feature easier to build. I used that speed to resolve technical uncertainty while leaving the market questions open. I stopped before implementing the proposed Harness, which would have added output contracts, source traceability, validation, and bounded correction.

## What I Would Do Differently

For the next solo product, I would start with a specific user group and the alternatives they already use. I would deliver the result manually, then look for evidence that users would switch, return, and pay. Those signals would determine what to automate and how much architecture to build.