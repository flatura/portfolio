# Ретроспектива DocCompile

## Исходная гипотеза

DocCompile начинался как способ убрать последнюю ручную милю:

```text
Markdown / LLM output
→ Mermaid / architecture assets
→ professional layout
→ PDF
```

Проблема существовала и была понятна лично автору проекта. Это сделало dogfooding простым, но одновременно создало риск спутать собственную потребность с достаточно большим внешним рынком.

## Что получилось

Проект перестал быть демо и дошёл до полноценного SaaS-контура:

- local-first publishing;
- AWS serverless infrastructure;
- authentication / RBAC;
- admin control plane;
- versioned runtime prompts;
- asynchronous AI transformations;
- credits and cost limits;
- Paddle billing contour;
- Terraform + CI/CD.

С инженерной точки зрения гипотеза была доведена намного дальше обычного pet project.

## Что изменило оценку

Поздняя конкурентная проверка показала зрелые бесплатные инструменты, закрывающие большую часть renderer/editor problem space. Добавление ещё одной editor capability перестало быть доказательством ценности.

Следующая гипотеза — controlled AI document transformation — была архитектурно сильнее, но коммерчески оставалась непроверенной.

Возникло расхождение:

```text
technical confidence       high
architecture depth         high
implementation speed       high

validated differentiation  low
switching evidence         low
willingness to pay         unproven
distribution               unproven
```

Это и стало основанием остановить дальнейшую разработку.

## Ошибка процесса

Главная ошибка была не в выборе Markdown или AWS и не в конкретном архитектурном решении.

Ошибка — **слишком раннее снижение технической неопределённости при слишком позднем снижении рыночной неопределённости**.

AI-assisted coding сделал следующий epic дешёвым психологически и технически. Поэтому каждый следующий шаг выглядел рациональным:

```text
renderer works
→ add Mermaid
→ add assets
→ add PDF
→ add auth
→ add AI
→ add credits
→ add billing
→ design Harness
```

Но накопление реализованных capability не заменяет доказательство спроса.

## Главный предпринимательский вывод

Для следующего соло-продукта порядок должен быть другим:

```text
problem
→ alternatives
→ target users
→ switching evidence
→ manual / ugly solution
→ repeated usage
→ willingness to pay
→ smallest product
→ architecture proportional to proven demand
```

Не наоборот.

## Главный архитектурный вывод

Архитектор отвечает не только за возможность эволюции системы.

Он также должен видеть момент, когда **эволюция системы больше не является правильной инвестицией**.

В DocCompile следующая архитектура была понятна: Artifact Contracts, evidence model, deterministic validation, semantic verification, bounded repair, Step Functions orchestration.

Решение не строить её — такой же архитектурный выбор, как решение использовать Cognito вместо собственного auth или SQS вместо синхронного long-running request.

## Что остаётся ценным

Проект остаётся сильным портфолио-кейсом, потому что показывает:

- requirements → architecture → implementation → production;
- client-side vs server-side boundaries;
- identity vs authorization vs billing;
- async job lifecycle;
- runtime configuration and rollback;
- variable-cost AI economics;
- privacy and security trade-offs;
- reproducible infrastructure;
- product pivot;
- stop decision.

Финальный урок проекта:

> **Cheap code makes product judgment more important, not less.**
