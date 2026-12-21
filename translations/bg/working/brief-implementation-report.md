# Доклад за пропуските в продукционната готовност: отчет за изпълнението

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Дата на доклада:** 2026-12-05.
**Документ:** „MCP за начинаещи: докъде не достига текущият курс за продукционна употреба“,
проверен на `063e064` спрямо стабилната редакция 2026-07-28.
**Базова версия на клона:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Обхват:** англоезичните източници в модулите 00–12, основните документи и CI. Не е редактиран файл под
`translations/` или `translated_images/` .

> [!NOTE]
> Този доклад заменя твърденията за все още отворени пропуски в
> [инвентаризацията на миграцията от 2026-07-28](mcp-2026-07-28-migration.md) там, където двата документа
> се разминават. Тази инвентаризация е запазена непроменена като датирана история на одита.

## Как да четете резултатите

**Липсващият шлюз за клиента/и сървъра вече е реализиран.** Съгласуване с плана
на 5 декември установи, че първоначалният шлюз тестваше само сървъри. Последващата работа
добавя всички 32 задължителни сценария за клиент от upstream и един отрицателен клиент, като
запазва доказателствата. 36-те реда в матрицата са OK според критериите на/тестовия стенд
по-долу, а не са сертификат за готовност за продукционна употреба. Поправени са пет канонични
грешки на сървъра; **29 остават изрично обозначени като
нереализирани в обхвата на урока**.

- **Тествано** означава, че проверен тест упражнява поведението и е преминал в
  описаната по-долу среда.
- **Преподадено** означава, че урокът обяснява правилото, но няма изпълнима повърхност в примерите на курса за него.
  Посочена е причината.
- **НЕПРОВЕРЕНО** означава, че проверката не е изпълнена и е посочена причината.
- Статус OK в матрицата на пропуските означава, че препоръчаното в доклада действие е
  изпълнено и съответният тестов стенд или тест е преминал. Това не сертифицира всяка
  реализация в курса.

## Среда

| Инструмент | Използвана версия | Целева версия в хранилището |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (не е наличен на машината за компилация; НЕПРОВЕРЕНО за точната корекция) |
| `mcp` (SDK за Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Съответствие с upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` към `c37eec8` | Вижте [фиксираната версия за съответствие](#open-decisions-and-defaults) |

Всички локални изпълнения бяха на Windows 11. Възстановяването на пакетите използваше вътрешно огледало, затова
възстановяване от публичен npm или PyPI е НЕПРОВЕРЕНО.

Описаната по-горе локална среда се различава от
[наблюдаваните изпълнения в GitHub Actions](#observed-github-actions).
[Датираните отдалечени наблюдения](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
използваха същия клиент на Python, без идентификационни данни или извиквания на инструменти.

## Възпроизвеждане на раздел 10

| Команда | Резултат |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 теста OK, включително приемане на localhost/за Origin 127.0.0.1 и отхвърляне на външен Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 теста OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 преминали |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 преминали |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 преминали |

И петте команди бяха изпълнени отново на 5 декември след промените в отдалеченото наблюдение.
След промяната за Origin при loopback връзки тестовете на протокола 3.17 и двете upstream
изпълнения на сървъра бяха повторени: сървърът на урока има 29 известни, 0 неочаквани и 0 остарели
проверки в базовата линия, а референтният тестов стенд преминава всички 37 задължителни сценария
без базова линия. Разширеният набор за миграция премина отделно **25 теста,
21 под-теста**; петте му теста за наблюдение използват само loopback или замразени кадри.

Пробата за готовност на HTTP в 3.18 вече не изтича при първо изпълнение на студен старт. Корекцията
е в [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
нито едно твърдение в проверките не е отслабено.

### Примерен CI и езикови набори от тестове

Примерният изпълнител е [`samples_ci.py`](../../../.github/scripts/samples_ci.py), управляван
от [`samples.json`](../../../.github/samples.json). Собствените му модулни тестове преминават (55 OK,
включително избора на офлайн набора за миграция при промяна на отдалечен запис).
Това са резултати по отделни набори, а не общ процент на успешно преминатите тестове в курса.

| Екосистема | Резултат | Не е изпълнено и защо |
| --- | --- | --- |
| npm (TypeScript) | Премина | Няма |
| pip (Python) | Премина | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` НЕПРОВЕРЕНО (изисква хоста на AI Toolkit). Командата за набора в модул 05 преминава (33 преминали), но инсталирането в CI е НЕПРОВЕРЕНО, защото огледалото изостава `openai==3.61.0`, фиксирана upstream версия от Dependabot |
| NuGet (.NET) | Премина | Няма |
| Maven (Java) | Премина | Няма |
| Cargo (Rust) | Премина | `03-llm-client` а за `06-http-streaming` HTTP сървъра е необходим компилатор на C `ring`/`aws-lc-sys`; НЕПРОВЕРЕНО на тази машина |
| Съответствие с upstream | Последващи локални изпълнения: 32 задължителни сценария за клиента преминават (402 проверки); 37 задължителни сценария за тестовия сървър преминават; и двата отрицателни контрола се провалят точно както се очаква; каноничният сървър има 29 известни, 0 неочаквани и 0 остарели грешки | По-ранните изпълнения в GitHub Actions на `def2bac38` обхващаха само сървъри и 34 канонични грешки; те не удостоверяват последващата работа |

Гол `pytest` в `05-AdvancedTopics` събираше папките на лабораторните упражнения
рекурсивно, при което `client.py` и `server.py` имената се дублират.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) сега ограничава обхвата
до набора от тестове на модула, като съвпада с командата CI. Лабораторните упражнения запазват собствените си
`unittest` команди.

### Наблюдавани изпълнения в GitHub Actions

Изпълнението на [проверка за съответствие](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
завърши успешно на **2026-12-05 в 01:58:02 UTC** за
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. В журналите се вижда:

- Каноничен сървър: 34 предварително установени известни грешки, 0 неочаквани, 0 остарели.
- Тестов сървър: няма неуспешни задължителни проверки.
- Отрицателен тестов стенд: изходен код 1 точно за трите очаквани проверки на версията.

Изпълнението на [примерния CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
за същата редакция завърши успешно на **2026-12-05 в 02:08:12 UTC**:
всички **58 задачи** преминаха успешно (изборът и 57 примерни задачи). Това включва
тестовете за удостоверяване на TypeScript, драйверите за предаване на данни, Python/договорите на .NET и/наборите за Rust.
Работният поток се изпълняваше на `ubuntu-24.04`; петте езикови задачи за урок 3.20, включително
новите офлайн тестове за отдалечено наблюдение, преминаха. Това са резултати от задачи на работния поток,
а не общ процент на успешно преминалите тестови случаи в курса.

Тези изпълнения заменят по-ранните доказателства на `da9ffd081`, включително
предишната уговорка в доклада за чакаща проверка в Linux. Те удостоверяват само посочената редакция;
нито чакаща задача, нито успешно изпълнение на по-ранна редакция удостоверява по-нов комит.

### Последваща проверка за съответствие, 5 декември

Новият [шлюз за клиента](../.github/conformance/README.md#sdk-client-and-negative-client)
няма базова линия на грешките. Всички 32 задължителни сценария преминават, включително
случаите с отрицателна проверка на издателя, повишаването на обхвата, метаданните, отразяването на заглавките и MRTR.
Седем допълнителни информационни сценария са изрично неподдържани от този
драйвер, а грешките им в upstream се запазват отделно.

Клиентът с липсващи метаданни се проваля само при
`request-metadata:sep-2575-client-populates-meta`. Седем теста на изпълнителя проверяват
липсващи резултати, неочаквани успехи и неправилни грешки. Два теста с реален шлюз
проверяват поправения поток на абонамента и метаданните за идентичност. Всичките пет команди от §10
запазват отчетения брой успешно преминали тестове след промените.

Каноничната базова линия намаля от 34 на 29 след поправянето на буферираните отговори за listen
добавянето на метаданни за версията на репликата и разрешаването на Origin само за loopback връзки
в езиковите имплементации на HTTP 3.17.
Всеки останал елемент е обозначен като `not implemented in lesson scope`;
примерът с кошницата от два инструмента не предоставя тези възможности на upstream тестовия стенд.
Отделно референтният тестов стенд преминава всичките 37 задължителни сценария за сървъра
без базова линия. Резултатът от този тестов стенд не сертифицира примерния код в урока.

Фиксираният `json-schema-ref-no-deref` мок на клиента изисква изрично
избрания по-стар жизнен цикъл. Успешното преминаване доказва безопасно `$ref` обработване, а не поддръжка на юлския протокол за предаване на данни
. Драйверът записва това изключение заедно с останалите доказателства за предаване на данни.

## Актуализирана матрица на пропуските

Всеки ред запазва формулировката на документа за съответната област. Номерата на редовете в документа се отнасят
до проверявания комит.

| Област от спецификацията | Преди | Сега | Доказателства | Остатъчен проблем или пречка |
| --- | --- | --- | --- | --- |
| Съвременен формат на заявките и грешки във версията | OK | OK | Анотиран формат на заявката в [първия сървър](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) проверки `-32022` с `supported`/`requested` | Няма |
| Трябва ли клиентът първо да открие сървъра? | НЕПРАВИЛНО | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) сега казва „този клиент първо открива сървъра“ и показва две валидни първи заявки; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) изпраща `tools/list` като първа съвременна заявка на пет езика | Няма |
| Полета за идентичност спрямо удостоверяване | НЕСЪГЛАСУВАНО | OK | [Security](../02-Security/README.md) и [Core Concepts](../01-CoreConcepts/README.md) са съгласни: идентичността е SHOULD и конвенция в примерите. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Няма |
| Съвместимост на stdio и резервен вариант | ПОВЪРХНОСТНО | OK | Замразени връзки между партньори в [урок 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 теста, включително предпазни мерки за отдалечено наблюдение) плюс портове за TypeScript, C#, Rust и Java. Грешките в разрешенията се разглеждат отделно от резервния вариант | Отдалечените наблюдения не удостоверяват поддръжка на хоствана юлска версия |
| Няма сесии; идентификатори, задавани от сървъра | OK | OK | Формулировката „билет за заявка“ в [3.17](../03-GettingStarted/17-stateless-core/README.md); идентификаторът на повикващия A е отказан на повикващия B в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Няма |
| Задължителни HTTP заглавки и остарял GET | OK | OK | Отрицателни случаи за заглавките, повторно използвани в [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), включително `test_tools_list_without_mcp_name_passes` | Няма |
| Отразяване на потребителски параметри и правила за шлюза | ПОВЪРХНОСТНО | OK | [Лабораторно упражнение за шлюза](../05-AdvancedTopics/mcp-gateway-policy/README.md): анотирана неповерителна `region`, валидни/невалидни анотации, несъответствие в тялото; Python (44 теста) и [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Незадължителната политика на APIM не е приложена към шлюз на живо (НЕПРОВЕРЕНО; няма платени ресурси) |
| Изпуснат SSE отговор, повторни опити | ПОВЪРХНОСТНО | OK | Тестове за изпуснати отговори на шлюза (нов идентификатор на заявка не повтаря записа); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [трасета в реално време](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Трасетата в реално време използват транспортни средства в паметта |
| Абонаменти спрямо известия за заявки | ПОВЪРХНОСТНО | OK | [Урок 3.19](../03-GettingStarted/19-subscriptions/README.md): потвърждение, филтър, идентификатор на абонамент, прекъсване и повторно слушане, `test_graceful_close_then_relisten_and_refetch`; [записвач на предаванията по мрежата](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | само за Python |
| Полета за кеширане и стабилен ред на инструментите | OK | OK | проверки на 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Няма |
| Частен кеш, пагинация, икономика на кеширането на подсказки | ПОВЪРХНОСТНО | OK | [Лабораторно упражнение за кеширането](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: броят при студено/топло/и изтекло състояние, различни курсори, смяна на повикващия, едно `listChanged` невалидиране, MRTR никога не се кешира, стабилността на префикса на подсказката се измерва отделно); [Порт за TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Стабилността на префикса на подсказката се измерва в байтове, а не чрез кеш попаденията на доставчика |
| Грешки за ресурси и запазени кодове | ОК | ОК | Кратката справка за грешки в [ръководството от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) обхваща `-32021`, стария сървър `-32002` и запазения диапазон | Няма |
| Премахнати методи и остаряло Logging | ОК | ОК | Бележка за нивото на регистриране на справочната карта; `ping` и `logging/setLevel` връщане `404` с `-32601` в [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Няма |
| Разпространение на трасета през MCP връзката | ПОВЪРХНОСТНО | ОК | W3C `traceparent`/`tracestate`/`baggage` твърдения в тестовете на шлюза; корелирани трасета между два процеса в [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Не се изпълнява бекенд за експортиране |
| MRTR и `resultType` | ОК | ОК | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) отхвърля неизвестна стойност и ограничава значението на „липсва означава пълно“ до по-стари партньори | Няма |
| Извличане с URL режим | ПОВЪРХНОСТНО | ОК | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): точно местоназначение, съгласие, без предварително извличане, без тайна в кадрите, повторен опит за резултата, без `elicitation/complete`; паритет с Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Не се стартира браузър; местоназначението е фиктивна среда на loopback |
| Коренови пътища/Вземането на проби като концепции за съвместимост | ОК | ОК | [3.14](../03-GettingStarted/14-sampling/README.md) запазва URL адреса и пренасочването си; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) започва с изрични аргументи; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) е „Извикайте модел директно“ | Няма |
| Общи договорки за разширения | ПОВЪРХНОСТНО | ОК | Една и съща заявка със и без разширението в [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) и [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); резервният вариант при липса на поддръжка на EMA | Няма |
| Политика за пускане на разширения | ОСТАРЯЛО | ОК | Експериментална, Бета и Стабилна версия, както и поддръжка от пакета, по протокол и от хоста, в [ръководството от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма |
| Асинхронни задачи | ПОВЪРХНОСТНО | ОК | [Лабораторно упражнение за Tasks](../05-AdvancedTopics/mcp-tasks/README.md): включване по избор, незабавно изпълнение или задача, рестартиране, периодична проверка с произволно отместване, `tasks/update`, краен резултат, намерение за отмяна, грешен извикващ; Python (21 теста) и C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Спецификацията за Tasks е фиксирана към `ext-tasks@cc9aaac`; няма лабораторно упражнение за Tasks на TypeScript или Rust |
| Приложения на MCP | ОК | ОК | Сравнение с хост без потребителски интерфейс в [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Няма |
| Удостоверяване, управлявано от корпоративна среда, и разширение M2M | ЛИПСВА | ОК | [Избираем елемент за корпоративна среда](../05-AdvancedTopics/mcp-enterprise-auth/README.md): седем HTTP транскрипта, Python (33 теста) и TypeScript (13); три отделни целеви аудитории, отхвърляне при грешна аудитория и резервен вариант при липса на поддръжка | Само локални издатели: реални Entra и Okta, твърдения SAML и `server/discover` на фиктивната среда са НЕПРОВЕРЕНИ |
| Умения, карти на сървъри, събития | ЛИПСВА | ОК | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) с етап и дата; едно ограничено избираемо упражнение в [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 теста); проверки на карти и умения в [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Уменията се тестват само от страната на хоста |
| OAuth, метаданни на ресурсите, CIMD/DCR | ОК | ОК | Редът на регистрация е посочен в [Сигурност](../02-Security/README.md); тестът за резервен вариант на DCR е запазен | Няма |
| Проверки за объркване съгласно RFC 9207 | ОК | ОК | Урокът препраща към `flow.test.ts` случая и назовава тримата издатели | Няма |
| Обхвати и повишаване на нивото на достъп | ПОВЪРХНОСТНО | ОК | Обединяване на обхватите, ограничен брой повторни опити, отказът запазва съществуващия достъп: тестове за повишаване на нивото на достъп в шлюза | Няма браузърен поток PKCE (НЕПРОВЕРЕНО) |
| Токени за обновяване и откриване на издател по пътя | ПОВЪРХНОСТНО | ОК | Ред на откриване на издател по пътя и отказан токен за обновяване в корпоративните тестове; нито едното не разширява достъпа | Няма |
| Препращане на токени, злоупотреба с посредник, SSRF, кражба на дескриптор | ОК | ОК | „Отвличане на дескриптор на състояние“ за съвременни крайни точки в [Сигурност](../02-Security/README.md) | Няма |
| Отравяне на инструменти, внедрен изход от инструмент, верига на доставки | ПОВЪРХНОСТНО | ОК | Офлайн проверка в [откриване спрямо доверие](../06-CommunityContributions/discover-vs-trust/README.md): промененото описание изисква ново одобрение, изходът остава данни; проверки на проектирането на инструменти | Няма |
| Регистър/откриване/публикуване | ПОВЪРХНОСТНО | ОК | Локално `server.json` проверено спрямо фиксирана схема; идентичността на пакета и пространството от имена са съгласувани; няма публично подаване | Няма |
| Inspector, договори и регресия | ПОВЪРХНОСТНО | ОК | [`conformance.yml`](../../../.github/workflows/conformance.yml) сега включва 32 задължителни сценария за SDK клиента и 37 задължителни сценария за сървъра на фиктивната среда, запазени записи на ниво протокол и отрицателни проверки с точно очакваните грешки и за двете роли; [резултати от последващите проверки](#conformance-follow-up-december-5) | Каноничният сървър запазва 29 проверки, обозначени като `not implemented in lesson scope`; чистият резултат на фиктивната среда не удостоверява сървъра. Един възходящ макет на клиента е изрично остарял; седем информационни сценария не се поддържат от този драйвер. Inspector 2.17.0 остава НЕПРОВЕРЕН |
| Хоризонтално мащабиране, безсървърна архитектура и цена/латентност | ПОВЪРХНОСТНО | ОК | [Лабораторно упражнение с две реплики](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): отделни процеси, споделено хранилище, рециклирана реплика, латентност и корелирани трасета (7 теста) | Разгръщането на ACA е избираемо упражнение и не е изпълнено (НЕПРОВЕРЕНО; платено) |
| Проектиране на инструменти и структурирани резултати | ПОВЪРХНОСТНО | ОК | [Проектиране на инструменти](../08-BestPractices/tool-design/README.md) (37 теста): изходи-масиви и скаларни изходи, неуспешна проверка на схема, ограничено съставяне, само локално `$ref` | Изборът на инструмент от модела използва детерминистична заглушка, а не реален модел |
| Празен курсор за странициране | ОК | ОК | Празните и пропуснатите курсори се тестват отделно в [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Няма |
| Миграция между езици | НЕСЪОТВЕТСТВАЩО | ОК | Един [споделен транскрипт на протокола](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [карти](../../../03-GettingStarted/20-migrate-legacy-peer/cards) на език; [матрица на възможностите](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) с [записани екранни снимки на Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) и очаквана неподдържана съвременна проверка | Go и Ruby са само справочни бележки; хостваните ревизии на Foundry остават НЕПРОВЕРЕНИ |
| Насоки за сътрудници и актуалност на доказателствата | ОСТАРЯЛО | ОК | [AGENTS.md](../AGENTS.md) използва 00–12, реда за C# 2.4.1 и изрично правило за заместване | Няма |

## Покритие на нормативния контролен списък

| Елемент от контролния списък | Урок | Тест | Резултат |
| --- | --- | --- | --- |
| M1 Няма сесии; дескрипторите не са средство за авторизация | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Сигурност](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (извикващият B няма достъп до дескриптора на извикващия A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тествано |
| M2 Няма инициализация; за всяка заявка `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [първи сървър](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Тествано |
| M3 `server/discover`; правила за проверка по stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) и портове | Тествано |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тествано (Python) |
| M5 Няма `ping`/`logging/setLevel`; за всяка заявка `logLevel` | [ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тествано |
| M6 Tasks се включва по избор; получаване на/актуализация/отмяна | [Лабораторно упражнение за Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Тествано |
| M7 MRTR `input_required`, нов идентификатор, непрозрачно състояние с ограничен обхват | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Тествано |
| M8 `resultType`; неизвестното се отхвърля; липсващото е разрешено само за по-стари партньори | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Тествано |
| M9 Няма възобновяване на SSE; нов идентификатор; безопасност при повторно изпълнение на ниво приложение | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md), [странични компоненти](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тествано |
| m1 Договаряне на разширения | [Лабораторно упражнение за Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [избираем елемент от Бета](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Тествано |
| m2 Ключове за W3C трасета в `_meta` | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md), [две реплики](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Тествано |
| m3 Детерминистичен `tools/list` ред | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тествано |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; не идентификационни данни | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Тествано |
| m5 `ttlMs`/`cacheScope`; частни кешове; TTL не е периодична проверка | [Лабораторно упражнение за кеширане](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Тествано |
| m6 Липсващ ресурс `-32602`; приемане на стар `-32002` | [ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` тествано; приемането на `-32002` се преподава (няма фиктивна среда със стар сървър за ресурси) |
| m7 RFC 9207 `iss` | [Сигурност](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; корпоративни тестове | Тествано |
| m8 DCR `application_type` | [Сигурност](../02-Security/README.md), [корпоративен транскрипт 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` тест на DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тествано |
| m9 Идентификационни данни, обвързани с издателя | [Сигурност](../02-Security/README.md) | `flow.test.ts`; корпоративни тестове с Python и TypeScript | Тествано |
| m10 JSON Schema 2020-12; всяка JSON стойност; без мрежа `$ref`; ограничена композиция | [Проектиране на инструменти](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); тестове на изходната схема 3.20 | Тествано |
| m11 Не `elicitation/complete`; режим URL за чувствителни входни данни | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Тествано |
| Разпределяне на грешките m12 | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` шлюз, `-32021` Задачи, `-32022` 3.17 | Тествано; преподава се „никога не извеждайте `-32002` или `-32042`“ |
| D1 Начални корени, семплиране, регистриране на протокола | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Тествани замени: изрично отказване на обработчик в `test_advanced.py`; за всяка заявка `logLevel` в [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тествани замени; преподава се датата на допустимост 2027-07-28, а не обещание за премахване |
| D2 Стар HTTP+SSE | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Наследен обикновен `404` в `05-AdvancedTopics/tests/conftest.py` | Тествано |
| D3 Семплиране `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Няма | Преподава се: няма текущ пример, който изпраща Sampling |
| D4 DCR само за съвместимост | [Сигурност](../02-Security/README.md) | Тестът за резервен вариант на DCR е запазен | Тествано |
| PR 2710 числови граници | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма | Преподава се: корекция на генератор на схеми без повърхност по време на изпълнение |
| Жизнен цикъл на SEP-2596, процес на SEP-1850 | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Няма | Преподава се като процес, а не като RPC |
| Токени за опресняване SEP-2207 | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Отказан тест за токен за опресняване | Тествано |
| Натрупване на обхвати SEP-2350 | [Лабораторно упражнение за шлюз](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Тестове за повишаване на нивото на достъп | Тествано |
| Ред на метаданните на AS в SEP-2351 | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест на издател с път | Тествано |
| PR 2463 списъкът = оторизиран набор, може да е празен | [Ръководство от 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [лабораторно упражнение за кеширане](../04-PracticalImplementation/caching/README.md) | Смяна на извикващия в `test_caching.py` | Преподава се; проверяват се списъци за всеки извикващ, но не и празен оторизиран списък |
| Страниране: празен курсор, един обхват, трептене/забавяне при повторен опит | [Страниране](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Тествано |
| Отмяна и HTTP рамкиране | [Функции на протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` празен) | Тествано |
| SSE keep-alive, `X-Accel-Buffering: no` | [Функции на протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Тествано |
| Жизнен цикъл на stdio, изключване, уникалност на ID на заявки | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [в реално време](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | тестове за затваряне на stdin; тест за ID на заявка в [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Тествано |
| Без тайни във формуляри; Roots не налагат ограничения; completions са ограничени до 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Тестове за тайни във фреймове в `test_url_mode.py` | Формуляри тествани; ограничението до 100 се преподава (нито един учебен пример не реализира completion) |
| SEP-2484 е входен критерий за SEP | [README за съответствие](../.github/conformance/README.md) | Няма | Преподава се |
| Разширение: Apps (Стабилно) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Съществуващ проект на хост за Apps | Преподава се със сравнение с хост без UI |
| Разширение: EMA, Client Credentials (Стабилно) | [Избираема тема за предприятия](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тествано (локални издатели) |
| Разширение: Tasks (Бета) | [Лабораторно упражнение за Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` е ID на задачата; cancel не означава completion | Тествано |
| Разширение: Skills, Server Cards, Events (Бета) | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Тествано (избираема тема) |
| Разширение: Experimental | [Страница за сравнение](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Няма | Преподава се: фиксирайте ревизиите, само избираеми теми |

## Обобщение на промените

| Кратък раздел | Елемент | Какво е променено | Файлове | Тестове | Резултат |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Пропуск 1: частно кеширане | Клиент за кеш с два принципала; едно `listChanged` обезсилване; MRTR никога не се кешира | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Успешно |
| §1, §6.2 | Пропуск 2: слушане и възстановяване | Урок 3.19 с два заснети потока, повторно слушане и ключ на операция | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Успешно |
| §1, §6.3 | Пропуск 3: устойчиви Tasks | Лабораторно упражнение за Tasks на Python и C# (Пакет Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Успешно |
| §1, §6.5 | Пропуск 4: шлюз | `x-mcp-header` огледално копиране, удостоверена политика, повишаване на нивото и W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Успешно |
| §1, §6.7 | Пропуск 5: входен критерий за миграция | Урок 3.20 със замразени партньори на пет езика | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Успешно |
| §2 | Карти за миграция на SDK | Карти за TypeScript, Python, C#, Rust и Java; Go/справочна бележка за Ruby; бележки за нива и инструменти | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Комплекти тестове на урок 3.20 | Успешно |
| §2, §4 | C# 2.4.1 | Фиксираните версии бяха преместени от 2.4.0 след регресионни проверки; добавен е пакет Tasks | `.csproj` файлове в модулите 03–05 | Комплекти тестове на NuGet | Успешно |
| §3 | Редове в матрицата на пропуските | Всичките 36 реда вече са OK с бележки за остатъчните въпроси | Вижте [матрицата на пропуските](#updated-gap-matrix) | Както е посочено | Успешно |
| §4 | Проверка за готовност 3.18 | Проверката изчаква реален отговор; не е отслабено нито едно твърдение | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | изпълнение §10 | Успешно |
| §4 | Паритет на Java и Rust | Само Java Core 3.17/фикстури 3.18 и пренесената поддръжка на стари партньори в Java 3.20; Rust 3.17 с избора Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Комплекти тестове Maven и Cargo | Успешно |
| §4 | Уточнения за хоствани услуги | Страниците на Foundry посочват, че ревизията на хоствана крайна точка не е удостоверена | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Няма (проза) | Готово |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Старите навигационни етикети са премахнати, URL адресите са запазени; изреченията за жизнения цикъл са пренаписани | README файлове на уроците | Няма (проза) | Готово |
| §5 | Работа в реално време и странични процеси | „Попитай отново по-късно“, „кажи ми, когато се промени“, „кажи ми как върви“ — едно до друго, с по една следа за неуспех | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Успешно |
| §6.4 | Съгласие за режим URL | Режим формуляр срещу URL, точно местоназначение, съгласие, без предварително извличане, повторен опит за резултат | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Успешно |
| §6.6 | Discover не означава доверие | Регистър, Server Cards, `server/discover` и `tools/list` сравнени; локалните `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Успешно |
| §6.8 | Избираема тема за предприятия | Делегиране от потребител, M2M, EMA ID-JAG, три аудитории, резервен вариант | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Успешно |
| §6.9 | Две реплики | Отделни процеси, споделено хранилище, повторно използвана реплика, забавяне и следи | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Успешно; ACA НЕПОТВЪРДЕНО |
| §3 | Проектиране на инструменти | Структурирани резултати и безопасност на схемата | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Успешно |
| §3 | Бета разширения | Сравнение с обозначени етапи и една избираема тема Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Успешно |
| §3, §7 | Входен критерий за съответствие | Фиксирани комплекти тестове за клиент и сървър; отрицателни контроли; поточно предаване/идентичност/корекция на origin в каноничния сървър | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [шлюз](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 сценария за клиента, 37 сценария за сървъра с фикстури, и двете отрицателни контроли и регресионни тестове на шлюза | Фикстурата преминава без проблем; примерът в урока запазва 29 изрично обхванати базови проверки |
| §7 По-късно | Датирани отдалечени наблюдения | Заснет е отказан опит за откриване през юли и независимо избрана наследена връзка, договорила 2025-06-18; без идентификационни данни или извиквания на инструменти | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Пет `RemoteObservationTests` в комплекта от 25 теста за миграция; само локални партньори и запазени кадри | Успешно; не се твърди поддръжка на отдалечени системи през юли |
| §8 | Покритие | Всеки елемент от контролния списък е съпоставен | Вижте [покритието](#coverage-of-the-normative-checklist) | Както е посочено | Готово |
| §0.7 | Насоки за сътрудници | Обхват 00–12, датирана таблица на SDK, правило за заместване | [AGENTS.md](../AGENTS.md), [дневник на промените](../changelog.md) | Няма (проза) | Готово |
| §10 | Корекция на колекцията | Обикновен `pytest` в модул 05 изпълнява само комплекта тестове на модула | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 преминали | Успешно |

## Критерии за приключване на пътната карта

| Фаза | Критерий за приключване | Състояние |
| --- | --- | --- |
| Сега | Няма универсално твърдение за ръкостискане или първо извикване в учебния път | Изпълнено: уроците за Inspector и клиента са пренаписани; споделеният транскрипт изпраща `tools/list` първо |
| Сега | Тестът за кеша се проваля, ако ключовете преминават между принципали | Изпълнено: `test_caching.py` тестове за разделяне и смяна на извикващия |
| Сега | CI посочва точно upstream версията, ревизията и сценария; отрицателна фикстура кара задачата да се провали | Изпълнено: `conformance.yml` фиксира версията, ревизията и набора от изисквания; `broken_server.py` се проваля `sep-2575`. [Доказателства от GitHub Actions](#observed-github-actions) в посочената ревизия |
| Сега | Оценена е корекцията за .NET | Изпълнено: прегледана е версия 2.4.1 и са актуализирани фиксираните версии |
| Следващо | Заснети са два отделни потока | Изпълнено: записващо устройство за wire протокола за версия 3.19 |
| Следващо | Задача се запазва при рестартиране на клиент; задачите не се използват без изрично включване | Изпълнено: `test_tasks.py` |
| Следващо | Заглавката/съответствието на тялото и идентичността са проверени | Изпълнено: тестове на шлюза |
| Следващо | Нито един тест не се нуждае от идентификационни данни за продукционната среда | Използват се само локални издатели, loopback партньори и замразени данни |
| По-късно | Матрица на възможностите с доказателства или причина „НЕПОТВЪРДЕНО“ за всяка клетка | Изпълнено: [матрица на възможностите](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| По-късно | Датирани отдалечени наблюдения | Изпълнено за публичната крайна точка Learn: [датирани по UTC кадри и възпроизвеждане](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) разделят очакваната неподдържана юлска проба от каталог от 2025-06-18. Foundry и интерактивните хостове остават НЕПОТВЪРДЕНИ |
| По-късно | Повторна проверка на разширенията Beta и целта за март 2027 след публикуването | Отложено до появата на означена стабилна ревизия, както изисква заданието |

### Съгласуване на приемането на реализацията

Димовата проверка на сървъра във фазата „Сега“ не обхващаше цялата препоръка от §3. Последващата работа
предоставя SDK клиент, съобразен със сценариите, всичките 32 задължителни клиентски
сценария, отделна CI задача за клиента и запазени резултати. Ограниченията за съответствие
[ограниченията за съответствие](../.github/conformance/README.md#read-the-results-with-care)
все още разграничават покритието с пълен набор от фикстури от каноничната кошница за сървъри, както и
неподдържаните информационни сценарии от задължителните грешки.

Предишните отворени елементи по реализацията бяха съгласувани със съответните комити
и доказателствата от изпълнението. Проследяването на превода е изключено по искане на потребителя,
тъй като преводите се генерират автоматично.

## Отворени решения и стойности по подразбиране

Поддържащите трябва да потвърдят тези стойности по подразбиране.

1. **Задължителен тест за оперативна съвместимост:** Python плюс TypeScript. Каноничната
   цел за съответствие е сървърът на урок 3.17 за Python.
2. **Гарантирани разширения:** Приложения (Стабилни) и задачи (Бета). Всичко останало е
   по избор.
3. **Платено облачно внедряване:** незадължителна задача по избор, а не оценяван резултат.
4. **Няма гаранция за всяка клетка:** Ограниченията на Java за разширения, двете уговорки относно хостваните решения
   и липсващият Go модул са описани в матрицата на възможностите.
5. **Фиксирана версия за съответствие:** в заданието е посочена v0.1.16, която предхожда юлския
   набор от изисквания. Тестът фиксира версията `0.2.0-alpha.12` на `c37eec8` с
   `--requirements 2026-07-28`. Заменете я с първата стабилна версия, която
   включва юлския набор.

### Бележки за поддържащите

- TypeScript, C# и Rust `Auto` преминават обратно към `initialize` след stdio
  `-32010`. Лабораторните упражнения предотвратяват това понижаване; тази защита е практика, а не
  правило на спецификацията. Все още не е подаден проблем към upstream.
- В някои lockfile файлове се появява URL адресът на вътрешното npm прокси. `resolved` URL адреси.
- Примерите за Aspire и Foundry все още изтеглят по транзитивен път по-стари MCP пакети.
- `openai==3.61.0` (фиксирана версия от upstream Dependabot) не беше налична в
  огледалото на машината за компилация; инсталацията на CI за модул 05 не можа да бъде възпроизведена локално.
- markdownlint (правилата по подразбиране) не показват нови нарушения спрямо базовата
  фиксация, с изключение на дължината на реда (MD013, съществуващото базово състояние,) и едно нарушение MD034 в
  `08-BestPractices/tool-design/README.md`. Този самостоятелен имейл адрес е оставен умишлено:
  `test_lesson_readme_lists_every_fixture_request` проверява, че README
  съдържа дословно всяка заявка за фикстура.

## НЕПОТВЪРДЕНИ елементи

| Елемент | Причина |
| --- | --- |
| Локални изпълнения на Windows с Python 3.13.17 | Локално беше налична само версия 3.13.14; наблюдаваният работен поток за Linux е конфигуриран за 3.13.17 |
| Възстановявания от публичните npm и PyPI хранилища | Възстановяванията използваха вътрешно огледало |
| Информационни сценарии за клиентския тест | Седем нереализирани разширения/следпускови случая се запазват като неподдържани, а не се оценяват за юли. Задължителните сценарии се изпълняват |
| Inspector 2.17.0 | Изисква интерактивна сесия в браузър |
| Политика на APIM | Не е приложена; ще е необходим платен шлюз |
| Внедряване на ACA с две реплики | Незадължителна платена задача по избор |
| Реални Entra или Okta, браузърен поток SAML, PKCE | По замисъл се използват само локални издатели |
| Локални примери за Rust на Windows, изискващи компилатор за C | На локалната машина няма компилатор; задачите CI за примерите преминаха на Linux при посочената ревизия |
| Интеграция на хост с AI Toolkit за модул 10 | Офлайн задачата CI за примера премина; това не тества реалния хост AI Toolkit |
| Хоствани ревизии на Foundry и оперативна съвместимост с интерактивен хост | Датираното отдалечено наблюдение обхваща само публичната крайна точка Learn и SDK клиента за Python; не бяха използвани крайна точка на клиент, реални идентификационни данни, Inspector или VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` от реален партньор | Наборът от тестове използва директно SDK; нито един замразен партньор не изпраща тези грешки, затова транспортна заглушка ги покрива |
| Спецификацията на Tasks отвъд `ext-tasks@cc9aaac` | Разширението Beta може да се промени |
| Tasks за TypeScript или Rust; Rust 3.18; абонаменти, различни от Python | Извън задължителните заданието езици |

## Последваща работа по превода

Изключено по искане на потребителя: преводите се генерират автоматично.
Не са променяни преведени файлове или конфигурация за превод.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->