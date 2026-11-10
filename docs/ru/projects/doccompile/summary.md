# Краткое описание

## Статус

Завершённый продуктовый и архитектурный эксперимент. DocCompile вырос из docs-as-code PDF-рендера в систему компиляции и публикации документов с контуром оплаты ИИ-преобразований.

Дальнейшее развитие заморожено после проверки наполненности рынка: редактор и PDF-рендер оказались зрелой наполненной рынкой, а желание купить контролируемое ИИ-преобразование не было достаточно подтверждено. Следующая архитектура Компилятора / Харнесса сохранена как целевое видение продукта.

## Роль

Основатель / System Analyst / Solution Architect: формализация требований, первичный доменный и system design, проработка архитектуры AWS, имплементация в агентном цикле ИИ, интеграция биллинга и финальное решение о завершении проекта.

## Стек

Frontend: React 19; AWS CloudFront, private S3/OAC;
Backend: API Gateway, Lambda, DynamoDB, Cognito, OpenAI API LLM provider; Paddle;  
Deployment: GitHub Actions + OIDC; Terraform. 

## Что реализовано

- Markdown / GFM + Mermaid + архитектурные иконки Iconify + локальные ассеты;
- Стили, print layout и PDF-рендеринг;
- запуск на стороне клиента без передачи документов на сервер;
- бессервернный бэкенд;
- Cognito аутентификация и RBAC;
- Админка;
- Версионированные промты;
- асинхронные задачи трансформации;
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
