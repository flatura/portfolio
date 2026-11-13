# Заметки проверки

Чтение 2026-11-09. Каталог `docs/portfolio/procloom`. Сборки подключают тематические файлы через `include-markdown` с `heading-offset=1`. Этот файл в сборки не входит, и публичные страницы на него не ссылаются.

## Коммит

Локальный `HEAD` на `main`: `3f62d33ed6217ab72a87b58eff8937e34bec2d32`, короткий `3f62d33`, дата `2026-10-18 23:13:31 +0300`, сообщение `fix(infra): make the Lambda concurrency reservation configurable`.

Сохранённый `origin/main`: `dcf8169443e8181f3f0708ea4b144548d51ce0e7`, короткий `dcf8169`.

`git rev-list --left-right --count origin/main...HEAD` напечатал `0 3`. Три локальных коммита поверх сохранённого ref:

- `71e11d2` feat(telemetry): enable telemetry feature in production configuration
- `ad9def3` fix(telemetry): disable telemetry feature in example configuration
- `3f62d33` сообщение выше

`git ls-remote --heads origin` в этой оболочке вернул ветки. `refs/heads/main` равен сохранённому `dcf8169`. URL remote сюда не переписан. Анонимный HTTP к тому же адресу этот проход не повторял. Страницы цитируют пути модулей.

`git status --short -- docs/portfolio/procloom` показывает каталог как неотслеживаемый. Тексты кейса в `3f62d33` не входят.

## Карта доказательств

Ниже утверждения страниц и файлы, которые я открыл. Тестовые файлы прочитаны как текст. Запуск тестов в этот проход не входит.

- Фикстура `packages/language/fixtures/valid/steak.tickflow` совпадает с блоком в `09-roadmap-and-demonstration.md`. Рядом есть вторая копия, `packages/compiler/fixtures/valid/steak.tickflow`. Демо цитирует языковую.
- `packages/language/src/values.test.ts` ждёт от голого `2`, от `2m` и от `120s` одно значение, `120000` мс. Тот же файл ждёт от `0.1m` значение `6000`. Это строки ожидания, не прогон.
- `packages/language/package.json` объявляет `chevrotain` `13.2.0`. Поиск по остальным `package.json` это имя не нашёл.
- `apps/web/package.json`: `react` `19.3.0`, `vite` `8.3.3`, `@codemirror/view` `6.43.14`. Корень репозитория: `node` `>=24 <25`.
- `packages/ui/src/index.ts` состоит из `export {}`.
- `apps/web/src/sharing/limits.ts`: `MAX_FRAGMENT_CHARS` `16384`, `MAX_COMPRESSED_BYTES` `12288`, `MAX_SOURCE_BYTES` `100000`, `MAX_URL_CHARS` `20480`, ключ фрагмента `tickflow`, версия транспорта `v1`.
- `packages/persistence-web/src/coordination.ts` задаёт `LEASE_DURATION_MS` `6000`, `HEARTBEAT_INTERVAL_MS` `2000` и `ACTIVITY_THROTTLE_MS` `1000`. `packages/persistence-web/src/ledger.ts` задаёт `DELIVERY_WINDOW_MS` `2000`. README того же пакета повторяет эти числа и базу `tickflow-local`.
- `packages/runtime-web/src/cross-tab.ts` задаёт канал `tickflow-local-v1`.
- `docs/delivery/plans/implementation-plan-E05.md` называет четыре хранилища: `drafts`, `executions`, `ledger`, `metadata`.
- `docs/architecture/adr/` содержит один файл, `ADR-007-parser-implementation.md`. В шапке статус Accepted и дата `2026-10-08`.
- `docs/discovery/14_adr-register.md`: ADR-020 Accepted (PWA как офлайн-оболочка), ADR-029 Accepted (Apache-2.0), ADR-032 Proposed for future Discovery, ADR-033 Proposed, ADR-035 Accepted.
- Планы лежат в `docs/delivery/plans`: `implementation-plan-E1.md` и файлы `implementation-plan-E02.md` по `implementation-plan-E09.md`.
- Workflow: `.github/workflows/ci.yml`, `deploy-production.yml`, `infra.yml`.
- `AGENTS.md` задаёт GATE 1 до прогона эпика и GATE 2 после верификации. Там же агентам запрещены push, merge и deploy. В `.opencode/agents` лежат architect, implementer, reviewer, verifier и epic-orchestrator.
- `tests/architecture/boundaries.test.ts` содержит случаи `import-react` для `packages/runtime-core`. Файл не запускался.
- Поиск `serviceWorker` по `ts`, `tsx`, `js`, `json` и `html` пуст. Файлов `LICENSE`, `*.webmanifest` и `sw.js` нет.
- Поиск `new Notification` и `Notification.requestPermission` по `ts` и `tsx` пуст.
- `docs/telemetry/README.md` описывает клиент в репозитории, выключенный по умолчанию, и говорит, что в живом AWS ничего не развёрнуто и не наблюдалось. Пример URL из этого readme я не копирую.
- `docs/delivery/verification/E08-verification.md` в одном файле держит раунды `FAIL`, затем `MAJOR`, затем `PASS_WITH_MINOR`. Тот же файл ставит final-HEAD verification в `NOT RUN` / `PENDING` и GATE 2 в `PENDING`.
- `procloom.app` в день чтения: HTTP 200, `Server: AmazonS3`, заголовок `Via` содержит CloudFront, `Last-Modified: Sun, 18 Oct 2026 08:48:26 GMT`, `x-amz-meta-release-sha` равен полному `dcf8169`. Тело HTML: `title` ProcLoom, один script модуля, `<div id="root">`. UI я не открывал.
- У того же ответа есть CSP. `connect-src` называет один https-хост, длина токена 57. Сам хост, идентификаторы и имя шлюза в заметку не входят. `frame-ancestors` равен источнику схемы `https:`.

## Расхождения

- Опубликованный объект и `refs/heads/main` на remote совпадают с `dcf8169`. Локальный `HEAD` на три коммита дальше. Страницы это уже пишут. Заголовок дня чтения это подтверждает. Поведение локального `HEAD` на `procloom.app` из совпадения дат не выводится.
- ADR-020 в регистре имеет статус Accepted. В дереве нет service worker и нет web manifest. `apps/web/README.md` оставляет PWA как незаконченную работу. Страницы ставят этот пробел в Planned.
- ADR-029 и discovery называют Apache-2.0. Файла `LICENSE` нет. Страницы ставят лицензию в Hypothesis.
- `AGENTS.md` зовёт файл плана `implementation-plan-E##.md`. Файл основания называется `implementation-plan-E1.md`, с одной цифрой. Остальные планы идут от `E02` до `E09`.
- Readme телеметрии говорит, что в живом AWS ничего не развёрнуто и не наблюдалось. Ответ `procloom.app` при этом несёт `connect-src` на один хост. Запрос на этот хост я не отправлял. Заголовок не показывает, что приём событий ответил. Живой приём остаётся со статусом Not verified. Страницы хост не копируют. Три локальных коммита после `dcf8169` в опубликованный sha не входят.
- Отчёты верификации расходятся внутри одного файла. Пример: `docs/delivery/verification/E08-verification.md`, раунды выше. Свежим прогоном я их не считал. Страницы ставят тесты и демо в Not verified.
- Каталог `node_modules` на диске есть. Этот проход туда ничего не ставил и скрипты тестов не запускал. Страницы говорят, что зависимости для чтения не устанавливались.

## Проверки

В этом проходе выполнены:

- `git rev-parse HEAD`, `git rev-parse origin/main`, `git log -4 --oneline`, `git rev-list --left-right --count origin/main...HEAD`, `git status --short -- docs/portfolio/procloom`
- `git ls-remote --heads origin` (URL в отчёт не включён)
- `curl -sI` и `curl -s` к `https://procloom.app`
- разбор CSP: имена директив и число хостов, без печати чужого хоста
- поиск по `docs/portfolio/procloom/**/*.md`: длинное тире, среднее тире, ёлочки, фигурные кавычки, ограждение с языком text
- поиск фраз из списка голоса, шаблона жирного поля с двоеточием, заголовков с капитализацией каждого слова, баланса ограждений и относительных ссылок
- `Test-Path` для `node_modules` и `LICENSE`
- чтение файлов из карты выше

Не входили в проход: `npm install`, vitest, Playwright, Terraform, workflow, `mkdocs-include-markdown-plugin`, рендер Mermaid, UI ProcLoom, запрос на хост из CSP.

## Голос и разметка

Скрипт по каталогу до записи сборок: запретных знаков нет, фраз из списка нет, жирного поля с двоеточием нет. Эвристика "каждое значимое слово заголовка с большой буквы" совпадений не дала. Ранняя оценка длины карточки, 338 слов, этим проходом не воспроизведена.

Ограждения mermaid: восемь. Первая строка каждого: `flowchart`, `stateDiagram-v2` или `sequenceDiagram`. Число `subgraph` совпало с числом `end`. В `09` один блок `tickflow`, текст совпал с языковой фикстурой. Других видов ограждений нет. Рендерер не вызывался. Плагин include не вызывался.

Жирные места на тематических страницах: короткие строки в контексте, ярлыки `BR-`, `RULE-` и `CON-`, названия режимов отказа. Поля trade-off записаны заголовками `#### Context` и соседними. Хвостовые абзацы секций не повторяют страницу отдельной формулой итога.

Пустой поиск по списку фраз фиксирует отсутствие перечисленных строк. Оценки детектора у этого прогона нет.

Повторный прогон после записи сборок и этого файла: запретных знаков нет, фраз из списка нет, битых относительных ссылок нет, директив `include-markdown` с `heading-offset=1` ровно 30, все пути на месте. `verification-notes.md` ни одна сборка не подключает. Эвристика капитализации поймала один заголовок второго уровня, `Architecture Decision Records`, в `all-in-one.md`. Это имя шаблонного H1 и пункт содержания. Я его оставил. По ограждениям mermaid скрипт, уже со снятым отступом, не нашёл пустого блока, чужой первой строки, разъехавшихся `subgraph`/`end` и разъехавшихся `loop`/`end`.

## Проверка пакета

Повтор 2026-11-09, после сборки страниц. Каталог тот же. Этот файл по-прежнему не входит в сборки.

Скрипт по всем 18 файлам `.md`: длинного тире, среднего тире, ёлочек, фигурных кавычек и ограждения с языком text нет. Фраз из списка голоса нет. Жирного поля с двоеточием нет. Внешних markdown-ссылок нет, относительные цели на месте. Директив `include-markdown` с `heading-offset=1` снова 30. Подстрока `include-markdown` встречается 36 раз: шесть из них в этих заметках, не в директивах. Ограждения mermaid по-прежнему восемь, пустых нет, первая строка своя, `subgraph` сходится с `end`, `loop` сходится с `end`. Другой язык ограждения один, `tickflow`, в демонстрации. Рендерер и плагин include не вызывались.

Эвристика капитализации снова помечает один заголовок, `Architecture Decision Records` в `all-in-one.md`. Это шаблонное имя H1, им же назван пункт содержания. Я его оставил. Пять линий `---` стоят только между шестью нумерованными trade-off. Других нет.

Карточка `summary.md`: 331 слово из букв и цифр, 352 токена по пробелам. Оба числа внутри 250-400. Прежние 338 пробельный подсчёт текущего файла не даёт.

Чтение против формы английского образца. Имя образца и путь к нему на публичные страницы не вынесены. Быстрый путь, состав сборок, карточка, короткие key decisions, нумерованные trade-off с полями Context, Decision, Rejected alternative, Rationale, Trade-offs, Compensating measures, Review trigger, одна таблица фаз и текстовое демо совпадают с этой формой. Нижние заголовки здесь в sentence case. `04` называется My role и AI usage и не забирает каждое ревью себе. Абзац в конце проблемы называет, что делает страница. Это тот же ход, что у образца, а не формула итога. Жирные места остались метками и тремя строками боли в контексте. `workflow` на публичных страницах три раза: файлы GitHub Actions и чужой класс "workflow suite" в списке того, чем продукт не является. `pipeline` три раза, и все про путь компиляции. `platform`, `solution` и `journey` в публичном тексте нет.

Правки этого прохода:

- `01-overview.md`: анонимный запрос к git remote закончился HTTP 404. Прежняя фраза "did not answer" этого кода не называла.
- `07-security-quality-and-operations.md`: снята фраза про tenant isolation. Граница записана как профиль браузера, потолки исходника и текст процедуры. Стоимость CloudFront и S3 приведена к формулировке discovery: ожидаемая фиксированная стоимость на трафике Alpha, negligible.
- `08-decisions-trade-offs-and-risks.md`: снято "hobby-scale bill". На его месте та же формулировка discovery.
- Карта выше: `LEASE_DURATION_MS`, пульс и троттлинг лежат в `coordination.ts`, окно доставки в `ledger.ts`. README эти числа повторяет.

Повторно сверено с деревом, без прогона тестов: `HEAD` `3f62d33`, сохранённый `origin/main` и `refs/heads/main` у `git ls-remote` равны `dcf8169`, `origin/main...HEAD` даёт `0 3`. Фикстура стейка совпадает с блоком в `09`. В `values.test.ts` есть ожидания `120_000` и `6000`. Зависимость `chevrotain` `13.2.0` есть только в `packages/language/package.json`. Команды runtime-core, четыре store, аренда 6000 мс, окно 2000 мс, канал `tickflow-local-v1`, коды `TF-L001`...`TF-R003`, лимиты 100000 / 10000 / 100, события embed и десять имён телеметрии на месте. Регистр ADR сходится с номерами на страницах. `packages/ui/src/index.ts` это `export {}`. `LICENSE` нет. `node_modules` на диске есть. Этот проход туда ничего не ставил. Файл `*.webmanifest` нашёлся только внутри `node_modules`. Terraform и три workflow прочитаны как файлы, не запущены. Публичный блок бакета закрыт, роль деплоя в дереве есть.

`https://procloom.app`: HTTP 200, `Last-Modified: Sun, 18 Oct 2026 08:48:26 GMT`, `Server: AmazonS3`, в `Via` есть CloudFront, `x-amz-meta-release-sha` равен полному `dcf8169`. В теле title ProcLoom, один script модуля, `<div id="root">`. UI не открывался. В CSP по-прежнему один https-хост в `connect-src`, длина 57. Хост не записан. У `frame-ancestors` один токен длины 6, как у уже названного источника схемы. Запроса на хост из CSP не было.

Анонимный HTTP к git remote: один редирект, конечный код 404. Адрес remote в заметку не входит. `git diff --stat` по `docs/portfolio/procloom` пуст, потому что каталог не отслеживается. `git status --short` показывает только `docs/portfolio/`, и внутри него лежит один этот каталог. Коммита нет.

Не сделано: `npm install`, vitest, Playwright, `terraform apply`, workflow, `mkdocs-include-markdown-plugin`, рендер Mermaid, прогон UI, запрос телеметрии. Пустой поиск фраз не является оценкой детектора.

Открыто: поведение локального `HEAD` на опубликованной оболочке из совпадения дат не следует. Живой приём телеметрии не проверялся. Свежим прогоном отчёты верификации не становились. Файла лицензии нет. Отдельный обход `sw.js` по дереву этот проход не повторял. В корне файла нет, а прежний поиск по исходникам был пуст.
