# Извештај о производним недостацима: извештај о имплементацији

Ова лекција обухвата [спецификацију MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Датум извештаја:** 2026-12-05.
**Документ:** „MCP за почетнике: шта тренутном курсу недостаје за продукциону употребу“,
проверено `063e064` у односу на стабилну ревизију 2026-07-28.
**Основа гране:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Обухват:** енглески извори у модулима 00–12, основни документи и CI. Ниједна датотека у
`translations/` или `translated_images/` није измењена.

> [!NOTE]
> Овај извештај замењује тврдње о отвореним недостацима у
> [инвентару миграције од 2026-07-28](mcp-2026-07-28-migration.md) тамо где се те две
> ставке не слажу. Тај инвентар је непромењен и чува се као датирана историја ревизије.

## Како читати резултате

**Недостајући пролаз за клијенте/и сервере је сада имплементиран.** Усклађивање плана
је 5. децембра утврдило да је првобитни пролаз тестирао само сервере. Накнадно ажурирање
додаје свих 32 обавезна узводна сценарија за клијенте и негативни сценарио за клијента, уз
сачуване доказе. Свих 36 редова матрице има статус OK према критеријумима/тестног окружења
наведеним у наставку, што није потврда спремности за продукцију. Пет канонских
грешака сервера је отклоњено; **29 је и даље изричито означено као не
имплементирано у оквиру лекције**.

- **Тестирано** значи да тест у репозиторијуму проверава понашање и да је прошао у
  доле наведеном окружењу.
- **Обрађено** значи да лекција објашњава правило, али ниједан пример курса нема
  извршиву површину за њега. Разлог је наведен.
- **НЕПРОВЕРЕНО** значи да провера није покренута и да је наведен разлог.
- Статус OK у матрици недостатака значи да је препоручена радња из извештаја
  спроведена и да је тестно окружење или тест прошао. То не потврђује сваку
  имплементацију у курсу.

## Окружење

| Алат | Коришћена верзија | Циљ репозиторијума |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (није доступан на машини за изградњу; НЕПРОВЕРЕНО на тачном закрпљеном издању) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Узводна усаглашеност | `@modelcontextprotocol/conformance@0.2.0-alpha.12` на `c37eec8` | Погледајте [фиксну верзију за усаглашеност](#open-decisions-and-defaults) |

Сва локална покретања била су на Windows 11. Пакети су преузимани преко интерног огледала, па
преузимање из јавног npm-а или PyPI-ја НИЈЕ ПРОВЕРЕНО.

Горе наведено локално окружење разликује се од
[забележених покретања GitHub Actions-а](#observed-github-actions).
[Датирана удаљена запажања](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
користила су исти Python клијент, без акредитива или позива алата.

## Репродукција одељка 10

| Команда | Резултат |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 тестова је прошло, укључујући прихватање Origin-а localhost/127.0.0.1 и одбијање Origin-а из спољне мреже |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 тестова је прошло |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 је прошло |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 је прошло |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 је прошло |

Свих пет команди је поново покренуто 5. децембра, након измена удаљених запажања.
Након измене за loopback-Origin, поново су покренути тестови протокола 3.17 и оба узводна
покретања сервера: сервер лекције има 29 познатих, 0 неочекиваних и 0 застарелих
провера основне линије, а референтно тестно окружење пролази свих 37 обавезних сценарија
без основне линије. Проширени миграциони скуп тестова засебно је прошао **25 тестова,
21 поттест**; његових пет тестова за запажања користи само loopback или замрзнуте оквире.

Провера спремности HTTP-а 3.18 више не истиче током првог, хладног покретања. Исправка
је у [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ниједна тврдња није ублажена.

### Примери CI-ја и језички скупови тестова

Покретач примера је [`samples_ci.py`](../../../.github/scripts/samples_ci.py), покреће га
са [`samples.json`](../../../.github/samples.json). Његови сопствени јединични тестови су прошли (55 је прошло,
укључујући избор офлајн миграционог скупа тестова када се промени удаљени снимак).
Ово су резултати по скупу тестова, а не стопа пролазности целог курса.

| Екосистем | Резултат | Није покренуто и разлог |
| --- | --- | --- |
| npm (TypeScript) | Прошло | Нема |
| pip (Python) | Прошло | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` НЕПРОВЕРЕНО (потребан је хост AI Toolkit-а). Команда скупа тестова модула 05 пролази (33 је прошло), али инсталација у CI-ју НИЈЕ ПРОВЕРЕНА јер огледало касни за `openai==3.61.0`, фиксном верзијом узводног Dependabot-а |
| NuGet (.NET) | Прошло | Нема |
| Maven (Java) | Прошло | Нема |
| Cargo (Rust) | Прошло | `03-llm-client` а `06-http-streaming` HTTP серверу је потребан C компајлер за `ring`/`aws-lc-sys`; НЕПРОВЕРЕНО на овој машини |
| Узводна усаглашеност | Накнадна локална покретања: пролазе 32 обавезна сценарија за клијенте (402 провере); пролази 37 обавезних сценарија за тестни сервер; обе негативне контроле падају тачно како се очекује; канонски сервер има 29 познатих, 0 неочекиваних и 0 застарелих грешака | Ранији GitHub Actions на `def2bac38` обухватио је само сервере и 34 канонске грешке; не потврђује накнадни рад |

Голо `pytest` у `05-AdvancedTopics` коришћено је за прикупљање фасцикли лабораторијских вежби
рекурзивно, где се називи `client.py` и `server.py` подударају.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) сада га ограничава
на скуп тестова модула, у складу са командом CI-ја. Лабораторијске вежбе задржавају сопствене
`unittest` команде.

### Забележени GitHub Actions

Покретање [усаглашености](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
успешно је завршено **2026-12-05 у 01:58:02 UTC** за
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Његови евиденциони записи показују:

- Канонски сервер: 34 познате грешке евидентиране у основној линији, 0 неочекиваних, 0 застарелих.
- Тестни сервер: нема неуспелих обавезних провера.
- Негативно тестно окружење: излаз 1 за тачно три очекиване провере верзије.

Покретање [CI-ја примера](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
за исту ревизију успешно је завршено **2026-12-05 у 02:08:12 UTC**:
свих **58 послова** је успело (избор и 57 послова примера). Ово обухвата
TypeScript тестове аутентификације, управљачке програме за протокол, Python/.NET уговоре и Java/Rust скупове тестова.
Ток рада је покренут на `ubuntu-24.04`; пет језичких послова лекције 3.20, укључујући
нове офлајн тестове за удаљена запажања, прошло је. Ово су резултати послова
тока рада, а не стопа пролазности тестова целог курса.

Ова покретања замењују раније доказе на `da9ffd081`, укључујући некадашњу напомену у извештају о
провери на Linux-у на чекању. Она потврђују само наведену ревизију;
ни посао у реду чекања ни пролазност раније ревизије не потврђују новије урезивање.

### Накнадна провера усаглашености, 5. децембар

Нови пролаз за [клијенте](../.github/conformance/README.md#sdk-client-and-negative-client)
нема основну линију неуспеха. Свих 32 обавезна сценарија пролазе, укључујући
негативне случајеве издаваоца, подизање нивоа опсега, метаподатке, пресликавање заглавља и MRTR.
Седам додатних информативних сценарија изричито није подржано овим
управљачким програмом; њихови узводни неуспеси су одвојено сачувани.

Клијент са недостајућим метаподацима пада само на
`request-metadata:sep-2575-client-populates-meta`. Седам тестова покретача покрива
недостајуће резултате, неочекиване пролазе и погрешне неуспехе. Два теста са стварним мрежним пролазом
покривају исправљени ток претплате и метаподатке идентитета. Свих пет команди §10
задржавају забележене бројеве успешних тестова након измена.

Канонска основна линија смањила се са 34 на 29 након исправке баферисаних одговора на listen
и додавања метаподатака верзије реплике, као и дозвољавања Origin-а само са loopback адресе
у језичким портовима HTTP-а 3.17.
Свака преостала ставка је означена као `not implemented in lesson scope`;
пример корпе са два алата не излаже те могућности узводног тестног окружења.
Засебно, комплетно референтно тестно окружење пролази свих 37 обавезних сценарија за сервер
без основне линије. Тај резултат не потврђује пример из лекције.

Закачени `json-schema-ref-no-deref` мок клијента захтева изричито
изабран старији животни циклус. Његов пролаз доказује безбедно `$ref` руковање, а не подршку за јулски протокол на жици
. Управљачки програм бележи тај изузетак заједно са осталим доказима о протоколу.

## Ажурирана матрица недостатака

Сваки ред задржава формулацију области из извештаја. Бројеви редова у извештају односе се
на ревидирано урезивање.

| Област спецификације | Раније | Сада | Докази | Преостало или блокатор |
| --- | --- | --- | --- | --- |
| Савремени омотач захтева и грешке верзије | OK | OK | Анотирани омотач у [првом серверу](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) провера `-32022` са `supported`/`requested` | Нема |
| Да ли клијент мора прво да открије сервер? | НЕТАЧНО | OK | [Инспектор](../03-GettingStarted/13-mcp-inspector/README.md) сада каже „овај клијент прво открива сервер“ и приказује два исправна почетна захтева; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) шаље `tools/list` као први савремени захтев у пет језика | Нема |
| Поља идентитета наспрам аутентификације | НЕДОСЛЕДНО | OK | [Безбедност](../02-Security/README.md) и [Основни појмови](../01-CoreConcepts/README.md) слажу се: идентитет је SHOULD и конвенција примера. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Нема |
| Компатибилност са stdio-ом и резервни механизам | ПОВРШНО | OK | Замрзнути клијенти у [лекцији 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 тестова, укључујући заштитне мере за удаљена запажања) плус TypeScript, C#, Rust и Java портови. Грешке дозвола третирају се одвојено од резервног механизма | Удаљена запажања не потврђују подршку хостованог јулског издања |
| Без сесија; идентификатори које издаје сервер | OK | OK | Формулација „улазница за захтев“ у [3.17](../03-GettingStarted/17-stateless-core/README.md); одбијање идентификатора позиваоца A за позиваоца B у [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Нема |
| Обавезна HTTP заглавља и застарели GET | OK | OK | Негативни случајеви заглавља поново су употребљени у [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), укључујући `test_tools_list_without_mcp_name_passes` | Нема |
| Пресликавање прилагођених параметара и смернице мрежног пролаза | ПОВРШНО | OK | [Лабораторијска вежба са мрежним пролазом](../05-AdvancedTopics/mcp-gateway-policy/README.md): анотирани, без тајних података `region`, важеће/неважеће анотације, неподударање тела; Python (44 теста) и [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Опционална APIM смерница није примењена на мрежном пролазу уживо (НЕПРОВЕРЕНО; нема плаћених ресурса) |
| Одбачен SSE одговор, поновни покушаји | ПОВРШНО | OK | Тестови одбачених одговора мрежног пролаза (нови ID захтева не понавља уписивање); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [трагови у реалном времену](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Трагови у реалном времену користе транспортне слојеве у меморији |
| Претплате наспрам обавештења о захтевима | ПОВРШНО | OK | [Лекција 3.19](../03-GettingStarted/19-subscriptions/README.md): потврда пријема, филтер, ID претплате, прекид и поновно слушање, `test_graceful_close_then_relisten_and_refetch`; [снимач протокола](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | само Python |
| Поља кеша и стабилан редослед алата | OK | OK | провере 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Нема |
| Приватни кеш, пагинација, економика кеширања упита | ПОВРШНО | OK | [Лабораторијска вежба о кеширању](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: хладни/топли/истекли бројачи, различити курсори, промена позиваоца, једна `listChanged` инвалидација, MRTR се никада не кешира, стабилност префикса упита мери се засебно); [TypeScript порт](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Стабилност префикса упита мери се у бајтовима, а не погоцима у кеш провајдера |
| Грешке ресурса и резервисаног опсега | У РЕДУ | У РЕДУ | Брзи преглед грешака у [водичу од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) обухвата `-32021`, стари сервер `-32002` и резервисани опсег | Нема |
| Уклоњене методе и застарело евидентирање | У РЕДУ | У РЕДУ | Напомена о нивоу евидентирања на референтној картици; `ping` и `logging/setLevel` враћају се `404` са `-32601` у [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Нема |
| Пренос трагова преко MCP везе | ПОВРШНО | У РЕДУ | W3C `traceparent`/`tracestate`/`baggage` тврдње у тестовима гејтвеја; корелисани трагови кроз два процеса у [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Не покреће се позадински систем за извоз |
| MRTR и `resultType` | У РЕДУ | У РЕДУ | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) одбацује непознату вредност и ограничава „одсутно значи потпуно“ на раније равноправне учеснике | Нема |
| Елицитација у URL режиму | ПОВРШНО | У РЕДУ | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): тачно одредиште, сагласност, без претходног учитавања, без тајни у оквирима, поновни покушај ради добијања исхода, без `elicitation/complete`; паритет са Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Не покреће се прегледач; одредиште је повратна фикстура |
| Основни директоријуми/Узорковање као концепти компатибилности | У РЕДУ | У РЕДУ | [3.14](../03-GettingStarted/14-sampling/README.md) задржава свој URL и преусмерење; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) прво наводи експлицитне аргументе; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) гласи „Позови модел директно“ | Нема |
| Опште договарање о проширењима | ПОВРШНО | У РЕДУ | Исти захтев са проширењем и без њега у [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) и [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); резервни поступак за неподршку EMA | Нема |
| Политика објављивања проширења | ЗАСТАРЕЛО | У РЕДУ | Експериментално, бета и стабилно, као и подршка за пакет, протокол и домаћин, у [водичу од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Нема |
| Асинхрони задаци | ПОВРШНО | У РЕДУ | [лабораторија за Tasks](../05-AdvancedTopics/mcp-tasks/README.md): укључивање уз сагласност, непосредно извршавање наспрам задатка, поновно покретање, испитивање са насумичним одступањем, `tasks/update`, коначни резултат, намера отказивања, погрешан позивалац; Python (21 тест) и C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Спецификација Tasks-а је фиксирана на `ext-tasks@cc9aaac`; нема лабораторије за Tasks у TypeScript-у или Rust-у |
| MCP апликације | У РЕДУ | У РЕДУ | Поређење домаћина без корисничког интерфејса у [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Нема |
| Управљана аутентификација за предузећа и M2M проширење | НЕДОСТАЈЕ | У РЕДУ | [Изборни садржај за предузећа](../05-AdvancedTopics/mcp-enterprise-auth/README.md): седам HTTP транскрипата, Python (33 теста) и TypeScript (13); три различите публике, одбацивање погрешне публике и резервни поступак за неподршку | Само локални издаваоци: стварни Entra и Okta, SAML тврдње и `server/discover` фикстуре НИСУ ПОТВРЂЕНИ |
| Вештине, картице сервера, догађаји | НЕДОСТАЈЕ | У РЕДУ | [Страница за поређење](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) са фазом и датумом; један ограничени изборни садржај у [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 тестова); провере картица и вештина у [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Вештине се тестирају само на страни домаћина |
| OAuth, метаподаци ресурса, CIMD/DCR | У РЕДУ | У РЕДУ | Редослед регистрације наведен у [Безбедност](../02-Security/README.md); тест резервног поступка за DCR је задржан | Нема |
| Провере забуне RFC 9207 | У РЕДУ | У РЕДУ | Лекција упућује на `flow.test.ts` случај и именује три издаваоца | Нема |
| Обими и појачана аутентификација | ПОВРШНО | У РЕДУ | Унија обима, ограничени поновни покушаји, одбијање задржава постојећи приступ: тестови појачане аутентификације на гејтвеју | Нема PKCE тока у прегледачу (НИЈЕ ПОТВРЂЕНО) |
| Токени за освежавање и откривање издаваоца засновано на путањи | ПОВРШНО | У РЕДУ | Редослед откривања издаваоца са путањом и одбијени токен за освежавање у тестовима за предузећа; ниједно не проширује приступ | Нема |
| Прослеђивање токена, злоупотреба посредника, SSRF, крађа ручке | У РЕДУ | У РЕДУ | „Отмица ручке стања“ за савремене крајње тачке у [Безбедност](../02-Security/README.md) | Нема |
| Тровање алата, уметнути излаз алата, ланац снабдевања | ПОВРШНО | У РЕДУ | Офлајн провера у [откривање-наспрам-поверења](../06-CommunityContributions/discover-vs-trust/README.md): промењени опис захтева ново одобрење, излаз остаје податак; провере дизајна алата | Нема |
| Регистар/откривање/објављивање | ПОВРШНО | У РЕДУ | Локално `server.json` проверено према фиксираној шеми; идентитет пакета и простор имена усаглашени; нема јавног подношења | Нема |
| Инспектор, уговори и регресионо тестирање | ПОВРШНО | У РЕДУ | [`conformance.yml`](../../../.github/workflows/conformance.yml) сада обухвата 32 обавезна сценарија клијената SDK-а и 37 обавезних сценарија сервера фикстуре, сачуване записе протокола и негативне контроле са тачним грешкама за обе улоге; [резултати накнадне провере](#conformance-follow-up-december-5) | Канонски сервер задржава 29 провера означених као `not implemented in lesson scope`; чист резултат фикстуре не потврђује његову исправност. Један узводни клијентски мок је изричито застарео; седам информативних сценарија није подржано овим драјвером. Inspector 2.17.0 остаје НЕПОТВРЂЕН |
| Хоризонтално скалирање, серверлес и трошкови/кашњење | ПОВРШНО | У РЕДУ | [Лабораторија са две реплике](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): засебни процеси, дељено складиште, поново покренута реплика, кашњење и корелисани трагови (7 тестова) | Примена на ACA је изборни садржај, није покренута (НЕПОТВРЂЕНО; плаћено) |
| Дизајн алата и структурисани резултати | ПОВРШНО | У РЕДУ | [Дизајн алата](../08-BestPractices/tool-design/README.md) (37 тестова): излази низа и скалара, грешка шеме, ограничено састављање, само локално `$ref` | Избор алата модела користи детерминистички заглавак, а не активни модел |
| Празан курсор пагинације | У РЕДУ | У РЕДУ | Празни и изостављени курсори тестирани су одвојено у [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Нема |
| Миграција између језика | НЕДОСЛЕДНО | У РЕДУ | Један [дељени протоколски транскрипт](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [картице](../../../03-GettingStarted/20-migrate-legacy-peer/cards) за сваки језик; [матрица могућности](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) са [датираним снимцима Learn-а](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) и очекиваном непоџаном савременом пробом | Go и Ruby су само референтне белешке; хостоване ревизије Foundry-ја остају НЕПОТВРЂЕНЕ |
| Смернице за сараднике и актуелност доказа | ЗАСТАРЕЛО | У РЕДУ | [AGENTS.md](../AGENTS.md) користи 00–12, ред C# 2.4.1 и експлицитно правило замене | Нема |

## Покривеност нормативне контролне листе

| Ставка контролне листе | Лекција | Тест | Резултат |
| --- | --- | --- | --- |
| M1 Нема сесија; ручке нису овлашћење | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Безбедност](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (позивалац B је одбијен за ручку позиваоца A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тестирано |
| M2 Нема initialize; по захтеву `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [први сервер](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Тестирано |
| M3 `server/discover`; правила пробе преко stdio-а | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) и портови | Тестирано |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тестирано (Python) |
| M5 Нема `ping`/`logging/setLevel`; по захтеву `logLevel` | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тестирано |
| M6 Задаци уз укључивање; добијање/ажурирање/отказивање | [лабораторија за Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Тестирано |
| M7 MRTR `input_required`, свеж ID, непрозирно ограничено стање | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Тестирано |
| M8 `resultType`; непознато се одбија; одсутно само за старије равноправне учеснике | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Тестирано |
| M9 Нема наставка SSE-а; нови ID; безбедност поновног приказа на нивоу апликације | [Лабораторија за гејтвеј](../05-AdvancedTopics/mcp-gateway-policy/README.md), [пратећи процеси](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Тестирано |
| m1 Договарање о проширењима | [лабораторија за Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [изборни бета садржај](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Тестирано |
| m2 W3C кључеви трагова у `_meta` | [Лабораторија за гејтвеј](../05-AdvancedTopics/mcp-gateway-policy/README.md), [две реплике](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Тестирано |
| m3 Детерминистички `tools/list` редослед | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Тестирано |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; нису акредитиви | [Лабораторија за гејтвеј](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Тестирано |
| m5 `ttlMs`/`cacheScope`; приватни кешеви; TTL није испитивање | [Лабораторија за кеширање](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Тестирано |
| m6 Недостајући ресурс `-32602`; прихвати старо `-32002` | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` тестирано; прихватање `-32002` се обрађује у настави (нема фикстуре старог сервера ресурса) |
| m7 RFC 9207 `iss` | [Безбедност](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; тестови за предузећа | Тестирано |
| m8 DCR `application_type` | [Безбедност](../02-Security/README.md), [транскрипт за предузећа 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR тест; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тестирано |
| m9 Акредитиви су повезани са кључем издаваоца | [Безбедност](../02-Security/README.md) | `flow.test.ts`; тестови за предузећа у Python-у и TypeScript-у | Тестирано |
| m10 JSON Schema 2020-12; било која JSON вредност; без мреже `$ref`; ограничена композиција | [Дизајн алата](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); тестови излазне шеме 3.20 | Тестирано |
| m11 Не `elicitation/complete`; режим URL-а за осетљив унос | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Тестирано |
| m12 Расподела грешака | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Тестирано; учи се „никада не шаљи `-32002` ни `-32042`“ |
| D1 Корени, узорковање и евидентирање протокола | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Тестиране замене: изричито одбијање руковаоца у `test_advanced.py`; по захтеву `logLevel` у [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Тестиране замене; датум подобности 2027-07-28 се подучава, али се не обећава уклањање |
| D2 Стари HTTP+SSE | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Наслеђени голи `404` у `05-AdvancedTopics/tests/conftest.py` | Тестирано |
| D3 Узорковање `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ништа | Учи се: тренутни пример не шаље Sampling |
| D4 Само ради компатибилности са DCR-ом | [Безбедност](../02-Security/README.md) | Тест резервног механизма DCR је задржан | Тестирано |
| PR 2710 нумеричка ограничења | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ништа | Учи се: исправка генератора шема без утицаја на време извршавања |
| Животни циклус SEP-2596, процес SEP-1850 | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ништа | Представљено као процес, а не као RPC позиви |
| Токени за освежавање SEP-2207 | [Изборни садржај за Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Одбијени тест токена за освежавање | Тестирано |
| Акумулација опсега SEP-2350 | [Практикум за gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Тестови појачане аутентификације | Тестирано |
| Редослед метаподатака AS у SEP-2351 | [Изборни садржај за Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Тест издаваоца са путањом | Тестирано |
| PR 2463 листа = овлашћени скуп, може бити празна | [водич од 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [практикум за кеширање](../04-PracticalImplementation/caching/README.md) | Промена позиваоца у `test_caching.py` | Подучава се; испробавају се листе за сваког позиваоца, али не и празна овлашћена листа |
| Пагинација: празан курсор, један опсег, случајно одступање/поновно чекање | [Пагинација](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Тестирано |
| Отказивање и HTTP кадрирање | [Функције протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` празно) | Тестирано |
| SSE одржавање везе, `X-Accel-Buffering: no` | [Функције протокола](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Тестирано |
| животни циклус stdio-а, гашење, јединственост ID-ова захтева | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [у реалном времену](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | тестови затварања stdin-а; тест ID-а захтева у [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Тестирано |
| Нема тајни у обрасцима; корени не намећу ограничења; довршавања су ограничена на 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Тестови тајни у оквиру у `test_url_mode.py` | Обрасци су тестирани; ограничење од 100 се подучава (ниједан пример курса не примењује довршавање) |
| SEP-2484 је SEP услов | [README за усклађеност](../.github/conformance/README.md) | Ништа | Подучава се |
| Проширење: Apps (Стабилно) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Постојећи пројекат хоста за Apps | Подучава се поређењем са хостом без корисничког интерфејса |
| Проширење: EMA, Client Credentials (Стабилно) | [Изборни садржај за Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Тестирано (локални издаваоци) |
| Проширење: Tasks (Бета) | [Практикум за Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` је ID задатка; отказивање не значи довршавање | Тестирано |
| Проширење: Skills, Server Cards, Events (Бета) | [Страница за поређење](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Тестирано (изборни садржај) |
| Експериментална проширења | [Страница за поређење](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ништа | Подучава се: фиксирајте ревизије, само изборни садржај |

## Сажетак измена

| Кратак одељак | Ставка | Шта је промењено | Датотеке | Тестови | Резултат |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Недостатак 1: приватно кеширање | Клијент кеша са два принципала; једно `listChanged` поништавање кеша; MRTR се никада не кешира | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Успешно |
| §1, §6.2 | Недостатак 2: слушање и опоравак | Лекција 3.19 са два снимљена тока, поновним слушањем и кључем операције | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Успешно |
| §1, §6.3 | Недостатак 3: трајни Tasks | Практикум за Tasks у Python-у и C-у# (пакет Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Успешно |
| §1, §6.5 | Недостатак 4: gateway | `x-mcp-header` пресликавање, потврђена политика, појачана аутентификација и W3C траг | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Успешно |
| §1, §6.7 | Недостатак 5: миграциони услов | Лекција 3.20 са замрзнутим равноправним учесницима на пет језика | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Успешно |
| §2 | Картице за миграцију SDK-ова | картице за TypeScript, Python, C#, Rust и Java; Go/референтна белешка за Ruby; белешке о нивоима и алатима | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | пакети тестова лекције 3.20 | Успешно |
| §2, §4 | C# 2.4.1 | Закачене верзије су померене са 2.4.0 након регресионих покретања; додат је пакет Tasks | `.csproj` датотеке у модулима 03–05 | пакети тестова за NuGet | Успешно |
| §3 | Редови матрице недостатака | Свих 36 редова је сада означено као OK, уз напомене о преосталим питањима | Погледајте [матрицу недостатака](#updated-gap-matrix) | Како је наведено | Успешно |
| §4 | Провера спремности за 3.18 | Провера чека стварни одговор; ниједна тврдња није ублажена | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | покретање §10 | Успешно |
| §4 | Уједначеност Java и Rust-а | Java 3.17 само са језгром/фикстуре 3.18 и Java порт 3.20 за стари равноправни учесник; Rust 3.17 са избором Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | пакети тестова за Maven и Cargo | Успешно |
| §4 | Напомене о хостованој услузи | Странице Foundry наводе да ревизија хостоване крајње тачке није потврђена | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ништа (проза) | Завршено |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Застареле ознаке навигације су повучене, URL-ови су задржани; реченице о животном циклусу су преписане | README датотеке лекција | Ништа (проза) | Завршено |
| §5 | Реално време и помоћни процеси | „Питај поново касније“, „обавести ме кад се промени“, „реци ми како напредује“ упоредо, по један траг грешке за сваки случај | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Успешно |
| §6.4 | Сагласност за режим URL-а | Режим обрасца у односу на режим URL-а, тачно одредиште, сагласност, без претходног преузимања, поновни покушај ради исхода | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Успешно |
| §6.6 | Discover није поверење | Регистар, Server Cards, `server/discover` и `tools/list` упоређени; локални `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Успешно |
| §6.8 | Изборни садржај за Enterprise | Делегирање корисника, M2M, EMA ID-JAG, три публике, резервна опција | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Успешно |
| §6.9 | Две реплике | Одвојени процеси, дељено складиште, рециклирана реплика, кашњење и трагови | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Успешно; ACA НЕПОТВРЂЕН |
| §3 | Дизајн алата | Структурирани резултати и безбедност шеме | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Успешно |
| §3 | Бета проширења | Поређење са ознакама фазе и један изборни садржај за Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Успешно |
| §3, §7 | Услов усклађености | Закачени пакети тестова клијента и сервера; негативне контроле; стримовање/идентитета/поправка порекла у канонском серверу | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 сценарија клијента, 37 сценарија фикстурног сервера, обе негативне контроле и регресиони тестови за gateway | Фикстура пролази без проблема; пример лекције задржава 29 изричито ограничених основних провера |
| §7 Касније | Датирана удаљена запажања | Забележена је одбијена јулска сонда за откривање и независно изабрана наслеђена веза која је успоставила преговоре на верзији 2025-06-18; без акредитива и позива алата | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Пет `RemoteObservationTests` у пакету за миграцију са 25 тестова; само локални равноправни учесници и сачувани оквири | Успешно; нема тврдње о подршци удаљеној јулској верзији |
| §8 | Покривеност | Свака ставка контролне листе је мапирана | Погледајте [покривеност](#coverage-of-the-normative-checklist) | Како је наведено | Завршено |
| §0.7 | Упутства за сараднике | обухват 00–12, датирана табела SDK-ова, правило замене | [AGENTS.md](../AGENTS.md), [дневник измена](../changelog.md) | Ништа (проза) | Завршено |
| §10 | Исправка збирке | Голи `pytest` у модулу 05 покреће само пакет тестова модула | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 успешно | Успешно |

## Критеријуми завршетка у плану развоја

| Фаза | Критеријум завршетка | Статус |
| --- | --- | --- |
| Сада | Нема универзалне тврдње о руковању или првом позиву у путањи ученика | Испуњено: лекције Inspector и клијента су преписане; дељени транскрипт шаље `tools/list` прво |
| Сада | Тест кеша не пролази ако се кључеви деле између принципала | Испуњено: `test_caching.py` тестови партиционисања и промене позиваоца |
| Сада | CI наводи тачну верзију узводне компоненте, ревизију и сценарио; негативна фикстура доводи до пада посла | Испуњено: `conformance.yml` закачи верзију, ревизију и скуп захтева; `broken_server.py` не успева `sep-2575`. [Докази из GitHub Actions-а](#observed-github-actions) на наведеној ревизији |
| Сада | Процена .NET закрпе | Испуњено: верзија 2.4.1 је прегледана, а верзије зависности су ажуриране |
| Следеће | Забележена су два одвојена тока | Испуњено: снимач протокола 3.19 |
| Следеће | Задатак преживљава поновно покретање клијента; Tasks се не користе без изричитог укључивања | Испуњено: `test_tasks.py` |
| Следеће | Заглавље/проверавани су доследност тела и идентитет | Испуњено: тестови мрежног пролаза |
| Следеће | Ниједном тесту нису потребни акредитиви за продукционо окружење | Испуњено: само локални издаваоци, повратне везе и замрзнути подаци |
| Касније | Матрица могућности са доказима или разлогом UNVERIFIED за сваку ћелију | Испуњено: [матрица могућности](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Касније | Датирана запажања са удаљених система | Испуњено за јавну Learn крајњу тачку: [Оквири са UTC датумима и репродукција](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) раздвајају очекивану неподржану јулску пробу од каталога од 2025-06-18. Foundry и интерактивни хостови и даље су UNVERIFIED |
| Касније | Поново проверити Beta проширења и циљ за март 2027. након објављивања | Одложено док не постоји означена стабилна ревизија, како се захтева у брифу |

### Усаглашавање критеријума за прихватање имплементације

Серверска провера рада у фази Сада није била целокупна препорука из §3. Накнадни рад
обезбеђује SDK клијент који узима у обзир сценарије, свих 32 обавезна клијентска
сценарија, засебан клијентски CI посао и сачуване резултате. Ограничења
[усаглашености](../.github/conformance/README.md#read-the-results-with-care)
и даље раздвајају покривеност потпуним фикстурама од канонског серверског скупа тестова, као и
неподржане информативне сценарије од обавезних неуспешних исхода.

Раније отворене ставке имплементације усаглашене су са одговарајућим комитовима
и доказима о извршавању. Праћење превода је изостављено на захтев корисника
јер се преводи аутоматски генеришу.

## Отворене одлуке и подразумеване поставке

Одржаваоци треба да потврде ове подразумеване поставке.

1. **Обавезни тест интероперабилности:** Python и TypeScript. Канонски
   циљ усаглашености је Python сервер из лекције 3.17.
2. **Гарантована проширења:** Apps (Стабилно) и Tasks (Бета). Све остало је
   изборно.
3. **Плаћено постављање у облак:** изборна могућност, а не оцењивани исход.
4. **Нема обећања за сваку ћелију:** Ограничења Java проширења, две напомене о хостованом окружењу
   и недостајући Go модул наведени су у матрици могућности.
5. **Фиксирана верзија усаглашености:** у брифу је наведена верзија v0.1.16, која претходи јулском
   скупу захтева. Тестна капија фиксира верзију `0.2.0-alpha.12` на `c37eec8` уз
   `--requirements 2026-07-28`. Замените је првим стабилним издањем које
   садржи јулски скуп.

### Напомене за одржаваоце

- TypeScript, C# и Rust `Auto` враћају се на `initialize` након stdio
  `-32010`. Лабораторијске вежбе спречавају то назадовање; ова заштита је пракса, а не
  правило спецификације. Још није пријављена ниједна узводна ставка.
- Интерни npm прокси се појављује у URL-овима `resolved` неких lockfile датотека.
- Aspire и Foundry примери и даље транзитивно преузимају старије MCP пакете.
- `openai==3.61.0` (узводна Dependabot фиксирана верзија) није била доступна на
  зрцалу машине за изградњу; CI инсталацију модула 05 није било могуће локално поновити.
- markdownlint (подразумевана правила) не показују нова кршења правила у поређењу са основним
  комитом, осим дужине реда (MD013, која је већ била позната,) и једног MD034 у
  `08-BestPractices/tool-design/README.md`. Та адреса е-поште без ознака је намерно остављена:
  `test_lesson_readme_lists_every_fixture_request` проверава се да ли README
  садржи дословно сваки захтев за фикстуру.

## НЕПОТВРЂЕНЕ ставке

| Ставка | Разлог |
| --- | --- |
| Локална Windows покретања на Python 3.13.17 | Локално је била доступна само верзија 3.13.14; уочени Linux ток рада је подешен за 3.13.17 |
| Јавна преузимања npm и PyPI пакета | Преузимања су користила интерно зрцало |
| Информативни сценарији клијентске капије | Седам неимплементираних проширења/пост-релизних случајева задржано је као неподржано и не оцењује се за јул. Обавезни сценарији се тестирају |
| Inspector 2.17.0 | Захтева интерактивну сесију прегледача |
| APIM смерница | Није примењена; био би потребан плаћени мрежни пролаз |
| ACA постављање са две реплике | Изборна плаћена могућност |
| Стварни Entra или Okta, SAML, PKCE ток прегледача | Само локални издаваоци, намерно |
| Локални Windows Rust примери за које је потребан C компајлер | На локалној машини нема компајлера; њихови примери CI послова успешно су прошли на Linux-у у наведеној ревизији |
| Интеграција хоста AI Toolkit-а у модулу 10 | Његов офлајн пример CI посла је успешно прошао; то не тестира стварни хост AI Toolkit-а |
| Хостоване Foundry ревизије и интероперабилност са интерактивним хостом | Датирано удаљено запажање обухвата само јавну Learn крајњу тачку и Python SDK клијент; није коришћена крајња тачка закупца, стварни акредитив, Inspector нити VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` од стварног вршњака | Скуп тестова користи SDK непосредно; ниједан замрзнути вршњак не шаље те грешке, па их покрива транспортни стуб |
| Спецификација Tasks изван `ext-tasks@cc9aaac` | Бета проширење се може променити |
| TypeScript или Rust Tasks; Rust 3.18; претплате које нису за Python | Изван обавезних језика из брифа |

## Накнадни рад на преводу

Изостављено на захтев корисника: преводи се аутоматски генеришу.
Није мењана ниједна преведена датотека нити конфигурација превода.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->