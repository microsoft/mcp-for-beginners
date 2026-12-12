# Доклад за пропуските в продукционната реализация

Този урок е насочен към [спецификацията MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Дата на доклада:** 2026-12-05.
**Обзор:** „MCP за начинаещи: къде текущият курс не достига до продукционна готовност“,
одитиран на базата на `063e064` стабилната редакция 2026-07-28.
**База на клона:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Обхват:** англоезичните източници в модулите 00–12, кореновите документи и CI. Не е редактиран нито един файл в
`translations/` или `translated_images/` .

> [!NOTE]
> Този доклад отменя твърденията за нерешени пропуски в
> [инвентаризацията на миграцията от 2026-07-28](mcp-2026-07-28-migration.md) в случаите, когато двата документа
> се разминават. Тази инвентаризация се запазва непроменена като датирана история на одита.

## Как да четете резултатите

**Липсващата клиентска/сървърна проверка вече е внедрена.** Сверка на плана
на 5 декември установи, че първоначалната проверка е тествала само сървъри. Последващата работа
добавя всичките 32 задължителни входящи клиентски сценария и отрицателен клиент, със
запазени доказателства. Всичките 36 реда в матрицата са OK според критериите за учебната/фикстура
по-долу, а не сертификат за готовност за продукционна среда. Пет канонични
сървърни грешки бяха отстранени; **29 остават изрично означени като
невнедрени в обхвата на урока**.

- **Тествано** означава, че проверен тест упражнява поведението и е преминал в описаната по-долу
  среда.
- **Преподадено** означава, че в урока е обяснено правилото, но примерът в курса няма
  изпълняема реализация. Причината е посочена.
- **НЕПРОВЕРЕНО** означава, че проверката не е изпълнена и е посочена причината.
- Статус OK в матрицата на пропуските означава, че е извършено препоръчаното в доклада действие
  и че фикстурата или тестът са преминали. Това не удостоверява всяка
  реализация в курса.

## Среда

| Инструмент | Използвана версия | Целево хранилище |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (не е наличен на машината за компилация; НЕПРОВЕРЕНО за точния patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Съответствие с upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` към `c37eec8` | Вижте [фиксираната версия за съответствие](#open-decisions-and-defaults) |

Всички локални изпълнения бяха на Windows 11. Пакетите бяха възстановени чрез вътрешно огледало, затова
възстановяване от публичния npm или PyPI е НЕПРОВЕРЕНО.

Описаната по-горе локална среда се различава от
[наблюдаваните изпълнения на GitHub Actions](#observed-github-actions). Наблюденията
[от отдалечени изпълнения с посочена дата](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
използваха същия Python клиент, без удостоверения или извиквания на инструменти.

## Възпроизвеждане на раздел 10

| Команда | Резултат |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 теста OK, включително приемане на Origin от localhost/127.0.0.1 и отхвърляне на Origin от външен адрес |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 теста OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 преминали |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 преминали |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 преминали |

И петте команди бяха изпълнени повторно на 5 декември след промените в отдалеченото наблюдение.
След промяната за Origin от loopback адрес тестовете на протокола 3.17 и двата upstream
тестови прогона на сървъра бяха изпълнени повторно: сървърът от урока има 29 известни, 0 неочаквани и 0 остарели
проверки за базови откази, а референтната фикстура преминава всичките 37 задължителни сценария
без базова линия. Разширеният набор от тестове за миграцията премина отделно **25 теста,
21 подтеста**; петте му теста за наблюдение използват само loopback или замразени кадри.

Пробата за готовност по HTTP в 3.18 вече не изтича при първото изпълнение след студен старт. Поправката
е в [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
нито едно твърдение не е отслабено.

### Примерните CI и езикови тестови набори

Примерният изпълнител е [`samples_ci.py`](../../../.github/scripts/samples_ci.py), управляван
от [`samples.json`](../../../.github/samples.json). Собствените му модулни тестове преминават (55 OK,
включително избора на офлайн набора за тестове на миграцията при промяна на отдалечен запис).
Това са резултати за отделните набори от тестове, а не общ процент на успешно преминатите тестове за курса.

| Екосистема | Резултат | Не е изпълнено и защо |
| --- | --- | --- |
| npm (TypeScript) | Успешно | Няма |
| pip (Python) | Успешно | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` НЕПРОВЕРЕНО (изисква хост на AI Toolkit). Командата за набора от тестове на модул 05 преминава (33 преминали), но инсталирането в CI е НЕПРОВЕРЕНО, защото огледалото изостава `openai==3.61.0`, фиксирана версия от upstream Dependabot |
| NuGet (.NET) | Успешно | Няма |
| Maven (Java) | Успешно | Няма |
| Cargo (Rust) | Успешно | `03-llm-client` и `06-http-streaming` HTTP сървърът изискват компилатор за C за `ring`/`aws-lc-sys`; НЕПРОВЕРЕНО на тази машина |
| Съответствие с upstream | Последващи локални изпълнения: 32 задължителни клиентски сценария преминават (402 проверки); 37 задължителни сценария за сървърната фикстура преминават; и двете отрицателни контролни проверки се провалят точно както се очаква; каноничният сървър има 29 известни, 0 неочаквани и 0 остарели отказа | По-ранните GitHub Actions от `def2bac38` покриваха само сървърите и 34 канонични отказа; не удостоверяват последващата работа |

Обикновен `pytest` в `05-AdvancedTopics` преди събираше папките на лабораторните упражнения
рекурсивно, при което имената `client.py` и `server.py` се дублират.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) сега ограничава събирането
до набора от тестове на модула, съответствайки на командата в CI. Лабораторните упражнения запазват собствените си
`unittest` команди.

### Наблюдавани GitHub Actions

Изпълнението за [съответствие](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
приключи успешно на **2026-12-05 в 01:58:02 UTC** за
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Регистрираните данни показват:

- Каноничен сървър: 34 базово зададени известни отказа, 0 неочаквани, 0 остарели.
- Сървърна фикстура: няма провалени задължителни проверки.
- Отрицателна фикстура: код за изход 1 точно при трите очаквани проверки на версията.

Изпълнението на [примерния CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
за същата редакция приключи успешно на **2026-12-05 в 02:08:12 UTC**:
всичките **58 задачи** преминаха успешно (избор плюс 57 примерни задачи). Това включва
TypeScript тестовете за удостоверяване, драйверите за wire, Python/договорите на .NET и тестовите набори на Java/и Rust.
Работният поток изпълни `ubuntu-24.04`; петте езикови задачи на урок 3.20, включително
новите офлайн тестове за отдалечено наблюдение, преминаха. Това са резултати от задачи на работния поток,
а не процент на успешно преминатите тестове за целия курс.

Тези изпълнения заменят по-ранните доказателства в `da9ffd081`, включително
предишната уговорка в доклада за чакащата проверка под Linux. Те удостоверяват само посочената редакция;
нито задача, която още е на опашката, нито успешно изпълнение на по-ранна редакция удостоверява по-нов commit.

### Последваща проверка за съответствие, 5 декември

Новата [клиентска проверка](../.github/conformance/README.md#sdk-client-and-negative-client)
няма базова линия за откази. И 32-та задължителни сценария преминават, включително
случаите с отрицателен issuer, повишаване на scope, метаданни, дублиране на заглавки и MRTR.
Седем допълнителни информативни сценария изрично не се поддържат от този
драйвер; свързаните откази от upstream се съхраняват отделно.

Клиентът с липсващи метаданни се проваля само при
`request-metadata:sep-2575-client-populates-meta`. Седем теста на изпълнителя покриват
липсващи резултати, неочаквани успехи и грешни откази. Два теста с истински шлюз
покриват поправения поток от абонаменти и метаданните за самоличност. И петте команди от §10
запазват записаните си резултати след промените.

Каноничната базова линия намаля от 34 на 29 след поправянето на буферираните отговори listen,
добавянето на метаданни за версията на репликата и разрешаването на Origin само от loopback адрес
в езиковите HTTP портове на 3.17.
Всеки оставащ запис е означен като `not implemented in lesson scope`;
примерът с кошницата от два инструмента не предоставя тези възможности на upstream фикстурата.
Отделно от това, пълната референтна фикстура преминава всичките 37 задължителни сървърни сценария
без базова линия. Резултатът на фикстурата не удостоверява пример от урока.

Фиксираният `json-schema-ref-no-deref` клиентски mock изисква изрично
избран по-стар жизнен цикъл. Успешното преминаване доказва безопасно `$ref` обработване, а не поддръжка на wire от юли
. Драйверът записва това изключение заедно с останалите доказателства за wire.

## Актуализирана матрица на пропуските

Всеки ред запазва формулировката на доклада за съответната област. Номерата на редовете в доклада се отнасят
до одитирания commit.

| Област на спецификацията | Преди | Сега | Доказателства | Остатъчен проблем или пречка |
| --- | --- | --- | --- | --- |
| Съвременен формат на заявката и грешки във версията | OK | OK | Анотиран формат на заявката в [първия сървър](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) проверки `-32022` с `supported`/`requested` | Няма |
| Трябва ли клиентът първо да открие сървъра? | НЕВЯРНО | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) вече казва „този клиент първо открива сървъра“ и показва две валидни първи заявки; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) изпраща `tools/list` като първа съвременна заявка на пет езика | Няма |
| Полета за самоличност спрямо удостоверяване | НЕСЪГЛАСУВАНО | OK | [Security](../02-Security/README.md) и [Core Concepts](../01-CoreConcepts/README.md) са съгласни: самоличността е SHOULD, а примерите следват общоприет подход. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Няма |
| Съвместимост и резервен вариант за stdio | ПОВЪРХНО | OK | Замразени равностойни реализации в [урок 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 теста, включително мерки за сигурност при отдалечено наблюдение) както и реализации на TypeScript, C#, Rust и Java. Грешките с разрешения се отделят от резервния вариант | Отдалечените наблюдения не удостоверяват поддръжка на хостваната версия от юли |
| Няма сесии; идентификатори, издадени от сървъра | OK | OK | Формулировката „билет за искане“ в [3.17](../03-GettingStarted/17-stateless-core/README.md); идентификаторът на обаждащия се A се отказва на обаждащия се B в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Няма |
| Задължителни HTTP заглавки и остарял GET | OK | OK | Повторно използвани отрицателни случаи на заглавките в [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), включително `test_tools_list_without_mcp_name_passes` | Няма |
| Дублиране на персонализирани параметри и политика на шлюза | ПОВЪРХНО | OK | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md): анотирани, несекретни `region`, валидни/невалидни анотации, несъответствие в тялото; Python (44 теста) и [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Незадължителната политика на APIM не е приложена към работещ шлюз (НЕПРОВЕРЕНО; няма платени ресурси) |
| Відпаднал SSE отговор, повторни опити | ПОВЪРХНО | OK | Тестове за отпаднал отговор на шлюза (нов идентификатор на заявка не повтаря записването); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [трасета в реално време](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Трасетата в реално време използват транспортни механизми в паметта |
| Абонаменти спрямо известия за заявки | ПОВЪРХНО | OK | [Урок 3.19](../03-GettingStarted/19-subscriptions/README.md): потвърждение, филтър, идентификатор на абонамент, прекратяване и повторно прослушване, `test_graceful_close_then_relisten_and_refetch`; [записващо устройство за wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | само за Python |
| Полета за кеша и стабилен ред на инструментите | OK | OK | проверки на 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Няма |
| Частен кеш, пагинация, икономика на кеширането на prompt | ПОВЪРХНО | OK | [Лабораторно упражнение за кеширане](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: студено/топло/и изтекло; отделни курсори, смяна на обаждащия се, едно `listChanged` инвалидиране, MRTR никога не се кешира, стабилността на префикса на prompt се измерва отделно); [Порт на TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Стабилността на префикса на prompt се измерва в байтове, а не чрез попадения в кеша на доставчика |
| Грешки за ресурси и резервирани диапазони | ОК | ОК | Кратката справка за грешки в [ръководството от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) обхваща `-32021`, old-server `-32002` и резервирания диапазон | Няма |
| Премахнати методи и остарял Logging | ОК | ОК | Бележка за нивото на логване в справочната карта; `ping` и `logging/setLevel` връщат `404` с `-32601` в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Няма |
| Пренасяне на проследяването през MCP хопа | ПОВЪРХНОСТНО | ОК | W3C `traceparent`/`tracestate`/`baggage` проверки в тестовете на gateway; корелирани проследявания в два процеса в [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Не се изпълнява бекенд за експортиране |
| MRTR и `resultType` | ОК | ОК | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) отхвърля непозната стойност и ограничава „липсва означава пълно“ до по-старите партньори | Няма |
| Иницииране в режим URL | ПОВЪРХНОСТНО | ОК | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): точно местоназначение, съгласие, без предварително извличане, без тайни във фреймовете, повторен опит за резултата, без `elicitation/complete`; паритет с Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Не се стартира браузър; местоназначението е loopback фикстура |
| Корени/Извадка като концепции за съвместимост | ОК | ОК | [3.14](../03-GettingStarted/14-sampling/README.md) запазва URL и пренасочването си; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) започва с изрични аргументи; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) е „Извикай модел директно“ | Няма |
| Общо договаряне на разширения | ПОВЪРХНОСТНО | ОК | Една и съща заявка със и без разширението в [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) и [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); резервният вариант при неподдръжка на EMA | Няма |
| Политика за пускане на разширения | ОСТАРЯЛО | ОК | Експериментално, Бета и Стабилно, както и поддръжка на ниво пакет, протокол и хост, в [ръководството от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма |
| Асинхронни задачи | ПОВЪРХНОСТНО | ОК | [лабораторията Tasks](../05-AdvancedTopics/mcp-tasks/README.md): включване по избор, незабавно изпълнение срещу задача, рестартиране, периодично проверяване с jitter, `tasks/update`, краен резултат, намерение за отмяна, грешен извикващ; Python (21 теста) и C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | спецификацията Tasks е фиксирана на `ext-tasks@cc9aaac`; няма лаборатория Tasks за TypeScript или Rust |
| MCP Apps | ОК | ОК | Сравнение с хост без UI в [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Няма |
| Разширение за управлявана корпоративна автентикация и M2M | ЛИПСВА | ОК | [избираема корпоративна тема](../05-AdvancedTopics/mcp-enterprise-auth/README.md): седем HTTP транскрипта, Python (33 теста) и TypeScript (13); три отделни аудитории, отхвърляне на грешна аудитория и резервен вариант при неподдръжка | Само локални издатели: реални Entra и Okta, SAML твърдения и `server/discover` от фикстурата са НЕПРОВЕРЕНИ |
| Умения, карти на сървъри, събития | ЛИПСВА | ОК | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) с етап и дата; една ограничена избираема тема в [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 теста); проверки на карти и умения в [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Уменията се тестват само от страната на хоста |
| OAuth, метаданни на ресурси, CIMD/DCR | ОК | ОК | Редът на регистрация е посочен в [Сигурност](../02-Security/README.md); тестът за резервен вариант при DCR е запазен | Няма |
| Проверки за объркване по RFC 9207 | ОК | ОК | Урокът препраща към `flow.test.ts` случая и назовава тримата издатели | Няма |
| Обхвати и повишаване на правата | ПОВЪРХНОСТНО | ОК | Обединяване на обхвати, ограничени повторни опити, отказът запазва съществуващия достъп: тестове за повишаване на правата в gateway | Няма браузърен поток PKCE (НЕПРОВЕРЕНО) |
| Токени за обновяване и откриване на издател по пътя | ПОВЪРХНОСТНО | ОК | Редът на откриване на издател с път и отказан токен за обновяване в корпоративните тестове; нито едното не разширява достъпа | Няма |
| Пропускане на токени, заместник, SSRF, кражба на handle | ОК | ОК | „Отвличане на state-handle“ за съвременни крайни точки в [Сигурност](../02-Security/README.md) | Няма |
| Отравяне на инструменти, инжектиран изход от инструмент, верига на доставки | ПОВЪРХНОСТНО | ОК | Офлайн проверка в [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): променено описание изисква ново одобрение, изходът остава данни; проверки на дизайна на инструментите | Няма |
| Регистър/откриване/публикуване | ПОВЪРХНОСТНО | ОК | Локално `server.json` проверено спрямо фиксирана схема; идентичността на пакета и пространството от имена са съгласувани; няма публично подаване | Няма |
| Inspector, договори и регресия | ПОВЪРХНОСТНО | ОК | [`conformance.yml`](../../../.github/workflows/conformance.yml) сега включва 32 задължителни сценария за SDK клиент и 37 задължителни сценария за фиктивен сървър, запазени записи на протокола и отрицателни проверки за точно определена грешка и за двете роли; [резултати от последващи проверки](#conformance-follow-up-december-5) | Каноничният сървър запазва 29 проверки, обозначени като `not implemented in lesson scope`; успешният резултат на фикстурата не го сертифицира. Един upstream клиентски mock изрично е остарял; седем информационни сценария не се поддържат от този драйвер. Inspector 2.17.0 остава НЕПРОВЕРЕН |
| Хоризонтално мащабиране, serverless и цена/латентност | ПОВЪРХНОСТНО | ОК | [Лаборатория с две реплики](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): отделни процеси, споделено хранилище, рециклирана реплика, латентност и корелирани проследявания (7 теста) | Разгръщането на ACA е избираема тема и не е изпълнено (НЕПРОВЕРЕНО; платено) |
| Дизайн на инструменти и структурирани резултати | ПОВЪРХНОСТНО | ОК | [Дизайн на инструменти](../08-BestPractices/tool-design/README.md) (37 теста): изходи във вид на масив и скалар, грешка в схема, ограничено композиране, само локално `$ref` | Изборът на инструмент от модела използва детерминистична заглушка, а не работещ модел |
| Празен курсор за страниране | ОК | ОК | Празните и пропуснатите курсори се тестват отделно в [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Няма |
| Миграция между езици | НЕСЪОТВЕТСТВАЩО | ОК | Една [споделена транскрипция на протокола](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [карти](../../../03-GettingStarted/20-migrate-legacy-peer/cards) за всеки език; [матрица на възможностите](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) с [датирани заснемания от Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) и очаквана проверка за неподдържан съвременен вариант | Go и Ruby са само справочни бележки; хостваните ревизии на Foundry остават НЕПРОВЕРЕНИ |
| Насоки за сътрудници и актуалност на доказателствата | ОСТАРЯЛО | ОК | [AGENTS.md](../AGENTS.md) използва 00–12, реда за C# 2.4.1 и изрично правило за заместване | Няма |

## Покритие на нормативния контролен списък

| Елемент от контролния списък | Урок | Тест | Резултат |
| --- | --- | --- | --- |
| M1 Няма сесии; handles не са средство за оторизация | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Сигурност](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (на извикващ B му е отказан handle на извикващ A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тествано |
| M2 Няма инициализация; за всяка заявка `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [първият сървър](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Тествано |
| M3 `server/discover`; правила за проверка чрез stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) и портове | Тествано |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тествано (Python) |
| M5 Няма `ping`/`logging/setLevel`; за всяка заявка `logLevel` | [ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тествано |
| M6 Включване на Tasks по избор; получаване на/актуализация/отмяна | [лаборатория Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Тествано |
| M7 MRTR `input_required`, нов идентификатор, непрозрачно състояние с ограничен обхват | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Тествано |
| M8 `resultType`; непознатите се отхвърлят; липсващото се допуска само за по-стари партньори | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Тествано |
| M9 Няма възобновяване на SSE; нов идентификатор; безопасност при повторно възпроизвеждане на ниво приложение | [Лаборатория Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar-и](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тествано |
| m1 Договаряне на разширения | [лаборатория Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [избираема тема Бета](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Тествано |
| m2 Ключове за проследяване W3C в `_meta` | [Лаборатория Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [две реплики](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Тествано |
| m3 Детерминистичен `tools/list` ред | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тествано |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; не идентификационни данни | [Лаборатория Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Тествано |
| m5 `ttlMs`/`cacheScope`; частни кешове; TTL не е периодично проверяване | [Лаборатория за кеширане](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Тествано |
| m6 Липсващ ресурс `-32602`; приемане на стар `-32002` | [ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` тествано; приемането на `-32002` се преподава (няма фикстура за стар сървър на ресурси) |
| m7 RFC 9207 `iss` | [Сигурност](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; корпоративни тестове | Тествано |
| m8 DCR `application_type` | [Сигурност](../02-Security/README.md), [корпоративна транскрипция 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` тест на DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тествано |
| m9 Идентификационни данни, индексирани по издател | [Сигурност](../02-Security/README.md) | `flow.test.ts`; корпоративни тестове за Python и TypeScript | Тествано |
| m10 JSON Schema 2020-12; всяка JSON стойност; без мрежа `$ref`; ограничено съставяне | [Дизайн на инструментите](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); тестове на изходната схема 3.20 | Тествано |
| m11 Не `elicitation/complete`; режим с URL за чувствителен вход | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Тествано |
| m12 Разпределение на грешките | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` шлюзът, `-32021` задачите, `-32022` 3.17 | Тествано; преподава се „никога не извеждай `-32002` или `-32042`“ |
| D1 Корени, вземане на проби, протоколно журнализиране | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Тествани замени: изричен отказ на манипулатора в `test_advanced.py`; за всяка заявка `logLevel` в [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тествани замени; датата за допустимост 2027-07-28 се преподава, но не се обещава премахване |
| D2 Стар HTTP+SSE | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Стар необработен `404` в `05-AdvancedTopics/tests/conftest.py` | Тествано |
| D3 Вземане на проби `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Няма | Преподава се: в момента няма пример за изпращане на Sampling |
| D4 Само за съвместимост с DCR | [Сигурност](../02-Security/README.md) | Тестът за резервен вариант на DCR е запазен | Тествано |
| Числови граници на PR 2710 | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма | Преподава се: корекция на генератор на схеми без влияние върху средата на изпълнение |
| Жизнен цикъл на SEP-2596, процес на SEP-1850 | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма | Преподава се като процес, а не като RPC |
| Токени за опресняване на SEP-2207 | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тестът за отказан токен за опресняване | Тествано |
| Натрупване на обхвати в SEP-2350 | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Тестове за повишаване на нивото на достъп | Тествано |
| Ред на метаданните за AS в SEP-2351 | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест за издател с път | Тествано |
| Списъкът в PR 2463 е наборът от разрешени елементи и може да е празен | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [лабораторно упражнение за кеширане](../04-PracticalImplementation/caching/README.md) | Превключване на извикващия в `test_caching.py` | Преподава се; проверяват се списъци за всеки извикващ, но не и празен разрешен списък |
| Страниране: празен курсор, един обхват, трептене/изчакване с нарастващо закъснение | [Страниране](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Тествано |
| Отмяна и HTTP кадриране | [Функции на протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` празен) | Тествано |
| SSE поддържане на връзката, `X-Accel-Buffering: no` | [Функции на протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Тествано |
| Жизнен цикъл на stdio, изключване, уникалност на ID на заявките | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [в реално време](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | тестове при затваряне на stdin; тестът за ID на заявка е в [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Тествано |
| Без тайни във формулярите; Roots не налага ограничения; completions са ограничени до 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Тестове за тайни във кадъра в `test_url_mode.py` | Формулярите са тествани; ограничението от 100 се преподава (в нито един пример на курса няма реализация на completion) |
| SEP-2484 е условие за приемане на SEP | [README за съответствие](../.github/conformance/README.md) | Няма | Преподава се |
| Разширение: Apps (Стабилно) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Съществуващ проект на хост за Apps | Преподава се със сравнение с хост без UI |
| Разширение: EMA, клиентски идентификационни данни (Стабилно) | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тествано (локални издатели) |
| Разширение: Tasks (Бета) | [Лабораторно упражнение за Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` е ID на задачата; cancel не означава завършване | Тествано |
| Разширение: Skills, Server Cards, Events (Бета) | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Тествано (избираема тема) |
| Разширение: експериментално | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Няма | Преподава се: фиксирайте ревизиите; само избираеми теми |

## Обобщение на промените

| Кратък раздел | Елемент | Какво се промени | Файлове | Тестове | Резултат |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Пропуск 1: частно кеширане | Клиент за кеш с два принципала; едно `listChanged` обезсилване; MRTR никога не се кешира | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Успешно |
| §1, §6.2 | Пропуск 2: слушане и възстановяване | Урок 3.19 с два заснети потока, повторно слушане и ключ на операцията | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Успешно |
| §1, §6.3 | Пропуск 3: устойчиви Tasks | Лабораторно упражнение за Tasks на Python и C# (пакет Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Успешно |
| §1, §6.5 | Пропуск 4: шлюз | `x-mcp-header` огледално отразяване, удостоверена политика, повишаване на нивото и W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Успешно |
| §1, §6.7 | Пропуск 5: условие за миграция | Урок 3.20 със замразени партньори на пет езика | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Успешно |
| §2 | Карти за миграция на SDK | Карти за TypeScript, Python, C#, Rust и Java; Go/справочна бележка за Ruby; бележки за нивата и инструментите | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Комплекти тестове за урок 3.20 | Успешно |
| §2, §4 | C# 2.4.1 | Фиксираните версии бяха преместени от 2.4.0 след тестовете за регресия; добавен е пакет Tasks | `.csproj` файлове в модулите 03–05 | Комплекти тестове за NuGet | Успешно |
| §3 | Редове в матрицата на пропуските | Всичките 36 реда вече са OK с бележки за остатъчните въпроси | Вижте [матрицата на пропуските](#updated-gap-matrix) | Както е посочено | Успешно |
| §4 | Проверка за готовност 3.18 | Проверката изчаква реален отговор; нито едно условие не е отслабено | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | изпълнение на §10 | Успешно |
| §4 | Съответствие между Java и Rust | Само основен Java 3.17/фикстури за 3.18 и порт на стария партньор Java 3.20; Rust 3.17 с избора Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Комплекти тестове за Maven и Cargo | Успешно |
| §4 | Уточнения за хостваните услуги | На страниците Foundry се посочва, че ревизията на хоствана крайна точка не е удостоверена | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Няма (проза) | Готово |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Старите етикети за навигация са премахнати, URL адресите са запазени; изреченията за жизнения цикъл са пренаписани | README файлове на уроците | Няма (проза) | Готово |
| §5 | Работа в реално време и sidecars | „Попитай отново по-късно“, „кажи ми, когато се промени“, „кажи ми как върви“ едно до друго, по една следа на грешка за всяко | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Успешно |
| §6.4 | Съгласие за режим с URL | Режим с формуляр срещу режим с URL, точно местоназначение, съгласие, без предварително извличане, повторен опит за резултат | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Успешно |
| §6.6 | Discover не означава доверие | Регистър, Server Cards, `server/discover` и `tools/list` сравнени; локално `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Успешно |
| §6.8 | Избираема тема за предприятия | Делегиране от потребител, M2M, EMA ID-JAG, три аудитории, резервен вариант | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Успешно |
| §6.9 | Две реплики | Отделни процеси, споделено хранилище, повторно използвана реплика, латентност и следи | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Успешно; ACA НЕПОТВЪРДЕНО |
| §3 | Дизайн на инструментите | Структурирани резултати и безопасност на схемите | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Успешно |
| §3 | Бета разширения | Сравнение с етикети за етапите и едно избираемо упражнение за Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Успешно |
| §3, §7 | Условие за съответствие | Фиксирани комплекти тестове за клиент и сървър; отрицателни контроли; поточно предаване/идентичност/корекция на origin в каноничния сървър | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [шлюз](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 сценария за клиент, 37 сценария за сървър с фикстури, и двете отрицателни контроли и тестове за регресия на шлюза | Фикстурите преминават успешно; примерът в урока запазва 29 изрично ограничени базови проверки |
| §7 По-късно | Датирани отдалечени наблюдения | Заснета е отказана проверка за откриване от юли и независимо избрана стара връзка, договорила 2025-06-18; без идентификационни данни или извиквания на инструменти | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Пет `RemoteObservationTests` в комплекта от 25 теста за миграция; само локални партньори и запазени кадри | Успешно; няма твърдение за поддръжка от разстояние през юли |
| §8 | Покритие | Всеки елемент от контролния списък е свързан с | Вижте [покритието](#coverage-of-the-normative-checklist) | Както е посочено | Готово |
| §0.7 | Указания за сътрудници | Обхват 00–12, таблица на SDK с дати, правило за заместване | [AGENTS.md](../AGENTS.md), [дневник на промените](../changelog.md) | Няма (проза) | Готово |
| §10 | Корекция на набора | Самостоятелен `pytest` в модул 05 изпълнява само набора от тестове на модула | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 преминали | Успешно |

## Критерии за завършване на пътната карта

| Етап | Критерии за завършване | Състояние |
| --- | --- | --- |
| Сега | В пътя на обучаемия няма твърдение за универсално ръкостискане или първо извикване | Изпълнено: уроците за Inspector и клиента са пренаписани; споделена транскрипция изпраща `tools/list` първото |
| Сега | Тестът за кеширане се проваля, ако ключовете се споделят между принципали | Изпълнено: `test_caching.py` тестове за разделяне и превключване на извикващия |
| Сега | CI посочва точно версията, ревизията и сценария на upstream; отрицателна фикстура води до неуспешно изпълнение на задачата | Изпълнено: `conformance.yml` фиксира версията, ревизията и набора от изисквания; `broken_server.py` се проваля `sep-2575`. [Доказателства от GitHub Actions](#observed-github-actions) в посочената ревизия |
| Сега | Оценена е корекцията за .NET | Изпълнено: 2.4.1 е прегледана и фиксираните версии са обновени |
| Следва | Заснети са два отделни потока | Изпълнено: записващо устройство за wire формат 3.19 |
| Следва | Задача се запазва след рестартиране на клиента; Tasks не се използват без изрично включване | Изпълнено: `test_tasks.py` |
| Следва | Заглавките/съгласуваността на тялото и идентичността са проверени | Изпълнено: тестове на шлюза |
| Следва | Нито един тест не изисква идентификационни данни за продукционната среда | Използват се само локални издатели, loopback партньори и замразени данни |
| По-късно | Матрица на възможностите с доказателства или причина „НЕПРОВЕРЕНО“ за всяка клетка | Изпълнено: [матрица на възможностите](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| По-късно | Датирани отдалечени наблюдения | Изпълнено за публичната крайна точка на Learn: [кадри с дата и час в UTC и възпроизвеждане](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) разграничават очакваната неподдържана юлска проверка от каталог от 2025-06-18. Foundry и интерактивните хостове остават НЕПРОВЕРЕНИ |
| По-късно | Проверете отново разширенията Beta и целевата дата през март 2027 след публикуването | Отложено до наличието на стабилна версия с етикет, както изисква заданието |

### Съгласуване на приемането на реализацията

Проверочният етап за сървъра във фазата „Сега“ не обхващаше цялата препоръка от §3. Последващата работа
добавя SDK клиент, съобразен със сценариите, всичките 32 задължителни клиентски
сценария, отделна клиентска CI задача и запазени резултати. Ограниченията за
[съответствие](../.github/conformance/README.md#read-the-results-with-care)
все още разграничават пълното покритие на фикстурите от каноничния сървър на набора от проверки и
неподдържаните информационни сценарии от задължителните неуспешни проверки.

Предишните отворени елементи за реализация бяха съгласувани с техните комити
и доказателствата от изпълнението. Проследяването на преводите е изключено по искане на потребителя,
тъй като преводите се генерират автоматично.

## Отворени решения и настройки по подразбиране

Поддържащите трябва да потвърдят тези настройки по подразбиране.

1. **Задължителен тест за оперативна съвместимост:** Python плюс TypeScript. Каноничната
   цел за съответствие е сървърът на урок 3.17 на Python.
2. **Гарантирани разширения:** Apps (Стабилно) и Tasks (Бета). Всичко останало е
   по избор.
3. **Платено внедряване в облак:** по избор, не е оценяван резултат.
4. **Няма гаранция за всяка клетка:** Ограниченията на Java за разширенията, двете забележки за хостваните среди
   и липсващият Go модул са посочени в матрицата на възможностите.
5. **Фиксирана версия за съответствие:** в заданието е посочена v0.1.16, която предхожда юлския
   набор от изисквания. Тестът фиксира версия `0.2.0-alpha.12` на `c37eec8` с
   `--requirements 2026-07-28`. Заменете я с първата стабилна версия, която
   включва юлския набор.

### Бележки за поддържащите

- TypeScript, C# и Rust `Auto` се връщат към `initialize` след stdio
  `-32010`. Лабораторните упражнения предотвратяват такова понижаване; това е практическа мярка, а не
  правило на спецификацията. Все още не е подаден проблем в upstream.
- В някои lockfile URL адреси фигурира `resolved` вътрешният npm прокси.
- Примерите за Aspire и Foundry все още извличат по-стари MCP пакети транзитивно.
- `openai==3.61.0` (фиксирана версия от upstream чрез Dependabot) не беше налична в
  огледалото на машината за компилация; инсталирането на CI за модул 05 не можа да бъде възпроизведено локално.
- markdownlint (правилата по подразбиране) не отчита нови нарушения на правила спрямо базовата
  версия с изключение на дължината на реда (MD013, която вече е част от базовата версия,) и едно нарушение MD034 в
  `08-BestPractices/tool-design/README.md`. Този самостоятелен имейл адрес е умишлено оставен:
  `test_lesson_readme_lists_every_fixture_request` проверява дали README
  съдържа дословно всяка заявка за фикстура.

## НЕПРОВЕРЕНИ елементи

| Елемент | Причина |
| --- | --- |
| Локални изпълнения на Windows с Python 3.13.17 | Локално беше налична само 3.13.14; наблюдаваният работен поток на Linux е конфигуриран за 3.13.17 |
| Възстановяване на пакети от публичните npm и PyPI | Възстановяването на пакетите използваше вътрешно огледало |
| Информационни сценарии на клиентския тест | Седем нереализирани случая за разширения/след публикуването се запазват като неподдържани и не се оценяват за юли. Задължителните сценарии се изпълняват |
| Inspector 2.17.0 | Изисква интерактивна сесия в браузър |
| Правило на APIM | Не е приложено; би изисквало платен шлюз |
| Внедряване на ACA с две реплики | Незадължителна платена задача по избор |
| Реални Entra или Okta, браузърен поток SAML, PKCE | По замисъл се използват само локални издатели |
| Локални примери за Rust в Windows, за които е необходим компилатор на C | На локалната машина няма компилатор; задачите CI за съответните примери преминаха на Linux за посочената версия |
| Интеграция на хоста AI Toolkit в модул 10 | Неговата офлайн задача CI за пример премина; това не тества реалния хост AI Toolkit |
| Хоствани версии на Foundry и оперативна съвместимост с интерактивен хост | Датираното отдалечено наблюдение обхваща само публичната крайна точка на Learn и клиента на Python SDK; не са използвани крайна точка на наемател, реални идентификационни данни, Inspector или VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` от реален партньор | Наборът от тестове използва SDK директно; нито един замразен партньор не изпраща тези грешки, затова транспортна заглушка ги покрива |
| Спецификацията Tasks отвъд `ext-tasks@cc9aaac` | Разширението Beta може да се промени |
| Tasks за TypeScript или Rust; Rust 3.18; абонаменти извън Python | Извън задължителните заданието езици |

## Последваща работа по превода

Изключено по искане на потребителя: преводите се генерират автоматично.
Не са променяни преведени файлове или конфигурация за превод.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->