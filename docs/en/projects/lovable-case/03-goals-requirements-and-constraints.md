# Requirements for Extending the Existing Lovable Application

## Objective

Extend the existing storefront and studio application so that it supports the workshop's production and sales processes, cutting the time spent on those processes by 30% and the development cost in Lovable by 50%.

## Business Requirements

**BR-01.** Enable the studio to manage pieces with different origins and different production workflows.

**BR-02.** Enable the studio to track production and sales on boards that are usable from mobile devices.

**BR-03.** Enable the studio to record sales paid in several parts and in different currencies, and to track customers' outstanding balances.

**BR-04.** Enable the studio to use exchange rates in financial operations.

**BR-05.** Enable the studio to change the studio name, piece content, and interface texts without changing application code.

## Functional Requirements

### Product Management

**FR-01.** The system shall allow the administrator to filter the piece list by the agreed criteria.

**FR-02.** The system shall allow the administrator to create and edit motifs.

**FR-03.** The system shall allow the administrator to associate a piece with a motif.

**FR-04.** The system shall allow the administrator to create and edit makers.

**FR-05.** The system shall allow the administrator to specify the maker of a piece.

**FR-06.** The system shall allow the administrator to record simple handmade pieces and ready-made pieces acquired from other makers.

**FR-07.** The system shall allow the administrator to assign and change a piece's production workflow.

**FR-08.** When a production-stage change is requested, the system shall validate the transition against the workflow assigned to the piece.

### Production and Sales Boards

**FR-09.** The system shall show pieces on a production board in columns that match their production stages.

**FR-10.** The system shall show pieces on a sales board in columns that match their commercial states.

**FR-11.** The system shall allow the administrator to change a piece's state from the relevant board, subject to the applicable transition rules.

### Sales and Payments

**FR-12.** The system shall allow the administrator to record several payments for one sale.

**FR-13.** The system shall allow payments for one sale to be recorded in different currencies.

**FR-14.** The system shall store the amount and currency of each payment.

**FR-15.** The system shall show the outstanding balance of a partially paid sale.

**FR-16.** The system shall allow the administrator to record later payments against an existing sale.

**FR-17.** The system shall keep the rate used to convert each applicable payment.

### Currencies and Exchange Rates

**FR-18.** The system shall provide a currency directory for financial operations.

**FR-19.** The system shall retrieve reference rates from the configured provider.

**FR-20.** The system shall reuse a suitable cached rate when one is available.

**FR-21.** If an automatic rate is unavailable, the system shall allow the administrator to enter a rate manually.

**FR-22.** The system shall distinguish whether a stored rate was retrieved automatically or entered manually.

### Settings and Localization

**FR-23.** The system shall allow the administrator to change the studio name in settings.

**FR-24.** The system shall show the configured studio name in the agreed storefront places.

**FR-25.** The system shall show the agreed interface messages in Russian.

### Piece Video

**FR-26.** The system shall allow the administrator to add one MP4 video of at most 15 MB to a piece.

**FR-27.** The system shall show the piece video on the published piece page without starting playback automatically.

## Business Rules

**BRULE-01.** Different piece types may follow different production workflows.

**BRULE-02.** A sale may be paid by several payments, including payments in different currencies.

**BRULE-03.** The unpaid part of a sale is the customer's receivable.

**BRULE-04.** A sale may have a zero initial payment. That sale is treated as an installment.

**BRULE-05.** The settlement obligation is fixed in USD when the sale is recorded. Later exchange-rate changes do not change that obligation.

**BRULE-06.** These currencies must be recorded: USD, EUR, TRY, GEL, and RUB.

**BRULE-07.** The studio name must live in the shared workshop settings.

**BRULE-08.** Interface texts must follow the adopted localization rules.

**BRULE-09.** A piece video must be an MP4 file no larger than 15 MB.

**BRULE-10.** A piece video must be uploaded to the same private bucket.

## Quality Requirements

**NFR-01.** The production and sales boards shall show the agreed information and actions at a viewport width of 375 px.

**NFR-02.** Changing the current exchange rate shall not change the rate recorded for an earlier payment.

## Constraints

**CON-01.** The changes shall be implemented in the existing TanStack Start application connected to Lovable.

**CON-02.** The changes shall use the existing Supabase Auth, PostgreSQL, and Storage services.

**CON-03.** Database schema changes shall be delivered as new migrations. Migrations that have already been applied shall not be modified.

**CON-04.** The application shall record payments received outside the system. Integration with a payment provider is outside the scope of this change.

## Sample Acceptance Criteria

### AC-01. Ready-made piece by another maker

**Related requirements:** FR-04, FR-05, FR-06, FR-07.

- **Given** a maker is recorded in the system;
- **When** the administrator creates a ready-made piece and selects that maker;
- **Then** the piece is saved with the selected maker;
- **And** the administrator can assign the "ready for sale" workflow.

### AC-02. Partial payment

**Related requirements:** FR-12, FR-15, FR-16.

- **Given** a sale has an obligation of 100 USD;
- **When** the administrator records an initial payment of 40 USD;
- **Then** the system shows an outstanding balance of 60 USD;
- **When** the administrator records a later payment of 60 USD;
- **Then** the system shows an outstanding balance of 0 USD.

### AC-03. Manual rate

**Related requirements:** FR-21, FR-22.

- **Given** an automatic rate is unavailable;
- **When** the administrator enters and saves a rate manually;
- **Then** the system uses the entered rate for the operation;
- **And** records its source as manual.

### AC-04. Configurable studio name

**Related requirements:** FR-23, FR-24.

- **Given** the configured studio name is "Studio A";
- **When** the administrator changes it to "Studio B" and saves the settings;
- **Then** the storefront shows "Studio B" in the agreed places.

### AC-05. Mobile production board

**Related requirement:** NFR-01.

- **Given** the administrator opens the production board at a viewport width of 375 px;
- **When** the administrator looks at a piece card;
- **Then** the card and the agreed actions are available and are not covered.

## Items Requiring Clarification

- Piece filter criteria and the rules for combining them.
- Allowed workflow changes and stage transitions.
- Supported currencies, rate dates, and rounding rules.
- Storefront places where the studio name is shown.
- Screens included in the Russian localization.
- Required actions on the mobile boards and supported browsers.
- Whether supplier purchases on credit are in scope. The available evidence describes customer receivables.
