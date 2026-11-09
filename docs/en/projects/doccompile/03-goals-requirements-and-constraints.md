# Goals, requirements, and constraints

## Goals and non-goals

### Engineering goals that were implemented and checked

* Keep portable source formats (Markdown / GFM, Mermaid, ordinary assets) as the working representation.
* Produce professional artifacts (print layout and PDF) from that source without a proprietary editor format.
* Support diagrams-as-code so architecture and sequence diagrams stay in the same file as the text.
* Isolate rendering failures so one broken diagram does not break the whole document.
* Keep client-side-first / local behavior for rendering, styles, local assets, and PDF operations.
* Keep AI use financially bounded through credits and cost control.
* Make AI behavior configurable and versioned independently of application deploys.
* Provide transformation history and administrative observability of server-side AI jobs.
* Explore an explicit contract for a transformation: compilation succeeded, produced warnings, or failed.
* Explore Git-native outputs so an artifact can return to the user's existing workflow (for example, a Git repository).

The last two items were taken through architectural design and did not become implementation commitments after the freeze.

### Out of scope

* Not a general-purpose cloud document workspace and not a replacement for Notion or Confluence.
* Not a WYSIWYG Word clone, and not a proprietary block editor as the source of truth.
* Not a guarantee that AI output contains no hallucinations. The target checks are deterministic validation, a link back to the source, and bounded repair, not an unprovable claim of "fully verified AI".
* Not permanently tied to one LLM vendor.
* Does not invent missing professional facts when the source has no evidence; unresolved items stay unresolved.
* Does not include formal SLA / RTO / RPO numbers in this portfolio pack. Those values are Unknown until they are defined in the project's operational artifacts.
* The current architecture does not assume EC2 or always-on containers. The product Terraform at `c67b4a7` does not define them.

## Requirements

### Business requirements

- **BR-001. Portable source of truth.**
  The user must be able to work in Markdown (GFM), with Mermaid, architecture icons, AWS logos, YAML front matter, and ordinary image links, without converting into a proprietary storage format.

- **BR-002. Professional publishing last mile.**
  The system must render a professional document and support PDF export from a local source, including print layout with pagination that keeps images inside the page.

- **BR-003. Client by default.**
  Rendering, styles, local assets, Mermaid, and local PDF operations must run in the browser. Document content must not leave the browser until the user explicitly requests a server operation. The extra requests that do exist are recorded in [ADR-002](decisions/ADR-002-client-side-rendering.md).

- **BR-004. Bounded AI transformation.**
  Server-side AI transformations must be metered (credits), cost-controlled, and attributable to a user and a transformation type.

- **BR-005. Configurable AI behavior.**
  Prompts and the related runtime configuration must be versioned and published or rolled back without redeploying the application.

- **BR-006. Identity and administration.**
  Authenticated SaaS operations must use a managed identity. An administrative panel must exist for configuration, observability, and elevated roles.

- **BR-007. Commercial contour.**
  The monetization unit is variable-cost AI requests. Local rendering quality must not be artificially degraded to force payment.

- **BR-008. Explored transformation-contract direction (not implemented).**
  The product was to move from "the model generated something" to an explicit compilation result: success, warnings, or failure against a contract.

- **BR-009. Explored evidence-link direction (not implemented).**
  Important claims in the output were to become traceable to source evidence. Missing evidence must not be filled in silently.

- **BR-010. Explored Git-native output direction (not implemented).**
  Compiled artifacts were to be able to return to local files, downloads, and later a Git / CLI workflow, rather than stay locked in a proprietary store. That store was not to be created at all.

The public version gives a shortened requirements fragment. Internal billing amounts, prompt texts, and unpublished Compiler contracts are not disclosed.

## Rules and constraints

### Business rules

* **RULE-001. Local work does not require an upload.**
  Opening, editing, rendering, and exporting a document locally must not require sending the document body to the backend.

* **RULE-002. Server processing is explicit.**
  Content is sent to the backend only when the user invokes a server capability, for example AI compilation.

* **RULE-003. Credits meter compute, not publishing quality.**
  Free and local capabilities provide the foundation for creation and publishing. Credits pay for AI and other compute-heavy operations.

* **RULE-004. Do not invent missing facts.**
  Compilation must not present unconfirmed professional facts as if they were in the source. Unresolved decisions stay unresolved.

* **RULE-005. Transformation-contract invariants outrank templates.**
  A custom output template may change the artifact structure. It must not weaken the transformation contract (evidence links, validators, repair bounds).

* **RULE-006. The LLM provider is replaceable.**
  The product value sits in the transformation-contract specifications, evidence models, validators, repair, and quality evaluation, not in one prompt or one vendor.

### Constraints

* **CON-001. Low idle cost.**
  Idle cost must stay low. Always-on backends are avoided until the load justifies them.

* **CON-002. No unnecessary permanent document backend.**
  The system must not require a proprietary cloud document store for the main publishing path.

* **CON-003. No mandatory authentication for purely local / free features.**
  Authentication is required for SaaS, AI, and billing operations, not for local rendering.

* **CON-004. Confidential professional content.**
  Drafts may include unpublished architecture, requirements, and personal career data. Default processing stays in the browser.

* **CON-005. AWS infrastructure must be collapsible and reproducible.**
  The production environment must be reproducible through an infrastructure-as-code approach.
