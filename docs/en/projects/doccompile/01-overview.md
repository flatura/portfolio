# Overview

DocCompile is a client-side Markdown compiler with Mermaid diagrams, images, and AI transformations.

For me this is a finished product and architecture experiment. Active development is frozen after a competitive check: the renderer and editor layer was already covered by mature free tools, and the paid value of AI compilation as a standalone differentiator was not confirmed by the market.

The project is kept as an architectural case carried through to a deployed AWS contour. It shows the path from the product hypothesis and requirements to infrastructure, identity and roles, AI jobs, runtime configuration, cost control, billing, and the decision to stop further investment.

The original product formula:

```text
Markdown
+ Mermaid
+ architecture icons
+ images
+ professional themes
-> PDF
```

The later product hypothesis:

> "Raw material in. Contract satisfied. Artifact out."

That hypothesis led to the design of a Compiler / Transformation Harness. That layer stayed an architectural direction and was not implemented.

## Product evolution

1. **Docs-as-code publisher.** Portable Markdown, diagrams-as-code, professional themes, and PDF export, rendered locally in the browser.
2. **SaaS contour.** Authentication, admin, credits, billing, and server-side AI transformations on DeepSeek.
3. **Processing layer.** A move away from a proprietary workspace toward "own the transformation, not the document": take raw material, transform it, and return an artifact.
4. **Compiler / Harness.** The Harness was planned as the next architectural step and was not implemented.
5. **A deeper market check and the freeze.** The market check showed that a large part of the renderer and editor value is already available in mature free tools, and the paid value of the AI transformation was not proved. Further feature development stopped.

## Built and explored

### Built

The working system includes a local-first Markdown renderer with Mermaid, architecture icons (including AWS logos), themes, images, print layout, and PDF export; an SPA and a serverless backend deployed on AWS; account management through Cognito and an admin UI; versioned prompts; credit-metered AI transformations; and a commercial contour around Paddle.

Working AI transformations exist for ADR, requirements (FR/NFR, business rules, constraints), System Design, and Resume / CV. In code, Compiler identity is still the template id.

### Explored / not built

The next architecture was designed and not built: a universal transformation harness, a managed bank of contracts for those transformations, evidence and canonical facts, configurable artifact templates, and packs of several artifacts.

## Conceptual flow

```mermaid
flowchart TB
    src["Raw source"]
    compiler["Compiler"]
    engine["Transformation engine"]
    validate["Validation / repair"]
    artifact["Professional artifact"]
    sinks["Markdown / YAML / Mermaid / PDF / Git"]

    src --> compiler
    compiler --> engine
    engine --> validate
    validate --> artifact
    artifact --> sinks
```

Validation, repair, Git-native sinks, and compilation against a contract are the target Harness path. The path implemented today is local rendering plus one to three AI requests per transformation.

## Main actors

| Actor | Role |
|---|---|
| Author / professional user | Writes or pastes Markdown locally; exports PDF; optionally requests an AI compilation |
| Admin / Super Admin | Runtime configuration, prompt versions, transformation observability, Compiler publication |
| Compiler | Transformation contract for one class of professional artifact |
| Harness | Target generic orchestration that executes a Compiler contract |
| LLM provider | A replaceable model implementation, not the product moat |

## Major capabilities

| Capability | Status |
|---|---|
| Markdown rendering | Implemented |
| Mermaid, architecture icons, AWS logos | Implemented |
| Professional themes, print layout, PDF | Implemented |
| Local-first rendering; content stays in the browser by default | Implemented, with the extra requests recorded in [ADR-002](decisions/ADR-002-client-side-rendering.md) |
| Cognito authentication and RBAC | Implemented |
| Runtime / versioned prompts | Implemented |
| Credit-metered AI transformations | Implemented |
| Paddle billing contour | Implemented in code; a live charge was not confirmed in this review |
| Transformation history / admin observability | Implemented |
| Universal harness / transformation contracts | Target |
| Agent loop for transformations | Target |
| Compiling a pack of artifacts from one raw source (a transcript or Markdown) | Target |

## Technology stack

| Layer | Choice | Role |
|---|---|---|
| UI | Client-side SPA | Local rendering, editor, export |
| Delivery | CloudFront + private S3 origin / OAC | Static frontend |
| API | API Gateway + Lambda | Authenticated server-side operations |
| State | DynamoDB | Jobs, credits, runtime config, prompts |
| Identity | Amazon Cognito | Registration, authentication, roles |
| Infrastructure | Terraform | Reproducible AWS environment |
| CI/CD | GitHub Actions + OIDC | Deploy |
| AI | External OpenAI-compatible LLM API | Replaceable generation component |
| Billing | Paddle | Payments as merchant of record |

SQS and WebSocket result notification are part of the deployed contour. Step Functions and ECS Fargate are not described in Terraform and remain a direction stopped together with the Harness.

## Project outcome

The architectural result is sufficient for the portfolio. Further development does not continue in order to match feature lists.

The key conclusion:

> Sound architecture does not compensate for weak product differentiation. When implementation cost falls sharply, the scarce resource is no longer code. It is a discovery milestone: evidence of pain, willingness to switch, willingness to pay, and willingness to use the product again.

The project can be unfrozen only on an external demand signal: a real user or a B2B scenario for which existing tools are insufficient, and which will pay for a controlled transformation rather than for another advanced Markdown editor.
