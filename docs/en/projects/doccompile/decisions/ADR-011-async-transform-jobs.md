# ADR-011: Background execution of AI transformations through SQS

- Decision status: Accepted
- Decision date: Unknown

## Context and decision question

DocCompile uses a serverless architecture. An AI transformation of a document can take longer than 30 seconds, the API Gateway HTTP integration limit.

For this experimental project, DeepSeek V4 Flash is chosen through an OpenAI-compatible API, on cost grounds. The chosen way of calling the provider is synchronous and has no webhook: the result comes back in the response to the request after generation.

The question: how can acceptance of a job be confirmed to the client quickly, while the model is still forming the result?

## Selection criteria

- Do not hold the client HTTP request until generation finishes.
- Keep job state independent of the browser connection.
- Limit parallel calls to the provider.
- Keep the server contour small in complexity.

## Decision

Split admission and execution of a job between two Lambdas joined by SQS.

The API Lambda stores the job in DynamoDB with status `QUEUED`, sends its identifier to the queue, and returns `202` with `jobId`.

The worker Lambda receives the message, conditionally moves the job to `RUNNING`, calls the provider, and stores the result or the error.

The client obtains the state and the result with separate GET requests. A WebSocket can notify that processing has finished.

## Alternatives

1. Waiting for generation inside the POST - does not fit operations longer than the HTTP integration limit.
2. An asynchronous provider API with a webhook - outside the initial conditions of the chosen integration.

## Rationale

SQS separates fast admission of a job from long execution, buffers messages, and makes it possible to limit how much Lambda concurrency is consumed.

Job state is stored apart from the queue and from the client connection. The current bounded process does not need a separate orchestration.

## Trade-offs and limitations

- The Lambda keeps running, and is billed, for the whole time spent waiting on the model.
- Asynchrony holds relative to the client; the call to the provider stays synchronous.
- The queue does not shorten generation time and does not guarantee a minimum cost.
- Redelivery requires idempotency and a conditional claim of the job.
- The DynamoDB write and the SQS send are not atomic; an incomplete enqueue has to be recovered.
- A failure after the provider has responded can spend money with no result saved.
- Job duration is limited by the integration timeout.

## Revisit conditions

- Waiting on the provider becomes a material cost, or it occupies concurrency that other functions need.
- Transformations no longer fit inside the integration timeout.
- After a move to a model API with a webhook, further work is required: splitting start from completion, handling the callback, and a separate limit on unfinished generations. SQS can remain in that case.
