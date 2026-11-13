# Observability and Product Telemetry

## 1. Alpha runtime diagnostics

Client-side diagnostics should distinguish:

- parser error;
- validation error;
- persistence error;
- recovery/migration error;
- runtime failure;
- unsupported capability.

Development builds may expose structured diagnostic details.

Production UI shows user-actionable messages.

## 2. Product telemetry priority

Telemetry is **P1 immediately after core Alpha**, because market validation has the highest project priority.

Candidate events:

```text
app.opened
procedure.parsed
execution.started
execution.completed
execution.cancelled
share.created
shared_url.opened
embed.loaded
embed.execution_started
embed.execution_completed
```

Do not send:

- procedure source;
- secret values;
- user-authored content payloads by default;
- durable fingerprint IDs without a separate privacy decision.

## 3. CloudWatch Logs as initial sink

CloudWatch Logs is acceptable as a first telemetry sink.

However, the browser should **not write directly to CloudWatch Logs**, because CloudWatch APIs require AWS-authenticated/SigV4 access and browser AWS credentials would create an unnecessary security model.

Minimal P1 path:

```text
Browser
  ↓ HTTPS JSON event
API Gateway HTTP API or Lambda Function URL
  ↓
Lambda
  ↓ console structured JSON
CloudWatch Logs
```

The Lambda can perform:

- schema validation;
- payload size limit;
- rate limiting assistance;
- removal of unwanted fields;
- coarse abuse controls.

CloudWatch Logs Insights is enough for early manual analysis.

This architecture introduces the first Lambda but no database.

## 4. When CloudWatch stops being enough

Move telemetry to a dedicated store only when needed for:

- dashboards with stable dimensions;
- long retention;
- per-customer metering;
- billing-grade counts;
- high-volume analytics;
- cohort/funnel analysis.

Possible later sinks:

- DynamoDB for operational counters;
- S3/Athena for append-only analytics;
- CloudWatch Embedded Metric Format for metrics;
- external analytics platform.

## 5. Operational observability

Alpha AWS observability:

- CloudFront error rate;
- S3 origin errors;
- deployment failures;
- optional client error capture later.

Hosted Runtime later requires:

- execution state transition metrics;
- scheduler lag;
- failed wake-ups;
- retry count;
- API latency;
- DLQ/backlog if queues are introduced;
- billing/usage reconciliation.
