# Звіт про прогалини у виробничій готовності: звіт про реалізацію

Цей урок відповідає [специфікації MCP від 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Дата звіту:** 2026-12-05.
**Короткий звіт:** «MCP для початківців: чого бракує поточному курсу для виробничого використання»,
перевірено `063e064` відповідно до стабільної редакції 2026-07-28.
**Базова гілка:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Обсяг:** Англомовні джерела в модулях 00–12, кореневі документи та CI. Жодного файла в
`translations/` або `translated_images/` не редагували.

> [!NOTE]
> Цей звіт замінює твердження про невирішені прогалини в
> [інвентаризації міграції від 2026-07-28](mcp-2026-07-28-migration.md) там, де ці два документи
> розходяться. Інвентаризацію залишено без змін як датований аудиторський запис.

## Як читати результати

**Відсутній шлюз клієнта/— шлюз сервера тепер реалізовано.** Узгодження плану
5 грудня показало, що початковий шлюз перевіряв лише сервери. Подальша робота
додає всі 32 обов’язкові сценарії висхідного клієнта та негативний сценарій клієнта, зберігаючи
докази. Усі 36 рядків матриці мають статус OK за критеріями навчального/набору тестів
нижче; це не сертифікація готовності до виробничого використання. П’ять канонічних
помилок сервера виправлено; **29 явно залишаються визначеними базовими як не
реалізовані в межах уроку**.

- **Протестовано** означає, що перевірку поведінки виконує тест у репозиторії, і він пройшов у
  наведеному нижче середовищі.
- **Викладається** означає, що правило пояснюється в уроці, але в прикладах курсу немає
  виконуваного прикладу. Причину наведено.
- **НЕ ПЕРЕВІРЕНО** означає, що перевірку не запускали, із зазначенням причини.
- Статус OK у матриці прогалин означає, що рекомендовану дію з короткого звіту
  виконано, а її тестовий набір або тест пройшов. Це не сертифікує кожну
  реалізацію в курсі.

## Середовище

| Інструмент | Використана версія | Цільова версія репозиторію |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (недоступна на машині збірки; точний патч НЕ ПЕРЕВІРЕНО) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Відповідність висхідній специфікації | `@modelcontextprotocol/conformance@0.2.0-alpha.12` на `c37eec8` | Див. [фіксацію версії відповідності](#open-decisions-and-defaults) |

Усі локальні запуски виконувалися у Windows 11. Пакети відновлювалися через внутрішнє дзеркало, тому
відновлення з публічного npm або PyPI НЕ ПЕРЕВІРЕНО.

Наведене вище локальне середовище відрізняється від
[спостережених запусків GitHub Actions](#observed-github-actions).
[Датовані віддалені спостереження](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
використовували той самий клієнт Python, без облікових даних і викликів інструментів.

## Відтворення розділу 10

| Команда | Результат |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 тестів OK, зокрема прийняття Origin localhost/127.0.0.1 та відхилення зовнішнього Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 тестів OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 пройшло |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 пройшло |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 пройшло |

Усі п’ять команд повторно запустили 5 грудня після змін у віддалених спостереженнях.
Після зміни Origin для loopback повторно запустили протокольні тести 3.17 та обидва
запуски висхідних серверів: сервер уроку має 29 відомих, 0 неочікуваних і 0 застарілих
базових перевірок, а еталонний тестовий набір проходить усі 37 обов’язкових сценаріїв
без базового переліку. Розширений набір тестів міграції окремо пройшов **25 тестів,
21 підтест**; ; його п’ять тестів спостережень використовують лише loopback або зафіксовані кадри.

Проба готовності HTTP у 3.18 більше не завершується тайм-аутом під час першого холодного запуску. Виправлення
міститься в [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
жодне твердження перевірки не послаблено.

### Приклад CI та мовні набори тестів

Приклад запуску — це [`samples_ci.py`](../../../.github/scripts/samples_ci.py), керований
за допомогою [`samples.json`](../../../.github/samples.json). Його власні модульні тести проходять (55 OK,
зокрема вибір автономного набору тестів міграції, коли змінюється віддалений знімок).
Це результати окремих наборів тестів, а не загальний відсоток успішних тестів курсу.

| Екосистема | Результат | Не запускали, причина |
| --- | --- | --- |
| npm (TypeScript) | Пройшло | Немає |
| pip (Python) | Пройшло | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` НЕ ПЕРЕВІРЕНО (потрібен хост AI Toolkit). Команда набору тестів модуля 05 проходить (33 пройшло), але встановлення CI НЕ ПЕРЕВІРЕНО, оскільки дзеркало відстає `openai==3.61.0`, це висхідна фіксація Dependabot |
| NuGet (.NET) | Пройшло | Немає |
| Maven (Java) | Пройшло | Немає |
| Cargo (Rust) | Пройшло | `03-llm-client` і для `06-http-streaming` HTTP-сервера потрібен компілятор C для `ring`/`aws-lc-sys`; на цій машині НЕ ПЕРЕВІРЕНО |
| Відповідність висхідній специфікації | Подальші локальні запуски: 32 обов’язкові сценарії клієнта пройшли (402 перевірки); пройшли 37 обов’язкових сценаріїв сервера тестового набору; обидва негативні контрольні тести завершилися саме очікуваним чином; канонічний сервер має 29 відомих, 0 неочікуваних і 0 застарілих помилок | Попередні запуски GitHub Actions на `def2bac38` охоплювали лише сервери та 34 канонічні помилки; вони не засвідчують подальшу роботу |

Звичайний `pytest` у `05-AdvancedTopics` раніше збирав папки лабораторних робіт
рекурсивно, де `client.py` та `server.py` назви конфліктують.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) тепер обмежує їх
набором тестів модуля, відповідно до команди CI. Лабораторні роботи зберігають власні
`unittest` команди.

### Спостережені запуски GitHub Actions

Запуск [перевірки відповідності](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
успішно завершився **2026-12-05 о 01:58:02 UTC** для
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. У журналах видно:

- Канонічний сервер: 34 відомі базові помилки, 0 неочікуваних, 0 застарілих.
- Сервер тестового набору: обов’язкових перевірок із помилками немає.
- Негативний тестовий набір: код завершення 1 рівно для трьох очікуваних перевірок версії.

Запуск [CI прикладів](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
для тієї самої редакції успішно завершився **2026-12-05 о 02:08:12 UTC**:
усі **58 завдань** успішно завершилися (вибір плюс 57 завдань прикладів). Сюди входять
тести автентифікації TypeScript, драйвери протоколу, Python/контракти .NET та набори тестів Java/і Rust.
Робочий процес запустився на `ubuntu-24.04`; п’ять мовних завдань уроку 3.20, зокрема
нові автономні тести віддалених спостережень, пройшли. Це результати завдань
робочого процесу, а не загальний відсоток успішних тестових випадків курсу.

Ці запуски замінюють попередні докази на `da9ffd081`, зокрема
колишнє застереження звіту про очікувану перевірку Linux. Вони підтверджують лише вказану редакцію;
ні завдання в черзі, ні успішна перевірка попередньої редакції не засвідчують новіший коміт.

### Подальша перевірка відповідності, 5 грудня

Новий [шлюз клієнта](../.github/conformance/README.md#sdk-client-and-negative-client)
не має базового переліку помилок. Усі 32 обов’язкові сценарії проходять, зокрема
негативні випадки issuer, підвищення рівня scope, метадані, дзеркальне відображення заголовків і MRTR.
Сім додаткових інформаційних сценаріїв явно не підтримуються цим
драйвером, а їхні помилки висхідної перевірки збережено окремо.

Клієнт із відсутніми метаданими завершується помилкою лише для
`request-metadata:sep-2575-client-populates-meta`. Сім тестів запуску перевіряють
відсутні результати, неочікувані успіхи та неправильні помилки. Два тести реального шлюзу
перевіряють виправлений потік підписок і метадані ідентифікації. Усі п’ять команд §10
зберегли зафіксовані результати після змін.

Канонічний базовий перелік скоротився з 34 до 29 після виправлення буферизованих відповідей
listen, додавання метаданих версії репліки та дозволу Origin лише для loopback
у мовних реалізаціях HTTP 3.17.
Кожен запис, що залишився, позначено як `not implemented in lesson scope`;
приклад кошика з двох інструментів не надає можливостей цих висхідних тестових наборів.
Окремо еталонний тестовий набір проходить усі 37 обов’язкових сценаріїв сервера
без базового переліку. Результат цього тестового набору не сертифікує приклад уроку.

Зафіксований `json-schema-ref-no-deref` макет клієнта вимагає явно
вибраного старішого життєвого циклу. Його успішне проходження доводить безпечне `$ref` опрацювання, а не підтримку протоколу за липневим
стандартом. Драйвер фіксує цей виняток разом з іншими доказами роботи протоколу.

## Оновлена матриця прогалин

У кожному рядку збережено формулювання області з короткого звіту. Номери рядків у звіті стосуються
перевіреного коміту.

| Область специфікації | Було | Тепер | Докази | Залишкові проблеми або блокер |
| --- | --- | --- | --- | --- |
| Сучасний конверт запиту та помилки версії | OK | OK | Анотований конверт у [першому сервері](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) перевірок `-32022` з `supported`/`requested` | Немає |
| Чи має клієнт спершу виконати виявлення? | НЕПРАВИЛЬНО | OK | [Інспектор](../03-GettingStarted/13-mcp-inspector/README.md) тепер каже «цей клієнт спершу виконує виявлення» та показує два дійсні перші запити; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) надсилає `tools/list` як перший сучасний запит у п’яти мовах | Немає |
| Поля ідентифікації та автентифікація | НЕУЗГОДЖЕНО | OK | [Безпека](../02-Security/README.md) і [Основні поняття](../01-CoreConcepts/README.md) узгоджуються: ідентифікація — це SHOULD і домовленість у прикладах. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Немає |
| Сумісність stdio та резервний варіант | ПОВЕРХНЕВО | OK | Зафіксовані вузли-учасники в [уроці 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 тестів, зокрема запобіжні перевірки віддалених спостережень) а також реалізації TypeScript, C#, Rust і Java. Помилки дозволів відокремлено від резервного варіанта | Віддалені спостереження не засвідчують підтримку хостованого стандарту за липень |
| Без сесій; дескриптори, видані сервером | OK | OK | Формулювання «квиток-заявка» у [3.17](../03-GettingStarted/17-stateless-core/README.md); дескриптор викликача A відхилено для викликача B у [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Немає |
| Обов’язкові HTTP-заголовки та застарілий GET | OK | OK | Негативні випадки із заголовками повторно використано в [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), зокрема `test_tools_list_without_mcp_name_passes` | Немає |
| Віддзеркалення користувацьких параметрів і політика шлюзу | ПОВЕРХНЕВО | OK | [Лабораторна робота зі шлюзом](../05-AdvancedTopics/mcp-gateway-policy/README.md): анотації без секретів `region`, дійсні/недійсні анотації, невідповідність тіла; Python (44 тести) та [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Необов’язкову політику APIM не застосовано до реального шлюзу (НЕ ПЕРЕВІРЕНО; платних ресурсів немає) |
| Відкинута відповідь SSE, повторні спроби | ПОВЕРХНЕВО | OK | Тести шлюзу з відкинутою відповіддю (новий ID запиту не повторює запис); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [трасування в реальному часі](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Трасування в реальному часі використовує транспорт у пам’яті |
| Підписки та сповіщення про запити | ПОВЕРХНЕВО | OK | [Урок 3.19](../03-GettingStarted/19-subscriptions/README.md): підтвердження, фільтр, ID підписки, розрив і повторне прослуховування, `test_graceful_close_then_relisten_and_refetch`; [реєстратор протоколу](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | лише Python |
| Поля кешу та стабільний порядок інструментів | OK | OK | Перевірки 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Немає |
| Приватний кеш, пагінація, економічна ефективність кешування prompt | ПОВЕРХНЕВО | OK | [Лабораторна робота з кешування](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: холодних/теплих/і прострочених підрахунків, різні курсори, перемикання викликачів, одна `listChanged` інвалідація, MRTR ніколи не кешується, стабільність префікса prompt вимірюється окремо); [Порт TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Стабільність префікса prompt вимірюється в байтах, а не за кількістю звернень до кешу провайдера |
| Помилки ресурсів і зарезервованих діапазонів | OK | OK | Короткий довідник з помилок у [посібнику від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) охоплює `-32021`, старий сервер `-32002` і зарезервований діапазон | Немає |
| Вилучені методи та застаріле журналювання | OK | OK | Примітка щодо рівня журналювання на довідковій картці; `ping` і `logging/setLevel` повернення `404` з `-32601` у [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Немає |
| Передавання трасування через перехід MCP | НЕГЛИБОКО | OK | W3C `traceparent`/`tracestate`/`baggage` перевірки в тестах шлюзу; корельовані трасування між двома процесами в [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Експортер не запускається |
| MRTR та `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) відхиляє невідоме значення, а правило «відсутнє означає повне» застосовує лише до попередніх вузлів | Немає |
| Виклик із URL-режимом | НЕГЛИБОКО | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): точне призначення, згода, без попереднього завантаження, без секрету у фреймах, повторна спроба для отримання результату, без `elicitation/complete`; паритет Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Браузер не запускається; призначенням є фікстура loopback |
| Кореневі каталоги/Вибірка як концепції сумісності | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) зберігає свою URL-адресу та перенаправлення; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) починає з явних аргументів; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) це «Викликати модель безпосередньо» | Немає |
| Узгодження загальних розширень | НЕГЛИБОКО | OK | Той самий запит із розширенням і без нього в [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) і [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); резервний варіант без підтримки EMA | Немає |
| Політика випуску розширень | ЗАСТАРІЛО | OK | Експериментальний, бета- та стабільний рівні, а також підтримка пакета, дроту й хоста в [посібнику від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Немає |
| Асинхронні завдання | НЕГЛИБОКО | OK | [Лабораторна робота із завданнями](../05-AdvancedTopics/mcp-tasks/README.md): явне ввімкнення, негайне виконання або завдання, перезапуск, опитування з джитером, `tasks/update`, кінцевий результат, намір скасування, неправильний викликач; Python (21 тест) і C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Специфікацію Tasks зафіксовано на версії `ext-tasks@cc9aaac`; немає лабораторної роботи із Tasks для TypeScript або Rust |
| Програми MCP | OK | OK | Порівняння з хостом без інтерфейсу в [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Немає |
| Керована автентифікація для підприємств і розширення M2M | ВІДСУТНЄ | OK | [Факультативний матеріал для підприємств](../05-AdvancedTopics/mcp-enterprise-auth/README.md): сім транскриптів HTTP, Python (33 тести) і TypeScript (13); три окремі аудиторії, відхилення запиту для неправильної аудиторії та резервний варіант без підтримки | Лише локальні видавці: справжні Entra й Okta, твердження SAML і `server/discover` фікстури не ПЕРЕВІРЕНО |
| Навички, картки сервера, події | ВІДСУТНЄ | OK | [Сторінка порівняння](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) зі стадією та датою; одна обмежена факультативна тема в [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 тестах); перевірки карток і навичок у [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Навички тестуються лише на стороні хоста |
| OAuth, метадані ресурсу, CIMD/DCR | OK | OK | Порядок реєстрації зазначено в [Безпека](../02-Security/README.md); резервний тест DCR залишено | Немає |
| Перевірки плутанини RFC 9207 | OK | OK | У матеріалі розглянуто `flow.test.ts` випадок і названо трьох видавців | Немає |
| Області дії та посилення автентифікації | НЕГЛИБОКО | OK | Об’єднання областей дії, обмежені повторні спроби, відмова зберігає наявний доступ: тести посилення автентифікації шлюзу | Без браузерного потоку PKCE (НЕ ПЕРЕВІРЕНО) |
| Токени оновлення та виявлення видавця за шляхом | НЕГЛИБОКО | OK | Порядок виявлення видавця за шляхом і відхилений токен оновлення в тестах для підприємств; жодне з них не розширює доступ | Немає |
| Передавання токенів напряму, заплутаний заступник, SSRF, викрадення дескриптора | OK | OK | «Перехоплення дескриптора стану» для сучасних кінцевих точок у [Безпека](../02-Security/README.md) | Немає |
| Отруєння інструментів, впроваджений вивід інструмента, ланцюг постачання | НЕГЛИБОКО | OK | Автономна перевірка в [виявлення-проти-довіри](../06-CommunityContributions/discover-vs-trust/README.md): змінений опис потребує нового схвалення, вивід залишається даними; перевірки проєктування інструментів | Немає |
| Реєстр/виявлення/публікація | НЕГЛИБОКО | OK | Локально `server.json` перевірено за закріпленою схемою; ідентифікатор пакета узгоджено з простором імен; публічного надсилання немає | Немає |
| Inspector, контракти та регресійне тестування | НЕГЛИБОКО | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) тепер охоплює 32 обов’язкові сценарії клієнта SDK і 37 обов’язкових сценаріїв сервера-фікстури, збережені записи протоколу та негативні перевірки точних помилок для обох ролей; [результати подальшої перевірки](#conformance-follow-up-december-5) | Канонічний сервер зберігає 29 перевірок із позначкою `not implemented in lesson scope`; успішний результат фікстури не є його сертифікацією. Один макет клієнта з upstream явно застарілий; сім інформаційних сценаріїв не підтримуються цим драйвером. Inspector 2.17.0 залишається НЕ ПЕРЕВІРЕНИМ |
| Масштабування, безсерверність і вартість/затримка | НЕГЛИБОКО | OK | [Лабораторна робота з двома репліками](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): окремі процеси, спільне сховище, замінена репліка, затримка та корельовані трасування (7 тестів) | Розгортання ACA — необов’язкова факультативна тема, її не виконували (НЕ ПЕРЕВІРЕНО; платне) |
| Проєктування інструментів і структуровані результати | НЕГЛИБОКО | OK | [Проєктування інструментів](../08-BestPractices/tool-design/README.md) (37 тестів): масивний і скалярний вивід, помилка схеми, обмежена композиція, лише локальне виконання `$ref` | Вибір інструмента моделлю використовує детерміновану заглушку, а не активну модель |
| Порожній курсор пагінації | OK | OK | Порожні та пропущені курсори перевіряються окремо в [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Немає |
| Міграція між мовами | НЕУЗГОДЖЕНО | OK | Одна [спільна транскрипція протоколу](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [картки](../../../03-GettingStarted/20-migrate-legacy-peer/cards) для кожної мови; [матриця можливостей](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) із [датованими знімками Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) та очікуваною непідтримуваною сучасною пробою | Go і Ruby наведені лише як довідкові примітки; розміщені на Foundry версії залишаються НЕ ПЕРЕВІРЕНИМИ |
| Настанови для учасників і актуальність доказів | ЗАСТАРІЛО | OK | [AGENTS.md](../AGENTS.md) використовує 00–12, рядок C# 2.4.1 і явне правило заміни | Немає |

## Охоплення нормативного контрольного списку

| Пункт контрольного списку | Урок | Тест | Результат |
| --- | --- | --- | --- |
| M1 Немає сеансів; дескриптори не є засобом авторизації | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Безпека](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (викликачу B відмовлено в дескрипторі викликача A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Перевірено |
| M2 Без initialize; для кожного запиту `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [перший сервер](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Перевірено |
| M3 `server/discover`; правила перевірки stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) і порти | Перевірено |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Перевірено (Python) |
| M5 Немає `ping`/`logging/setLevel`; для кожного запиту `logLevel` | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Перевірено |
| M6 Tasks вмикаються явно; отримання/оновлення/скасування | [Лабораторна робота із завданнями](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Перевірено |
| M7 MRTR `input_required`, новий ID, непрозорий обмежений стан | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Перевірено |
| M8 `resultType`; невідоме відхиляється; відсутнє дозволене лише для старіших вузлів | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Перевірено |
| M9 Без відновлення SSE; новий ID; безпечне повторне відтворення на рівні програми | [Лабораторна робота зі шлюзом](../05-AdvancedTopics/mcp-gateway-policy/README.md), [сайдкари](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Перевірено |
| m1 Узгодження розширень | [Лабораторна робота із завданнями](../05-AdvancedTopics/mcp-tasks/README.md), [факультативний матеріал рівня Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Перевірено |
| m2 Ключі трасування W3C у `_meta` | [Лабораторна робота зі шлюзом](../05-AdvancedTopics/mcp-gateway-policy/README.md), [дві репліки](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Перевірено |
| m3 Детермінований `tools/list` порядок | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Перевірено |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; не облікові дані | [Лабораторна робота зі шлюзом](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Перевірено |
| m5 `ttlMs`/`cacheScope`; приватні кеші; TTL — не опитування | [Лабораторна робота з кешування](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Перевірено |
| m6 Відсутній ресурс `-32602`; приймати старий `-32002` | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` перевірено; приймання `-32002` викладається (немає фікстури старого сервера ресурсів) |
| m7 RFC 9207 `iss` | [Безпека](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; тести для підприємств | Перевірено |
| m8 DCR `application_type` | [Безпека](../02-Security/README.md), [транскрипт для підприємств 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` тест DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Перевірено |
| m9 Облікові дані прив’язані до видавця | [Безпека](../02-Security/README.md) | `flow.test.ts`; тести Python і TypeScript для підприємств | Перевірено |
| m10 JSON Schema 2020-12; будь-яке значення JSON; без мережі `$ref`; композиція з обмеженнями | [Проєктування інструментів](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); тести вихідної схеми 3.20 | Перевірено |
| m11 Ні `elicitation/complete`; режим URL для конфіденційних даних | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Перевірено |
| m12 Розподіл помилок | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` шлюз, `-32021` Завдання, `-32022` 3.17 | Перевірено; навчають «ніколи не видавати `-32002` або `-32042`» |
| D1 Корені, вибірка, журналювання протоколу | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Заміни перевірено: явну відмову в обробці в `test_advanced.py`; для кожного запиту `logLevel` у [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Заміни перевірено; про дату набуття відповідності 2027-07-28 навчають, але не обіцяють вилучення |
| D2 Старий HTTP+SSE | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Застарілий bare `404` у `05-AdvancedTopics/tests/conftest.py` | Перевірено |
| D3 Вибірка `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Немає | Навчають: поточний приклад не надсилає Sampling |
| D4 Сумісність DCR лише як резервний варіант | [Безпека](../02-Security/README.md) | Тест резервного варіанта DCR збережено | Перевірено |
| PR 2710 числових меж | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Немає | Навчають: виправлення генератора схеми без впливу на виконання |
| Життєвий цикл SEP-2596, процес SEP-1850 | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Немає | Подано як процес, а не RPC |
| Токени оновлення SEP-2207 | [Факультативна тема для підприємств](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест токена оновлення відхилено | Перевірено |
| Накопичення областей SEP-2350 | [Практикум із шлюзом](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Тести підвищення рівня доступу | Перевірено |
| Порядок метаданих AS SEP-2351 | [Факультативна тема для підприємств](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест емітента зі шляхом | Перевірено |
| PR 2463 список = авторизований набір, може бути порожнім | [посібник від 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [практикум із кешування](../04-PracticalImplementation/caching/README.md) | Перемикання виклику в `test_caching.py` | Навчають; відпрацьовують списки для кожного викликувача, але не порожній авторизований список |
| Розбиття на сторінки: порожній курсор, одна область, випадкова/затримка | [Розбиття на сторінки](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Перевірено |
| Скасування та кадрування HTTP | [Функції протоколу](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` порожній) | Перевірено |
| Підтримання з’єднання SSE, `X-Accel-Buffering: no` | [Функції протоколу](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Перевірено |
| Час життя stdio, завершення роботи, унікальність ID запитів | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [реального часу](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Тести закриття stdin; тест ID запиту в [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Перевірено |
| У формах немає секретів; Roots не забезпечують примусове дотримання; кількість доповнень обмежена 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Тести секретів у кадрі в `test_url_mode.py` | Форми перевірено; про обмеження 100 навчають (жоден навчальний приклад не реалізує доповнення) |
| SEP-2484 є умовою проходження SEP | [README відповідності](../.github/conformance/README.md) | Немає | Навчають |
| Розширення: Apps (Стабільне) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Наявний проєкт хоста Apps | Навчають, порівнюючи з хостом без інтерфейсу |
| Розширення: EMA, облікові дані клієнта (Стабільне) | [Факультативна тема для підприємств](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Перевірено (локальні емітенти) |
| Розширення: Tasks (Бета) | [Практикум із Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` є ID завдання; скасування не означає завершення | Перевірено |
| Розширення: Skills, Server Cards, Events (Бета) | [Сторінка порівняння](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Перевірено (факультативна тема) |
| Експериментальні розширення | [Сторінка порівняння](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Немає | Навчають: фіксуйте ревізії, лише факультативні теми |

## Підсумок змін

| Короткий розділ | Елемент | Що змінилося | Файли | Тести | Результат |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Прогалина 1: приватне кешування | Клієнт кешу з двома суб’єктами; один `listChanged` скидання кешу; MRTR ніколи не кешується | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Пройдено |
| §1, §6.2 | Прогалина 2: очікування подій і відновлення | Урок 3.19 із двома записаними потоками, повторним очікуванням подій і ключем операції | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Пройдено |
| §1, §6.3 | Прогалина 3: довготривалі Tasks | Практикум із Tasks на Python і C# (пакет Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Пройдено |
| §1, §6.5 | Прогалина 4: шлюз | `x-mcp-header` дзеркалювання, автентифікована політика, підвищення рівня доступу та трасування W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Пройдено |
| §1, §6.7 | Прогалина 5: шлюз міграції | Урок 3.20 із замороженими одноранговими вузлами п’ятьма мовами | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Пройдено |
| §2 | Картки міграції SDK | Картки TypeScript, Python, C#, Rust і Java; Go/довідкова примітка Ruby; нотатки про рівні та інструменти | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Набори тестів уроку 3.20 | Пройдено |
| §2, §4 | C# 2.4.1 | Після регресійних запусків фіксації версій перенесено з 2.4.0; додано пакет Tasks | `.csproj` файли в модулях 03–05 | Набори тестів NuGet | Пройдено |
| §3 | Рядки матриці прогалин | Усі 36 рядків тепер мають статус OK із примітками щодо залишкових питань | Див. [матрицю прогалин](#updated-gap-matrix) | Як зазначено | Пройдено |
| §4 | Перевірка готовності 3.18 | Перевірка очікує на реальну відповідь; жодне твердження не послаблено | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Запуск §10 | Пройдено |
| §4 | Паритет Java та Rust | Java 3.17 лише з основними функціями/Фікстури 3.18 і перенесення старого вузла Java 3.20; Rust 3.17 із вибором Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Набори тестів Maven і Cargo | Пройдено |
| §4 | Застереження щодо хостингу | На сторінках Foundry зазначено, що ревізію розміщеної кінцевої точки не засвідчено | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Немає (текст) | Готово |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Застарілі назви навігації вилучено, URL збережено; речення про життєвий цикл переписано | Файли README уроків | Немає (текст) | Готово |
| §5 | Реальний час і допоміжні процеси | «Запитай пізніше», «повідом, коли зміниться», «повідом, як просувається» — поруч, по одному трасуванню помилки для кожного | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Пройдено |
| §6.4 | Згода для режиму URL | Режим форми проти режиму URL, точне призначення, згода, без попереднього отримання, повторна спроба для визначення результату | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Пройдено |
| §6.6 | Discover не означає довіру | Реєстр, Server Cards, `server/discover` і `tools/list` порівняно; локальні `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Пройдено |
| §6.8 | Факультативна тема для підприємств | Делегування користувача, M2M, EMA ID-JAG, три аудиторії, резервний варіант | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Пройдено |
| §6.9 | Дві репліки | Окремі процеси, спільне сховище, повторно використана репліка, затримка та трасування | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Пройдено; ACA НЕ ПЕРЕВІРЕНО |
| §3 | Проєктування інструментів | Структуровані результати та безпека схем | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Пройдено |
| §3 | Бета-розширення | Порівняння з позначенням етапів і одна факультативна тема Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Пройдено |
| §3, §7 | Шлюз відповідності | Зафіксовані набори тестів клієнта й сервера; негативні контролі; потокова передача/ідентичність/виправлення походження в канонічному сервері | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [шлюз](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 сценарії клієнта, 37 сценаріїв сервера фікстур, обидва негативні контролі та регресійні тести шлюзу | Фікстури проходять без помилок; у прикладі уроку залишено 29 базових перевірок із явно визначеною сферою дії |
| §7 Пізніше | Датовані спостереження віддаленої системи | Зафіксовано відхилену спробу виявлення віддалених можливостей у липні та окремо вибране застаріле з’єднання, що узгодило 2025-06-18; без облікових даних і викликів інструментів | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | П’ять `RemoteObservationTests` у наборі міграційних тестів із 25 перевірок; лише локальні вузли та збережені кадри | Пройдено; немає твердження про підтримку віддалених можливостей у липні |
| §8 | Охоплення | Кожен пункт контрольного списку зіставлено | Див. [охоплення](#coverage-of-the-normative-checklist) | Як зазначено | Готово |
| §0.7 | Рекомендації для учасників проєкту | Обсяг 00–12, датована таблиця SDK, правило заміни | [AGENTS.md](../AGENTS.md), [журнал змін](../changelog.md) | Немає (текст) | Готово |
| §10 | Виправлення набору колекції | Bare `pytest` у модулі 05 запускає лише набір тестів модуля | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 пройдено | Пройдено |

## Критерії завершення дорожньої карти

| Етап | Критерій завершення | Статус |
| --- | --- | --- |
| Зараз | На шляху учня немає тверджень про універсальне узгодження з’єднання чи перший виклик | Виконано: уроки Inspector і клієнта переписано; спільний транскрипт надсилає `tools/list` спочатку |
| Зараз | Тест кешу завершується помилкою, якщо ключі перетинають межі суб’єктів | Виконано: `test_caching.py` тести розділення та перемикання викликувача |
| Зараз | CI вказує точну версію upstream, ревізію та сценарій; негативна фікстура спричиняє збій завдання | Виконано: `conformance.yml` фіксує версію, ревізію та набір вимог; `broken_server.py` завершується помилкою `sep-2575`. [Докази GitHub Actions](#observed-github-actions) на зазначеній ревізії |
| Зараз | Оцінено патч .NET | Виконано: 2.4.1 перевірено, піни оновлено |
| Далі | Зафіксовано два окремі потоки | Виконано: 3.19, записувач wire-протоколу |
| Далі | Завдання переживає перезапуск клієнта; Tasks не використовуються без явного ввімкнення | Виконано: `test_tasks.py` |
| Далі | Заголовок/узгодженість тіла й ідентичність перевірено | Виконано: тести шлюзу |
| Далі | Жодному тесту не потрібні облікові дані production-середовища | Використовуються лише локальні видавці, loopback-вузли та незмінні дані |
| Пізніше | Матриця можливостей із доказами або причиною UNVERIFIED для кожної комірки | Виконано: [матриця можливостей](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Пізніше | Датовані віддалені спостереження | Виконано для публічної кінцевої точки Learn: [кадри з датою й часом UTC та інструкції для відтворення](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) відокремити очікувану непідтримувану липневу перевірку від каталогу станом на 2025-06-18. Foundry та інтерактивні хости залишаються UNVERIFIED |
| Пізніше | Повторно перевірити розширення Beta та цільовий термін у березні 2027 року після публікації | Відкладено до появи стабільної версії з тегом, як того вимагає завдання |

### Узгоджене приймання реалізації

Перевірка сервера на етапі Now не охоплювала всі рекомендації §3. Подальша робота надає
SDK-клієнт з урахуванням сценаріїв, усі 32 обов’язкові сценарії клієнта,
окреме завдання CI клієнта та збережені результати. Обмеження
[відповідності вимогам](../.github/conformance/README.md#read-the-results-with-care)
і далі відокремлюють покриття повними наборами фікстур від канонічного сервера набору тестів, а
непідтримувані інформаційні сценарії — від обов’язкових збоїв.

Раніше відкриті пункти реалізації звірено з комітами
та доказами виконання. Відстеження перекладу виключено на прохання користувача,
оскільки переклади генеруються автоматично.

## Відкриті рішення та типові значення

Супровідники мають підтвердити ці типові значення.

1. **Обов’язкова перевірка сумісності:** Python і TypeScript. Канонічна
   ціль відповідності вимогам — сервер Python із уроку 3.17.
2. **Гарантовані розширення:** Apps (Stable) і Tasks (Beta). Усе інше —
   на вибір.
3. **Платне розгортання в хмарі:** необов’язковий додатковий пункт, а не результат оцінювання.
4. **Не гарантується кожна комірка:** Обмеження розширень Java, два застереження щодо хостингу
   та відсутній модуль Go зазначені в матриці можливостей.
5. **Фіксація версії для перевірки відповідності:** у завданні було вказано v0.1.16, що передує липневому
   набору вимог. Перевірка фіксує версію `0.2.0-alpha.12` на `c37eec8` з
   `--requirements 2026-07-28`. Замініть її першою стабільною версією, що
   містить липневий набір вимог.

### Примітки для супровідників

- TypeScript, C# і Rust `Auto` переходять на `initialize` після stdio
  `-32010`. Лабораторні роботи не допускають такого погіршення; це запобіжник для практики, а не
  правило специфікації. Поки що звернення до upstream не створено.
- Внутрішній проксі npm трапляється у URL-адресах деяких файлів блокування. `resolved` URL-адресах.
- Приклади Aspire та Foundry досі транзитивно підтягують старіші пакети MCP.
- `openai==3.61.0` (закріплення версії Dependabot в upstream) не було в дзеркалі
  збіркового комп’ютера; встановлення CI модуля 05 не вдалося локально відтворити.
- markdownlint (типові правила) не виявляє нових порушень правил порівняно з базовим
  комітом, окрім довжини рядка (MD013, наявного в базовій конфігурації) та одного MD034 у
  `08-BestPractices/tool-design/README.md`. Цю звичайну адресу електронної пошти залишено навмисно:
  `test_lesson_readme_lists_every_fixture_request` перевірки, що README
  містить дослівно кожен запит фікстури.

## Неперевірені пункти

| Пункт | Причина |
| --- | --- |
| Локальні запуски Windows на Python 3.13.17 | Локально була доступна лише версія 3.13.14; налаштований робочий процес Linux використовує 3.13.17 |
| Відновлення пакетів із публічних npm і PyPI | Пакети відновлювалися з внутрішнього дзеркала |
| Інформаційні сценарії перевірки клієнта | Сім нереалізованих випадків розширень/після випуску залишено як непідтримувані й не оцінюються для липневого випуску. Обов’язкові сценарії виконуються |
| Inspector 2.17.0 | Потрібен інтерактивний сеанс браузера |
| Політика APIM | Не застосовано; для цього потрібен платний шлюз |
| Розгортання ACA із двома репліками | Необов’язковий платний додатковий пункт |
| Справжній Entra або Okta, браузерний потік SAML, PKCE | За задумом використовуються лише локальні видавці |
| Локальні приклади Rust у Windows, яким потрібен компілятор C | На локальному комп’ютері немає компілятора; їхні приклади пройшли завдання CI у Linux на зазначеній версії |
| Інтеграція хоста AI Toolkit у модулі 10 | Його автономне завдання CI для прикладу пройшло; це не перевіряє справжній хост AI Toolkit |
| Розміщені у Foundry версії та сумісність з інтерактивним хостом | Датоване віддалене спостереження охоплює лише публічну кінцеву точку Learn і клієнт SDK для Python; кінцеву точку орендаря, справжні облікові дані, Inspector або VS Code не використовували |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` від справжнього вузла | Набір тестів безпосередньо використовує SDK; жоден незмінний вузол не надсилає ці помилки, тому для них використовується транспорт-заглушка |
| Специфікація Tasks поза `ext-tasks@cc9aaac` | Розширення Beta може змінитися |
| Tasks для TypeScript або Rust; Rust 3.18; підписки не для Python | Не належать до обов’язкових мов завдання |

## Подальша робота над перекладом

Виключено на прохання користувача: переклади генеруються автоматично.
Перекладені файли та конфігурацію перекладу не змінювали.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->