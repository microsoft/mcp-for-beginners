# Сводка о разрыве между учебным курсом и production: отчёт о реализации

Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Дата отчёта:** 2026-12-05.
**Сводка:** «MCP для начинающих: чего не хватает текущему курсу до готовности к production»,
проверено `063e064` на соответствие стабильной редакции от 2026-07-28.
**Основа ветки:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Объём:** англоязычные источники в модулях 00–12, корневые документы и CI. Файлы в
`translations/` и `translated_images/` не редактировались.

> [!NOTE]
> Этот отчёт заменяет утверждения о незакрытых пробелах в
> [инвентаризации миграции от 2026-07-28](mcp-2026-07-28-migration.md) там, где эти два документа
> расходятся. Инвентаризация оставлена без изменений как датированная история аудита.

## Как читать результаты

**Недостающий барьер для клиента/сервера теперь реализован.** Сверка плана
5 декабря показала, что исходный барьер проверял только серверы. Последующее обновление
добавляет все 32 обязательных сценария вышестоящего клиента и негативный клиент, сохраняя
доказательства. Все 36 строк матрицы имеют статус OK по приведённым ниже/критериям фикстуры
это не сертификация готовности к production. Исправлены пять канонических
сбоев сервера; **29 явно оставлены в статусе
«не реализовано в рамках урока»**.

- **Проверено** означает, что поведение проверяется включённым в репозиторий тестом, который прошёл в
  описанной ниже среде.
- **Рассмотрено в обучении** означает, что урок объясняет правило, но в примерах курса нет исполняемой
  реализации. Причина указана.
- **НЕ ПРОВЕРЕНО** означает, что проверка не запускалась, с указанием причины.
- Статус OK в матрице пробелов означает, что рекомендованное в сводке действие
  выполнено, а соответствующая фикстура или тест прошли. Это не подтверждает корректность каждой
  реализации в курсе.

## Среда

| Инструмент | Используемая версия | Целевая версия в репозитории |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (недоступен на машине сборки; точный патч НЕ ПРОВЕРЕН) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Соответствие требованиям вышестоящей реализации | `@modelcontextprotocol/conformance@0.2.0-alpha.12` на версии `c37eec8` | См. [зафиксированную версию для проверки соответствия](#open-decisions-and-defaults) |

Все локальные запуски выполнялись в Windows 11. Пакеты устанавливались через внутреннее зеркало, поэтому установка из
публичного npm или PyPI НЕ ПРОВЕРЕНА.

Описанная выше локальная среда отличается от
[наблюдавшихся запусков GitHub Actions](#observed-github-actions). В
[датированных наблюдениях на удалённом узле](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
использовался тот же клиент Python, без учётных данных и вызовов инструментов.

## Воспроизведение раздела 10

| Команда | Результат |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 тестов пройдено, включая проверку/приёма Origin localhost 127.0.0.1 и отклонения внешнего Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 тестов пройдено |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | пройдено 8 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | пройдено 18 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | пройдено 6 |

Все пять команд повторно запускались 5 декабря после изменений в наблюдениях на удалённом узле.
После изменения для loopback-Origin повторно запускались протокольные тесты 3.17 и оба вышестоящих
запуска сервера: у учебного сервера 29 известных, 0 неожиданных и 0 устаревших
базовых проверок, а эталонная фикстура проходит все 37 обязательных сценариев
без базовой линии. Отдельно расширенный набор тестов миграции прошёл: **25 тестов,
21 под-тест**; в пяти тестах наблюдений используются только loopback или сохранённые кадры.

Проверка готовности HTTP в 3.18 больше не завершается по тайм-ауту при первом холодном запуске. Исправление
находится в [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ни одно утверждение не было ослаблено.

### Примеры CI и наборы тестов языков

Примерный запускатель [`samples_ci.py`](../../../.github/scripts/samples_ci.py), управляемый
с помощью [`samples.json`](../../../.github/samples.json). Его собственные модульные тесты пройдены (55 успешно,
включая выбор автономного набора тестов миграции при изменении удалённого захвата).
Это результаты отдельных наборов, а не общий процент успешного прохождения курса.

| Экосистема | Результат | Не запускалось и почему |
| --- | --- | --- |
| npm (TypeScript) | Пройдено | Нет |
| pip (Python) | Пройдено | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` НЕ ПРОВЕРЕНО (требуется хост AI Toolkit). Команда набора тестов модуля 05 проходит (пройдено 33), но установка в CI НЕ ПРОВЕРЕНА, поскольку зеркало отстаёт от `openai==3.61.0`, закреплённой вышестоящей версии Dependabot |
| NuGet (.NET) | Пройдено | Нет |
| Maven (Java) | Пройдено | Нет |
| Cargo (Rust) | Пройдено | `03-llm-client` и для `06-http-streaming` HTTP-сервера нужен компилятор C для `ring`/`aws-lc-sys`; на этой машине НЕ ПРОВЕРЕНО |
| Соответствие требованиям вышестоящей реализации | Последующие локальные запуски: 32 обязательных сценария клиента пройдены (402 проверки); 37 обязательных сценариев сервера фикстуры пройдены; оба отрицательных контрольных теста завершились именно ожидаемым образом; у канонического сервера 29 известных, 0 неожиданных и 0 устаревших сбоев | Более ранние запуски GitHub Actions на версии `def2bac38` проверяли только серверы и выявили 34 канонических сбоя; они не подтверждают результаты последующей проверки |

Обычный запуск `pytest` в `05-AdvancedTopics` ранее рекурсивно собирал папки лабораторных работ
где названия `client.py` и `server.py` совпадают.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) теперь ограничивает сбор
набором тестов модуля, как и команда CI. У лабораторных работ свои
`unittest` команды.

### Наблюдения в GitHub Actions

Запуск [проверки соответствия](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
успешно завершился **2026-12-05 в 01:58:02 UTC** для
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. В журналах указано:

- Канонический сервер: 34 известных базовых сбоя, 0 неожиданных, 0 устаревших.
- Сервер фикстуры: обязательные проверки прошли без сбоев.
- Отрицательная фикстура: код завершения 1 ровно для трёх ожидаемых проверок версии.

Запуск [примерного CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
для той же редакции успешно завершился **2026-12-05 в 02:08:12 UTC**:
все **58 заданий** завершились успешно (выборка плюс 57 примерных заданий). Сюда входят
тесты аутентификации TypeScript, драйверы протокола, Python/контракты .NET и наборы тестов/Rust.
Рабочий процесс выполнялся на `ubuntu-24.04`; пять языковых заданий урока 3.20, включая
новые тесты наблюдений на удалённом узле в автономном режиме, прошли. Это результаты
заданий рабочего процесса, а не общий процент успешно пройденных тестов курса.

Эти запуски заменяют более ранние свидетельства на версии `da9ffd081`, в том числе прежнюю оговорку отчёта
о незавершённой проверке Linux. Они подтверждают только указанную редакцию;
ни задание в очереди, ни успешный результат для более ранней редакции не подтверждают более новый коммит.

### Дополнительная проверка соответствия, 5 декабря

Новый барьер [для клиента](../.github/conformance/README.md#sdk-client-and-negative-client)
не имеет базовой линии сбоев. Пройдены все 32 обязательных сценария, включая
отрицательные сценарии для issuer, повышение уровня scope, метаданные, зеркалирование заголовков и MRTR.
Семь дополнительных информационных сценариев явно не поддерживаются этим
драйвером; сбои вышестоящей реализации для них сохранены отдельно.

Клиент с отсутствующими метаданными завершается с ошибкой только в случае
`request-metadata:sep-2575-client-populates-meta`. Семь тестов запускателя охватывают отсутствующие результаты, неожиданные успешные прохождения и неверные сбои. Два теста реального шлюза
охватывают исправленный поток подписки и метаданные идентификации. Все пять команд §10
сохраняют зафиксированные количества пройденных тестов после внесённых изменений.
Каноническая базовая линия сократилась с 34 до 29 после исправления буферизованных ответов listen,

добавления метаданных версии реплики и разрешения Origin только с loopback
в HTTP-реализациях языков для 3.17.
Каждая оставшаяся запись помечена как
; `not implemented in lesson scope`пример с двумя инструментами
не предоставляет возможности этих вышестоящих фикстур.
Отдельно полная эталонная фикстура проходит все 37 обязательных сценариев сервера
без базовой линии. Результат фикстуры не подтверждает корректность учебного примера.

Закреплённый `json-schema-ref-no-deref` мок клиента требует явно
выбранного более старого жизненного цикла. Его успешное прохождение доказывает безопасную `$ref` обработку, но не поддержку июльского протокола.
Драйвер фиксирует это исключение наряду с другими свидетельствами проверки протокола.

## Обновлённая матрица пробелов

В каждой строке сохранена формулировка области из сводки. Номера строк в сводке относятся
к проверенному коммиту.

| Область спецификации | Было | Стало | Свидетельство | Остаточная проблема или блокер |
| --- | --- | --- | --- | --- |
| Современный конверт запроса и ошибки версии | OK | OK | Аннотированный конверт в [первом сервере](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) проверки `-32022` с использованием `supported`/`requested` | Нет |
| Должен ли клиент сначала обнаружить сервер? | НЕВЕРНО | OK | [Инспектор](../03-GettingStarted/13-mcp-inspector/README.md) теперь сообщает: «этот клиент сначала выполняет обнаружение» — и показывает два допустимых первых запроса; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) отправляет `tools/list` как первый современный запрос в пяти языках | Нет |
| Поля идентификации и аутентификация | НЕСОГЛАСОВАННО | OK | [Безопасность](../02-Security/README.md) и [Основные понятия](../01-CoreConcepts/README.md) согласуются: идентификация — это рекомендация SHOULD и соглашение для примеров. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Нет |
| Совместимость stdio и резервный вариант | ПОВЕРХНОСТНО | OK | Сохранённые узлы в [уроке 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 тестов, включая средства защиты наблюдений на удалённом узле) а также реализации на TypeScript, C#, Rust и Java. Ошибки разрешений отделены от резервного варианта | Наблюдения на удалённом узле не подтверждают поддержку размещённого сервиса в июле |
| Нет сессий; дескрипторы, выдаваемые сервером | OK | OK | Формулировка «билет заявки» в [3.17](../03-GettingStarted/17-stateless-core/README.md); дескриптор вызывающей стороны A отклонён для вызывающей стороны B в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Нет |
| Обязательные HTTP-заголовки и устаревший GET | OK | OK | Отрицательные проверки заголовков повторно используются в [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), в том числе `test_tools_list_without_mcp_name_passes` | Нет |
| Зеркалирование пользовательских параметров и политика шлюза | ПОВЕРХНОСТНО | OK | [Лабораторная работа по шлюзам](../05-AdvancedTopics/mcp-gateway-policy/README.md): аннотированные несекретные `region`, допустимые/недопустимые аннотации, несовпадение тела; Python (44 теста) и [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Необязательная политика APIM не применяется к работающему шлюзу (НЕ ПРОВЕРЕНО; платные ресурсы отсутствуют) |
| Отброшенный ответ SSE, повторные попытки | ПОВЕРХНОСТНО | OK | Тесты шлюза на отбрасывание ответов (новый идентификатор запроса не приводит к повторной записи); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [трассировки realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | В трассировках realtime используются транспортные механизмы в памяти |
| Подписки и уведомления о запросах | ПОВЕРХНОСТНО | OK | [Урок 3.19](../03-GettingStarted/19-subscriptions/README.md): подтверждение, фильтр, идентификатор подписки, отключение и повторное прослушивание, `test_graceful_close_then_relisten_and_refetch`; [регистратор протокола](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | только Python |
| Поля кэша и стабильный порядок инструментов | OK | OK | проверки 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Нет |
| Частный кэш, постраничная выдача, экономика кэширования prompt | ПОВЕРХНОСТНО | OK | [Лабораторная работа по кэшированию](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: холодные/прогретые/и просроченные счётчики, разные курсоры, переключение вызывающей стороны, одна `listChanged` инвалидация, MRTR никогда не кэшируется, стабильность префикса prompt измеряется отдельно); [Порт на TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Стабильность префикса prompt измеряется в байтах, а не по попаданиям в кэш провайдера |
| Ошибки ресурсов и зарезервированные ошибки | ОК | ОК | Краткий справочник по ошибкам в [руководстве от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) охватывает `-32021`, старый сервер `-32002` и зарезервированный диапазон | Нет |
| Удалённые методы и устаревшее ведение журнала | ОК | ОК | Примечание об уровне журнала в справочной карточке; `ping` и `logging/setLevel` возвращаются `404` с `-32601` в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Нет |
| Передача трассировки через переход MCP | ЧАСТИЧНО | ОК | Утверждения W3C `traceparent`/`tracestate`/`baggage` в тестах шлюза; коррелированные трассировки в двух процессах в [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Серверная часть экспортера не запускается |
| MRTR и `resultType` | ОК | ОК | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) отклоняет неизвестное значение и ограничивает действие правила «отсутствует означает полное» более ранними узлами | Нет |
| Запрос в режиме URL | ЧАСТИЧНО | ОК | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): точный адрес назначения, согласие, без предварительной загрузки, никаких секретов во фреймах, повторная попытка для получения результата, без `elicitation/complete`; паритет с Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Браузер не запускается; адрес назначения — локальная тестовая заглушка |
| Корневые каталоги/Сэмплирование как концепции совместимости | ОК | ОК | [3.14](../03-GettingStarted/14-sampling/README.md) сохраняет свой URL и перенаправление; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) начинает с явных аргументов; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) — это «Вызвать модель напрямую» | Нет |
| Согласование универсальных расширений | ЧАСТИЧНО | ОК | Один и тот же запрос с расширением и без него в [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) и [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); резервный вариант EMA при отсутствии поддержки | Нет |
| Политика выпуска расширений | УСТАРЕЛО | ОК | Экспериментальный, бета- и стабильный статус, а также поддержка на уровне пакета, протокола и хоста — в [руководстве от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Нет |
| Асинхронные задачи | ЧАСТИЧНО | ОК | [Лабораторная работа по Tasks](../05-AdvancedTopics/mcp-tasks/README.md): по выбору пользователя, немедленный вызов или задача, перезапуск, опрос с джиттером, `tasks/update`, конечный результат, намерение отменить, неверный вызывающий; Python (21 тест) и C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Спецификация Tasks закреплена на версии `ext-tasks@cc9aaac`; лабораторных работ по Tasks для TypeScript и Rust нет |
| Приложения MCP | ОК | ОК | Сравнение с хостом без пользовательского интерфейса в [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Нет |
| Расширение для управляемой корпоративной аутентификации и M2M | ОТСУТСТВУЕТ | ОК | [Дополнительный корпоративный материал](../05-AdvancedTopics/mcp-enterprise-auth/README.md): семь стенограмм HTTP, Python (33 теста) и TypeScript (13); три отдельные аудитории, отклонение неверной аудитории и резервный вариант при отсутствии поддержки | Только локальные издатели: реальные Entra и Okta, утверждения SAML и `server/discover` тестовой конфигурации НЕ ПРОВЕРЕНЫ |
| Skills, карточки серверов, события | ОТСУТСТВУЕТ | ОК | [Страница сравнения](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) с этапом и датой; одна ограниченная дополнительная тема в [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 тестов); проверки карточек и навыков в [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Навыки проверяются только на стороне хоста |
| OAuth, метаданные ресурсов, CIMD/DCR | ОК | ОК | Порядок регистрации указан в [разделе «Безопасность»](../02-Security/README.md); тест резервного сценария DCR сохранён | Нет |
| Проверки на смешение RFC 9207 | ОК | ОК | В уроке приведён пример `flow.test.ts` и названы три издателя | Нет |
| Области действия и пошаговое повышение привилегий | ЧАСТИЧНО | ОК | Объединение областей действия, ограниченные повторы, отказ сохраняет существующий доступ: тесты повышения привилегий шлюза | Нет браузерного потока PKCE (НЕ ПРОВЕРЕНО) |
| Токены обновления и обнаружение издателя по пути | ЧАСТИЧНО | ОК | Порядок обнаружения издателя по пути и отказанный токен обновления в корпоративных тестах; ни то ни другое не расширяет доступ | Нет |
| Передача токена, заместитель, SSRF, кража дескриптора | ОК | ОК | «Перехват дескриптора состояния» для современных конечных точек в [разделе «Безопасность»](../02-Security/README.md) | Нет |
| Отравление инструментов, внедрённый вывод инструментов, цепочка поставок | ЧАСТИЧНО | ОК | Автономная проверка в [разделе «Обнаружение и доверие»](../06-CommunityContributions/discover-vs-trust/README.md): изменённое описание требует нового подтверждения, вывод остаётся данными; проверки проектирования инструментов | Нет |
| Реестр/обнаружение/публикация | ЧАСТИЧНО | ОК | Локально `server.json` проверено по закреплённой схеме; идентификатор пакета и пространство имён согласованы; публичная отправка не выполняется | Нет |
| Inspector, контракты и регрессионное тестирование | ЧАСТИЧНО | ОК | [`conformance.yml`](../../../.github/workflows/conformance.yml) теперь включает 32 обязательных сценария клиента SDK и 37 обязательных сценариев тестового сервера, сохранённые записи протокола и негативные проверки с точной проверкой ошибок для обеих ролей; [результаты последующих проверок](#conformance-follow-up-december-5) | Для канонического сервера сохранены 29 проверок с пометкой `not implemented in lesson scope`; успешный результат тестовой конфигурации не сертифицирует его. Одна вышестоящая заглушка клиента явно помечена как устаревшая; семь информационных сценариев не поддерживаются этим драйвером. Inspector 2.17.0 остаётся НЕ ПРОВЕРЕНО |
| Масштабирование, бессерверная архитектура и стоимость/задержка | ЧАСТИЧНО | ОК | [Лабораторная работа с двумя репликами](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): отдельные процессы, общее хранилище, перезапущенная реплика, задержка и коррелированные трассировки (7 тестов) | Развёртывание ACA — дополнительная тема, не выполнялась (НЕ ПРОВЕРЕНО; платно) |
| Проектирование инструментов и структурированные результаты | ЧАСТИЧНО | ОК | [Проектирование инструментов](../08-BestPractices/tool-design/README.md) (37 тестов): массивы и скалярные результаты, ошибка схемы, ограниченная композиция, только локальный режим `$ref` | Выбор инструмента моделью проверяется детерминированной заглушкой, а не работающей моделью |
| Пустой курсор пагинации | ОК | ОК | Пустые и опущенные курсоры проверяются отдельно в [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Нет |
| Миграция между языками | НЕСООТВЕТСТВУЕТ | ОК | Одна [общая стенограмма протокола](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [карточки](../../../03-GettingStarted/20-migrate-legacy-peer/cards) для каждого языка; [матрица возможностей](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) с [датированными снимками Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) и ожидаемой проверкой неподдерживаемых современных возможностей | Go и Ruby представлены только справочными заметками; размещённые в Foundry редакции остаются НЕ ПРОВЕРЕНО |
| Рекомендации для участников и актуальность доказательств | УСТАРЕЛО | ОК | [AGENTS.md](../AGENTS.md) использует разделы 00–12, строку C# 2.4.1 и явное правило замещения | Нет |

## Охват нормативного контрольного списка

| Пункт контрольного списка | Урок | Тест | Результат |
| --- | --- | --- | --- |
| M1 Нет сеансов; дескрипторы не являются средством авторизации | [3.17](../03-GettingStarted/17-stateless-core/README.md), [раздел «Безопасность»](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (вызывающему B отказано в доступе к дескриптору вызывающего A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Проверено |
| M2 Без initialize; каждый запрос `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [к первому серверу](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Проверено |
| M3 `server/discover`; правила проверки stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) и портов | Проверено |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Проверено (Python) |
| M5 Без `ping`/`logging/setLevel`; каждый запрос `logLevel` | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Проверено |
| M6 Tasks по выбору пользователя; получение/обновления/отмена | [лабораторная работа по Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Проверено |
| M7 MRTR `input_required`, новый идентификатор, непрозрачное ограниченное состояние | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Проверено |
| M8 `resultType`; неизвестное отклоняется; отсутствие допустимо только для более старых узлов | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Проверено |
| M9 Без возобновления SSE; новый идентификатор; безопасность повторного воспроизведения на уровне приложения | [лабораторная работа по шлюзу](../05-AdvancedTopics/mcp-gateway-policy/README.md), [боковые компоненты](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Проверено |
| m1 Согласование расширений | [лабораторная работа по Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [дополнительная бета-тема](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Проверено |
| m2 Ключи трассировки W3C в `_meta` | [лабораторная работа по шлюзу](../05-AdvancedTopics/mcp-gateway-policy/README.md), [две реплики](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Проверено |
| m3 Детерминированный `tools/list` порядок | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Проверено |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; не учётные данные | [лабораторная работа по шлюзу](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Проверено |
| m5 `ttlMs`/`cacheScope`; приватные кэши; TTL — не опрос | [лабораторная работа по кэшированию](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Проверено |
| m6 Отсутствующий ресурс `-32602`; принимать старые `-32002` | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` проверено; принятие `-32002` преподаётся (нет тестовой конфигурации старого сервера ресурсов) |
| m7 RFC 9207 `iss` | [раздел «Безопасность»](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; корпоративные тесты | Проверено |
| m8 DCR `application_type` | [раздел «Безопасность»](../02-Security/README.md), [корпоративная стенограмма 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` тест DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Проверено |
| m9 Учётные данные привязаны к издателю | [раздел «Безопасность»](../02-Security/README.md) | `flow.test.ts`; корпоративные тесты для Python и TypeScript | Проверено |
| m10 Схема JSON 2020-12; любое значение JSON; без сети `$ref`; композиция с ограничениями | [Проектирование инструментов](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); тесты схемы вывода 3.20 | Проверено |
| m11 Нет `elicitation/complete`; режим URL для конфиденциальных входных данных | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Проверено |
| m12 Распределение ошибок | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` шлюз, `-32021` задачи, `-32022` 3.17 | Проверено; обучают правилу «никогда не выдавать `-32002` или `-32042`» |
| D1 Корни, выборка, ведение журнала протокола | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Замены проверены: явный отказ в предоставлении дескриптора в `test_advanced.py`; для каждого запроса `logLevel` в [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Замены проверены; дата допуска 2027-07-28 указана как учебный материал, а не обещание удаления |
| D2 Старый HTTP+SSE | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Старый простой `404` в `05-AdvancedTopics/tests/conftest.py` | Проверено |
| D3 Выборка `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Нет | Обучают: ни один текущий пример не отправляет выборку |
| D4 Совместимость только для DCR | [Безопасность](../02-Security/README.md) | Тест отката DCR сохранён | Проверено |
| Числовые границы PR 2710 | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Нет | Обучают: исправление генератора схемы, не затрагивающее среду выполнения |
| Жизненный цикл SEP-2596, процесс SEP-1850 | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Нет | Преподаётся как процесс, а не как RPC |
| Токены обновления SEP-2207 | [Дополнительный модуль для предприятий](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест токена обновления отклонён | Проверено |
| Накопление областей действия SEP-2350 | [Практикум по шлюзу](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Тесты повышения уровня доступа | Проверено |
| Порядок метаданных AS SEP-2351 | [Дополнительный модуль для предприятий](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест издателя с путём | Проверено |
| Список PR 2463 — набор авторизованных элементов, может быть пустым | [руководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [практикум по кэшированию](../04-PracticalImplementation/caching/README.md) | Переключение вызывающего объекта в `test_caching.py` | Преподаётся; списки для каждого вызывающего объекта проверяются, пустой авторизованный список — нет |
| Пагинация: пустой курсор, одна область действия, случайная задержка/задержка перед повторной попыткой | [Пагинация](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Проверено |
| Отмена и кадрирование HTTP | [Функции протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` пустой) | Проверено |
| Поддержание SSE-соединения, `X-Accel-Buffering: no` | [Функции протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Проверено |
| Срок жизни stdio, завершение работы, уникальность идентификаторов запросов | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [в реальном времени](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | тесты закрытия stdin; тест идентификатора запроса в [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Проверено |
| В формах нет секретов; Roots не обеспечивают принудительное выполнение; число завершений ограничено 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Тесты секретов в кадрах в `test_url_mode.py` | Формы проверены; ограничение 100 рассматривается в обучении (ни один учебный пример не реализует завершение) |
| SEP-2484 — критерий допуска SEP | [README по соответствию требованиям](../.github/conformance/README.md) | Нет | Рассматривается в обучении |
| Расширение: Apps (Стабильный) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Существующий проект хоста Apps | Рассматривается при сравнении с хостом без интерфейса |
| Расширение: EMA, учётные данные клиента (Стабильный) | [Дополнительный модуль для предприятий](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Проверено (локальные издатели) |
| Расширение: Tasks (Бета) | [Практикум по Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` — это идентификатор задачи; отмена не означает завершение | Проверено |
| Расширение: Skills, Server Cards, Events (Бета) | [Страница сравнения](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Проверено (дополнительный модуль) |
| Расширение: экспериментальные функции | [Страница сравнения](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Нет | Обучают: фиксировать ревизии; только дополнительные модули |

## Сводка изменений

| Краткое описание раздела | Элемент | Что изменилось | Файлы | Тесты | Результат |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Пробел 1: закрытое кэширование | Клиент кэша с двумя субъектами; одна `listChanged` инвалидация; MRTR никогда не кэшируется | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Пройдено |
| §1, §6.2 | Пробел 2: прослушивание и восстановление | Урок 3.19 с двумя записанными потоками, повторным прослушиванием и ключом операции | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Пройдено |
| §1, §6.3 | Пробел 3: устойчивые Tasks | Практикум по Tasks на Python и C# (пакет Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Пройдено |
| §1, §6.5 | Пробел 4: шлюз | `x-mcp-header` зеркалирование, аутентифицированная политика, повышение уровня доступа и трассировка W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Пройдено |
| §1, §6.7 | Пробел 5: шлюз миграции | Урок 3.20 с зафиксированными версиями одноранговых узлов на пяти языках | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Пройдено |
| §2 | Карточки миграции SDK | Карточки TypeScript, Python, C#, Rust и Java; Go/справочная заметка Ruby; заметки об уровнях и инструментах | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Наборы тестов урока 3.20 | Пройдено |
| §2, §4 | C# 2.4.1 | Фиксированные версии изменены с 2.4.0 после регрессионных запусков; добавлен пакет Tasks | `.csproj` файлы в модулях 03–05 | Наборы тестов NuGet | Пройдено |
| §3 | Строки матрицы пробелов | Теперь все 36 строк отмечены OK с примечаниями об оставшихся вопросах | См. [матрицу пробелов](#updated-gap-matrix) | Как указано | Пройдено |
| §4 | Проверка готовности 3.18 | Проверка ожидает реального ответа; ни одно утверждение не ослаблено | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | запуск §10 | Пройдено |
| §4 | Паритет Java и Rust | Java 3.17 только с базовыми функциями/фикстуры 3.18 и перенос старого однорангового узла Java 3.20; Rust 3.17 с выбором Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Наборы тестов Maven и Cargo | Пройдено |
| §4 | Оговорки для хостинга | На страницах Foundry указано, что ревизия размещённой конечной точки не подтверждена | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Нет (текст) | Готово |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Старые названия в навигации заменены, URL сохранены; формулировки о жизненном цикле переписаны | README уроков | Нет (текст) | Готово |
| §5 | Работа в реальном времени и вспомогательные процессы | «Спросить позже», «сообщить, когда изменится», «рассказать, как продвигается» — рядом, по одной трассировке сбоя для каждого | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Пройдено |
| §6.4 | Согласие для режима URL | Режим формы и режим URL, точный адрес назначения, согласие, отсутствие предварительной загрузки, повторная попытка для получения результата | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Пройдено |
| §6.6 | Discover не означает доверие | Реестр, Server Cards, `server/discover` и `tools/list` сравниваются; локальные `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Пройдено |
| §6.8 | Дополнительный модуль для предприятий | Делегирование пользователя, M2M, EMA ID-JAG, три аудитории, резервный вариант | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Пройдено |
| §6.9 | Две реплики | Отдельные процессы, общее хранилище, перезапущенная реплика, задержка и трассировки | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Пройдено; ACA НЕ ПРОВЕРЕНО |
| §3 | Проектирование инструментов | Структурированные результаты и безопасность схем | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Пройдено |
| §3 | Бета-расширения | Сравнение с указанием этапов и один дополнительный модуль Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Пройдено |
| §3, §7 | Критерий соответствия требованиям | Зафиксированные наборы тестов клиента и сервера; отрицательные проверки; потоковая передача/идентичность/исправление источника в каноническом сервере | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [шлюз](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 сценария клиента, 37 сценариев сервера фикстур, обе отрицательные проверки и регрессионные тесты шлюза | Фикстура проходит без ошибок; в примере урока сохранены 29 явно ограниченных базовых проверок |
| §7 Позже | Датированные удалённые наблюдения | Зафиксирована отклонённая июльская проверка обнаружения и независимо выбранное устаревшее соединение, согласовавшее версию 2025-06-18; без учётных данных и вызовов инструментов | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Пять `RemoteObservationTests` в наборе тестов миграции из 25 проверок; только локальные одноранговые узлы и сохранённые кадры | Пройдено; поддержка удалённой версии июля не утверждается |
| §8 | Покрытие | Каждый пункт контрольного списка сопоставлен | См. [покрытие](#coverage-of-the-normative-checklist) | Как указано | Готово |
| §0.7 | Рекомендации для участников | Область действия 00–12, датированная таблица SDK, правило замены прежних версий | [AGENTS.md](../AGENTS.md), [журнал изменений](../changelog.md) | Нет (текст) | Готово |
| §10 | Исправление набора | Обычный `pytest` в модуле 05 запускает только набор тестов модуля | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 пройдено | Пройдено |

## Критерии завершения этапов дорожной карты

| Этап | Критерий завершения | Статус |
| --- | --- | --- |
| Сейчас | В учебном сценарии нет утверждений об универсальном рукопожатии или первом вызове | Выполнено: уроки Inspector и клиента переписаны; общий журнал обмена отправляет `tools/list` первый |
| Сейчас | Тест кэша завершается с ошибкой, если ключи пересекаются между субъектами | Выполнено: `test_caching.py` тесты разделения и переключения вызывающего объекта |
| Сейчас | CI указывает точную версию вышестоящего источника, ревизию и сценарий; отрицательная фикстура приводит к сбою задания | Выполнено: `conformance.yml` фиксирует версию, ревизию и набор требований; `broken_server.py` завершается с ошибкой `sep-2575`. [Данные GitHub Actions](#observed-github-actions) для указанной ревизии |
| Сейчас | Проверен патч .NET | Выполнено: проверена версия 2.4.1 и обновлены зафиксированные версии |
| Далее | Записаны два отдельных потока данных | Выполнено: средство записи wire-протокола версии 3.19 |
| Далее | Задача сохраняется после перезапуска клиента; Tasks не используются без явного включения | Выполнено: `test_tasks.py` |
| Далее | Заголовок/согласованность тела запроса и идентификатор проверены | Выполнено: тесты шлюза |
| Далее | Для тестов не нужны рабочие учётные данные | Выполнено: только локальные издатели, узлы loopback и замороженные данные |
| Позже | Матрица возможностей с доказательствами или причиной «НЕ ПРОВЕРЕНО» для каждой ячейки | Выполнено: [матрица возможностей](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Позже | Датированные наблюдения удалённых систем | Выполнено для общедоступной конечной точки Learn: [кадры с датами в UTC и инструкции по воспроизведению](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ожидаемую неподдерживаемую проверку за июль следует отличать от каталога на 2025-06-18. Foundry и интерактивные хосты остаются НЕ ПРОВЕРЕНЫ |
| Позже | Повторно проверить расширения Beta и целевую дату марта 2027 года после публикации | Отложено до появления стабильной версии с тегом, как требует задание |

### Сверка критериев приёмки реализации

Проверка сервера на этапе «Сейчас» не охватывала все рекомендации §3. Последующая работа
добавляет SDK-клиент с учётом сценариев, все 32 обязательных клиентских
сценария, отдельное задание CI для клиента и сохранённые результаты. Ограничения
[соответствия требованиям](../.github/conformance/README.md#read-the-results-with-care)
по-прежнему отделяют покрытие полным набором фикстур от канонического сервера набора тестов, а
неподдерживаемые информационные сценарии — от обязательных проверок.

Ранее открытые пункты реализации сверены с соответствующими коммитами
и свидетельствами выполнения. Отслеживание переводов исключено по просьбе пользователя,
поскольку переводы генерируются автоматически.

## Нерешённые вопросы и значения по умолчанию

Сопровождающим следует подтвердить эти значения по умолчанию.

1. **Обязательная проверка совместимости:** Python и TypeScript. Каноническая
   цель соответствия требованиям — сервер Python из урока 3.17.
2. **Гарантированные расширения:** Apps (со статусом Stable) и Tasks (со статусом Beta). Всё остальное —
   по выбору.
3. **Платное развёртывание в облаке:** необязательное задание по выбору, а не оцениваемый результат.
4. **Нет гарантии для каждой ячейки:** Ограничения расширений Java, две оговорки
   о хостинге и отсутствие модуля Go указаны в матрице возможностей.
5. **Зафиксированная версия для проверки соответствия:** в задании указана v0.1.16, предшествующая июльскому
   набору требований. В проверке зафиксирована версия `0.2.0-alpha.12` от `c37eec8` с
   `--requirements 2026-07-28`. Замените её первым стабильным выпуском, который
   содержит июльский набор требований.

### Примечания для сопровождающих

- TypeScript, C# и Rust `Auto` переходят на `initialize` после
  `-32010`. Учебные лабораторные работы защищают от такого отката; эта защита — практическое правило, а не
  требование спецификации. Обращение в вышестоящий проект пока не отправлено.
- В некоторых файлах блокировки внутренний прокси npm указан в `resolved` URL-адресах.
- Примеры Aspire и Foundry по-прежнему транзитивно подтягивают более старые пакеты MCP.
- `openai==3.61.0` (фиксации версии Dependabot в вышестоящем проекте) не было в зеркале
  сборочной машины; установку CI модуля 05 не удалось воспроизвести локально.
- markdownlint (правила по умолчанию) не выявляет новых нарушений правил по сравнению с базовым
  коммитом, кроме длины строки (MD013 — это уже существующее базовое) правило, а также одного нарушения MD034 в
  `08-BestPractices/tool-design/README.md`. Этот адрес электронной почты оставлен намеренно:
  `test_lesson_readme_lists_every_fixture_request` проверки подтверждают, что README
  содержит каждый запрос фикстуры без изменений.

## Непроверенные пункты

| Пункт | Причина |
| --- | --- |
| Локальные запуски Windows на Python 3.13.17 | Локально была доступна только версия 3.13.14; наблюдаемый рабочий процесс Linux настроен на 3.13.17 |
| Восстановление пакетов из общедоступных npm и PyPI | Пакеты восстанавливались через внутреннее зеркало |
| Информационные сценарии проверки клиента | Семь нереализованных расширений/сценариев после выпуска сохранены как неподдерживаемые и не учитываются при оценке за июль. Обязательные сценарии проверяются |
| Inspector 2.17.0 | Требуется интерактивный сеанс браузера |
| Политика APIM | Не применялась; для этого потребовался бы платный шлюз |
| Развёртывание ACA с двумя репликами | Необязательное платное задание по выбору |
| Реальный Entra или Okta, SAML, браузерный поток PKCE | По замыслу используются только локальные издатели |
| Локальные примеры Rust для Windows, которым нужен компилятор C | На локальной машине нет компилятора; задания CI для этих примеров прошли на Linux на указанной ревизии |
| Интеграция хоста AI Toolkit модуля 10 | Его автономное задание CI для примера прошло; это не проверяет работу с реальным хостом AI Toolkit |
| Размещённые ревизии Foundry и совместимость с интерактивными хостами | Датированное наблюдение удалённой системы охватывает только общедоступную конечную точку Learn и клиент SDK Python; конечная точка арендатора, реальные учётные данные, Inspector и VS Code не использовались |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` от реального узла | Набор тестов напрямую использует SDK; ни один замороженный узел не отправляет эти ошибки, поэтому для их проверки используется транспорт-заглушка |
| Спецификация Tasks помимо `ext-tasks@cc9aaac` | Расширение Beta может измениться |
| Tasks в TypeScript или Rust; Rust 3.18; подписки не на Python | Не относится к обязательным языкам задания |

## Последующая работа над переводами

Исключено по просьбе пользователя: переводы генерируются автоматически.
Переведённые файлы и конфигурация переводов не изменялись.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->