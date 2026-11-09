# Краткое описание

## Статус

Завершённый продуктовый и архитектурный эксперимент. DocCompile вырос из local-first docs-as-code publisher в working serverless SaaS с AI-трансформациями, identity/RBAC, runtime configuration, credits и billing contour.

Активное feature-развитие заморожено после конкурентной проверки: renderer/editor-слой оказался зрелой commodity-категорией, а willingness to pay за controlled AI transformation не была достаточно подтверждена. Следующая архитектура Compiler / Harness сохранена как design exploration, а не как незавершённый roadmap.

## Роль

Основатель / System Analyst / Solution Architect: product discovery, requirements, domain/system design, AWS architecture, implementation ownership, security/privacy/cost trade-offs, AI workflow, billing integration и финальное stop decision.

## Стек

Client SPA; AWS CloudFront, private S3/OAC, API Gateway, Lambda, DynamoDB, Cognito; Terraform; GitHub Actions + OIDC; external replaceable LLM provider; Paddle.

Точный production state отдельных интеграций следует подтверждать по продуктовому репозиторию.

## Что построено

- portable Markdown / GFM + Mermaid + architecture icons + local assets;
- professional themes, print layout и PDF;
- local-first document processing;
- serverless SaaS backend;
- Cognito authentication и RBAC;
- admin control plane;
- runtime/versioned prompts с publish/rollback;
- asynchronous AI transformation jobs;
- credits / cost controls;
- commercial billing contour.

## Что было исследовано, но не реализовано

- generic Transformation Harness;
- Artifact Contract;
- Evidence / Canonical Fact Model;
- Step Functions generate/validate/verify/repair workflow;
- Situations / multi-artifact consistency;
- Patch Compile;
- Git/CLI integration.

Эти элементы остановлены сознательно после product re-evaluation.

## Профессиональная ценность проекта

DocCompile демонстрирует end-to-end solution ownership:

- от discovery и требований до production AWS;
- разделение local data plane, authenticated SaaS operations и admin control plane;
- явные NFR по privacy, security, cost, operability и change isolation;
- controlled LLM integration вместо «чат + prompt»;
- архитектурные trade-offs и triggers for reconsideration;
- способность остановить дальнейшее усложнение, когда продуктовая дифференциация не подтверждена.

## Главный вывод

> Good architecture cannot compensate for weak product differentiation.

Стоимость написания следующей функции резко упала. Стоимость доказательства того, что функция кому-то действительно нужна, что ради неё переключатся, заплатят и вернутся, — нет.

Поэтому финальный результат DocCompile — не только working SaaS, но и проверенный на практике принцип: **строить следующую архитектурную ступень нужно после доказательства спроса, а не потому, что её стало дёшево реализовать.**
