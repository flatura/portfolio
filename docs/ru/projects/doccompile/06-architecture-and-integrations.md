# Архитектура и интеграции

## Текущая архитектура

Реализованная система — клиентский SPA с serverless-бэкендом AWS для аутентификации, биллинга, конфигурации поведения системы и AI-задач.

```text
Browser SPA
    -> CloudFront
    -> private S3 origin (OAC)

Аутентифицированные / серверные операции:
Browser
    -> API Gateway
    -> Lambda
    -> DynamoDB / SQS / внешние сервисы
```

Тела больших документов не являются payload бэкенда по умолчанию. Локальный рендеринг, Mermaid, темы, ассеты и операции с PDF выполняются в браузере клиента. Содержимое отправляется на сервер, когда пользователь явно запускает AI-трансформацию.

AI-обработка использует асинхронную модель задач вокруг серверных workers и внешнего LLM-провайдера. 

C4 Контейнерная Диаграмма архитектуры DocCompile:
```mermaid
    C4Container
    title C4 Диаграмма контейнеров DocCompile

    Person(user, "Пользователь")
    Person(admin, "Администратор")

    System_Boundary(sys, "DocCompile") {
      Container(spa, "SPA", "Browser", "Локальный Markdown, Mermaid, PDF, UI компиляции")
      Container(cdn, "CloudFront", "CDN", "TLS, кэш, OAC к private origin")
      Container(static, "Frontend origin", "S3", "Статические ассеты клиентского SPA")
      Container(api, "API", "API Gateway + Lambda", "Задачи, кредиты, admin, billing hooks")
      ContainerDb(db, "Состояние", "DynamoDB", "Задачи, кредиты, конфиг, промпты")
    }

    Boundary(ext, "Внешние", "") {
      Container_Ext(cognito, "Cognito", "Аутентификация")
      Container_Ext(llm, "LLM-провайдер", "API генерации")
      Container_Ext(paddle, "Paddle", "Платежи")
    }

    Rel(user, spa, "Использует локально")
    Rel(admin, spa, "Административная control plane")
    Rel(spa, cdn, "Загружает UI", "HTTPS")
    Rel(cdn, static, "Origin", "OAC")
    Rel(spa, cognito, "Вход")
    Rel(spa, api, "Аутентифицированные вызовы", "HTTPS JWT")
    Rel(api, db, "Читает/пишет")
    Rel(api, llm, "Задачи трансформации")
    Rel(api, paddle, "Webhooks / checkout")
```

UML Диаграмма архитектуры DocCompile:
```mermaid
architecture-beta
    service front(aws:cloudfront)[CloudFront]
    service static(aws:simple-storage-service)[Private S3 origin]
    service api(aws:api-gateway)[API Gateway]
    service lambda(aws:lambda)[Lambda]
    service dynamo(aws:dynamodb)[DynamoDB]
    service cognito(aws:cognito)[Cognito]
    service browser(logos:chrome)[Browser]
    service llm(logos:openai)[LLM provider]
    service paddle(logos:webhooks)[Paddle]

    browser:T --> B:front
    front:T --> B:static
    browser:R --> L:cognito
    browser:B --> T:api
    api:R --> L:lambda
    lambda:R --> L:dynamo
    lambda:B --> T:llm
    lambda:T --> B:paddle
```

Инфраструктура управляется Terraform. Деплои идут через GitHub Actions с OIDC. См. [ADR-003](decisions/ADR-003-serverless.md), [ADR-004](decisions/ADR-004-aws.md) и [ADR-005](decisions/ADR-005-terraform.md).

### Потоки интеграции

**Локальная публикация.** Браузер загружает SPA с CloudFront, рендерит Markdown / Mermaid локально и экспортирует PDF локально. Загрузки документа нет.

**Аутентифицированная компиляция.** Пользователь входит через Cognito, отправляет задачу трансформации через API Gateway, тратит кредиты и получает результат, когда worker завершается. LLM-провайдер - деталь реализации за этой задачей.

**Биллинг.** Checkout и покупка подписки / кредитов идут через Paddle. Бэкенд доверяет проверенным webhooks, а не браузеру, для платных entitlements.

**Администрирование.** Повышенные роли меняют runtime-конфигурацию и версии промптов, просматривают историю трансформаций и откатывают опубликованную конфигурацию промптов.

## Исследованная следующая архитектура — не реализована

Как следующая архитектурная ступень был спроектирован универсальный Transformation Harness. В нём не должно быть жёстко прошитых ветвей вида `if Resume` / `if ADR` / `if Requirements`. Он исполняет контракт, который поставляет Compiler.

Source -> Suitability -> Fact / Evidence Extraction -> Generation -> Deterministic Validation -> Semantic Checking -> Repair -> Final Validation -> Artifact Contract
  ↓


Направление оркестрации:

API -> Step Functions -> Generic Stages / Workers -> External LLM Provider

```mermaid
flowchart TB
    api[API]
    sfn[Step Functions]
    suit[Suitability]
    gen[Generate]
    val[Deterministic validate]
    sem[Semantic check]
    repair[Bounded repair]
    fin[Finalize]
    llm[LLM provider]
    art[Artifact]

    api --> sfn
    sfn --> suit
    suit --> gen
    gen --> val
    val --> sem
    sem --> repair
    repair --> fin
    gen --> llm
    sem --> llm
    repair --> llm
    fin --> art
```

Возможности Harness (целевые): исполнение стадий, вызов модели, детерминированные валидаторы, семантические валидаторы, структурированные отчёты о нарушениях, ограниченные циклы ремонта, политики retry, provenance, учёт токенов / стоимости, трассировка исполнения, безопасные границы отмены.

Инвариант: добавление нового Compiler не должно требовать изменения ядра оркестрации Harness.

Код на коммите `c67b4a7` этот граф не исполняет. Задача идёт как API → SQS → одна Lambda-функция worker, с отдельным промптом на тип шаблона. `completionHarness.ts` только выбирает исход одного хода генерации. См. [ADR-009](decisions/ADR-009-harness.md).

### Будущее разделение compute

| Compute | Когда |
|---|---|
| Lambda | Лёгкие / serverless-стадии |
| ECS Fargate | Тяжёлые ограниченные workers (например Chromium / детерминированная публикация), когда лимитов Lambda недостаточно |
| EC2 / GPU | Только если self-hosted inference или устойчивая нагрузка позднее это оправдают |

Принцип: сначала serverless-оркестрация; специализированный compute только когда нагрузка его оправдывает. EC2 и контейнеры не входят в документированную текущую архитектуру.


## Архитектурный stop decision

Step Functions, generic Harness, Evidence Model и специализированный compute не были реализованы не из-за технического блокера. После конкурентной проверки они перестали быть рациональным следующим вложением.

Это сознательная граница:

```text
implemented architecture -> working SaaS contour -> next architecture designed -> product value not validated -> do not implement the next layer
```

Запись решения — [PDR-001](decisions/PDR-001-product-freeze.md).