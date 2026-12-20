# Вишекружни унос корисника

Ова лекција је намењена [спецификацији MCP-а 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Затражите од корисника да изабере стил белешке без задржавања првобитног захтева за алат
отвореним. Сервер враћа `input_required`; клијент добија одлуку и
поново шаље нови захтев са свежим ID-ом. Алат само приказује преглед текста: не позива
модел, не чува датотеку и не обавља стварну радњу.

## Циљеви учења

- Огласите подршку за прикупљање података у обрасцу у могућностима клијента уз сваки захтев.
- Препознајте `input_required`, `inputRequests`, и заштићено `requestState`.
- Вратите непромењено стање уз `inputResponses` и нови JSON-RPC ID.
- Обрадите прихватање, одбијање, отказивање, неважеће одговоре и истекло стање.
- Повежите наставак са позиваоцем и аргументима, без тврдње да се спречава
  поновно пуштање или да се унос корисника сматра овлашћењем.
- Одбаците вредност `resultType` коју ваш клијент не препознаје, уместо да је сматрате
  завршеном.
- Прикупите тајну помоћу прикупљања података у URL режиму: прикажите тачно одредиште, затражите
  сагласност, никада унапред не преузимајте садржај и поново пошаљите првобитни захтев да бисте добили исход.

## Предуслови

Завршите [лекцију о клијенту](../02-client/README.md) и
[захтеве без стања](../17-stateless-core/README.md). Изаберите имплементацију:

| Језик | Окружење за извршавање | Фиксирана верзија SDK-а | Упутства |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [решење за Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Модуларни пакети 2.4.0; Node адаптер 2.1.2 | [решење за TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` и интеграција за ASP.NET Core 2.4.1 | [решење за# C](solution/dotnet/README.md) |

Нису потребни ресурси у облаку нити акредитиви за модел. Ово су циљне
верзије у репозиторијуму, а не најстарија издања која имају подршку; погледајте
[табелу минимално подржаних верзија](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java има само клијент за URL режим; погледајте
[вежбу за усклађивање функционалности (за Java)](#parity-exercise-java). Rust овде није имплементиран;
његово одсуство не значи да SDK нема ту могућност.

## Покрените размену и посматрајте је

Пратите README за свој језик. Клијент подразумевано покреће прави STDIO сервер.
За HTTP покрените сервер командом `--http`, а затим проследите
`--url http://127.0.0.1:8018/mcp` клијенту.

| Фаза | Стварно понашање |
| --- | --- |
| Пре уноса | Клијент позива `preview_note` са `topic: "MCP"` метаподацима могућности за прикупљање података у обрасцу. |
| Потребан је унос | Сервер завршава тај захтев са `resultType: "input_required"`, захтевом за `style` унос чији је метод `elicitation/create`, и заштићеним стањем за наставак. |
| Одлука корисника | Клијент пита за `brief`, `detailed`, `decline`, или `cancel`. Непрепознат унос не значи одобрење. Сервер не шаље захтев клијенту. |
| Поновни покушај | Клијент позива исти алат са истим аргументима, свежим JSON-RPC ID-ом, тачно истим `requestState`, и `inputResponses.style`. Сви обавезни метаподаци се шаљу поново. |
| Завршетак | Сервер проверава стање и одговор, а затим враћа `resultType: "complete"`. Прихватање `brief` даје `brief note about MCP`; одбијање/и отказивање дају резултат са грешком и без белешке. |

Примери за Python и TypeScript изричито приказују оба позива. C# користи обрађивач прикупљања података свог SDK-а
и аутоматски поновни покушај; тестови на протоколском нивоу проверавају нови ID,
непромењено стање, аргументе и одговор са уносом уместо да их подразумевају.

Захтев за унос у обрасцу без те могућности враћа `-32021`. Python и C#
изричито проверавају то при сваком позиву алата. Помоћна функција за прикупљање података у TypeScript-у проверава
при враћању захтева за унос, укључујући поновни захтев након изостанка одговора.
Она не захтева прикупљање података да би вратила већ готов преглед. Сва три
SDK клијента настављају да оглашавају могућност обрасца и при поновним покушајима.

### Проверите `resultType` пре него што поступите

Основни [протокол](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
утврђује три правила за резултате:

- Резултат **МОРА** да садржи `resultType`. Сервер који користи ревизију 2026-07-28
  и изостави то поље вратио је неважећи резултат.
- Вредност `resultType` коју клијент не препознаје **МОРА** се сматрати
  неважећом. Подржани скуп обухвата основне вредности, `complete` и
  `input_required`, као и вредности из проширења оглашених кроз
  могућности. Овај клијент не оглашава ниједно.
- Клијенти **МОРАЈУ** да сматрају да одсутан `resultType` значи `complete` само у случају
  компатибилности уназад са серверима на ранијим ревизијама протокола, који
  не шаљу ово поље.

Python SDK одбацује резултат алата без `resultType` на вези 2026-07-28,
али прихвата непознату ниску као што је `"mystery"`. Python
клијенти отклањају тај недостатак једноставном `known()` провером која покреће грешку
уместо да испише резултат. `test_result_type.py` доказује оба случаја у односу на
стварни сервер.

## Заштитите стање за наставак

> [!WARNING]
> HTTP режим користи јавне идентитете намењене настави `Bearer local-alice` и
> `Bearer local-bob`. Они нису аутентификација за продукциону употребу: други локални
> корисник може да се лажно представља као било који од њих. Слушаоци се везују за loopback, ограничавају Host
> и одбијају заглавља Origin из прегледача. Немојте их излагати нити тунеловати.

Сервер изводи идентитет на овој локалној граници, никада из `clientInfo`
нити из аргумента алата. STDIO користи границу процеса, а `local-process`.
продукциона окружења захтевају независно проверене акредитиве и овлашћење за сваки позив.
и овлашћење за сваки позив.

| Имплементација | Заштита стања |
| --- | --- |
| Python | `RequestStateSecurity` са насумичним кључем локалним за процес, роком важења, везивањем за захтев SDK-а и повратним позивом за везивање за позиваоца. |
| TypeScript | `createRequestStateCodec` са насумичним кључем и роком важења; потписане вредности метода/и позиваоца, као и заштићене вредности алата/и теме које се проверавају при поновном покушају. Токен је потписан, **а не шифрован**. |
| C# | заштита података ASP.NET Core-а која је ефемерна и временски ограничена; заштићени позивалац, метод, алат и тема проверавају се при поновном покушају. Кључеви се не уписују у профил корисника. |

Стање истиче после десет минута. Тестови постављају `SAMPLE_STATE_TTL_SECONDS=1` на
да би проверили истек без дугог чекања. Све имплементације губе кључеве при
поновном покретању. За стварно окружење са више инстанци потребни су безбедно дељени кључеви и
доследна граница идентитета.

Токене држите непрозирним за клијенте и не стављајте тајне у њих. Интегритет и
рок важења не чине токен једнократним. Тест намерно поново користи важећи
наставак и добија исти безопасан преглед. За алат који мења податке било би
потребно трајно везивање идемпотентности за позиваоца или трансакционо трошење nonce-а.
Провера уноса и сагласност корисника не замењују овлашћење.

## Проверите понашање

Сваки језик покреће истих пет тестова над стварним SDK сервером. Они покривају
оба транспорта, стварне SDK клијенте, декларисане могућности, прихватање/одбијање/
отказивање, неважеће стилове, изостанак одговора, неовлашћене измене, промене позиваоца/и теме,
истек и безбедно поновно слање. HTTP снимач који прослеђује захтеве проверава свеж ID при поновном покушају SDK клијента и тачно враћено стање. Тестови дају детерминистичке одговоре само
клијенту покренутом за тест; уобичајени клијент чека избор корисника.
клијент чека избор корисника.

Користите Inspector 2.18.0 у савременом режиму да бисте открили сваки сервер и навели `preview_note`.
Провера забележена у Inspector-у 2.17.0 обухватила је **откривање алата,**, а не интерактивно довршавање MRTR
; за целу размену уноса користите SDK клијент или тестове.

HTTP тестови почињу тек када сервер одговори на стварни `server/discover`
захтев. Заједничка `readiness.py` помоћна функција поново покушава са експоненцијалним паузама до 20
секунди, а затим пада уз последњу грешку, тако да спор рачунар не доводи до
лажног неуспеха. Сервери такође почињу да слушају пре него што испишу свој URL.

## Питајте у прегледачу без откривања акредитива

Образац је као да наглас одговорите на питање рецепционера: рецепционер
чује ваш одговор и прослеђује га. URL режим је као да вас рецепционер упути
у приватну кабину која припада банци. У кабини уносите PIN, а рецепционер
га никада не чује. Када се вратите, рецепционер поново пита банку, а банка
каже да ли сте завршили.

У овој лабораторијској вежби рецепционер је MCP клијент, кабина је мала страница коју
сервер хостује на `127.0.0.1`, а поновно питање је поновни покушај првобитног позива
алата. Алату `demo_forecast` је потребан измишљени API кључ пре него што врати
измишљену прогнозу. Кључ никада не стиже до клијента, његових евиденција или модела.
Овај део је имплементиран само у Python-у.

### Изаберите режим обрасца или URL режим

| | Режим обрасца (`preview_note`) | URL режим (`demo_forecast`) |
| --- | --- | --- |
| Сервер шаље | `mode: "form"`, `message`, и `requestedSchema` | `mode: "url"`, `message`, и `url`; нема поља |
| Особа одговара | У сопственом корисничком интерфејсу клијента | На страници сервера, у прегледачу |
| Клијент враћа | `accept` са `content`, `decline`, или `cancel` | `accept` (само сагласност), `decline`, или `cancel`; нема садржаја |
| Ко види одговор | Клијент, па сервер | Само сервер |
| Користи се за | несензитивне изборе, попут стила белешке | лозинке, API кључеве, приступне токене и акредитиве за плаћање |
| Изричито укључивање клијента | `elicitation.form` (празан `elicitation` објекат такође значи образац) | `elicitation.url` |

> [!IMPORTANT]
> Сервери **НЕ СМЕЈУ** да користе режим обрасца за тражење лозинки, API кључева, приступних
> токена или акредитива за плаћање, и **МОРАЈУ** да за њих користе URL режим
> ([Прикупљање података: модел интеракције са корисником](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Никада не додајте поље за лозинку у образац, чак ни за демонстрацију.

### Пратите размену

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Изричито укључите подршку.** Клијент декларише
   `{"elicitation": {"form": {}, "url": {}}}` у могућностима уз сваки захтев
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Сервери **НЕ СМЕЈУ**
   да шаљу режим који клијент не подржава
   ([могућности](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Без `url`, сервер враћа грешку `-32021` са
   `data.requiredCapabilities` и не прави везу. Нема резервног преласка на образац,
   јер тајна не може да се уноси у режиму обрасца. Python SDK оглашава оба режима
   кад год му проследите било који `elicitation_callback`, тако да `url_client.py` отказује
   захтеве за образац које не приказује.
2. **Непрозирно повежите захтеве.** Веза се завршава насумичним ID-ом од 32 знака. У њему нема
   корисничког имена, града ни кључа. Сервер чува власника и рок важења у сопственој
   меморији и ставља исти ID у `requestState`, што `MCPServer` запечаћује тако да
   клијент не може да га прочита ни измени.
3. **Затражите сагласност.** Клијент приказује који сервер шаље захтев, разлог,
   целу URL адресу и истакнутог домаћина, као и упозорења за Punycode, текст
   пре `@`, и странице које не користе HTTPS. Само `open` отвара прегледач; сваки други
   одговор значи отказивање. Клијент никада не преузима URL адресу нити њене метаподатке.
4. **Завршите ван система.** Страница прихвата кључ само од исте особе
   која је започела захтев, само са сопственог извора и само једном.
5. **Поново покушајте да бисте добили исход.** `accept` значи „дао сам сагласност“, а не „завршио сам“.
   Клијент поново шаље првобитни `tools/call` са свежим JSON-RPC ID-ом,
   истим аргументима, тачно истим `requestState`и `inputResponses.connect`.
   Сервер проверава сопствену меморију. Ако страница није довршена, сервер
   враћа још један `input_required` са истом везом, а клијент поново не
   тражи сагласност
   ([захтеви у URL режиму](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Ревизијом 2026-07-28 уклоњени су `notifications/elicitation/complete` и поље
`elicitationId` . Клијент сазнаје исход поновним слањем првобитног
захтева, а сервери којима је потребно повезивање поновљених захтева стављају сопствени идентификатор у
`requestState` ([ставку 11 евиденције измена](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Не чекајте обавештење о завршетку.

### Покрените лабораторијску вежбу у режиму URL-а

У `solution/python`, са окружењем из
[Python решење](solution/python/README.md) активно:

```powershell
python -W error url_client.py
```

Унесите `open`. Подразумевани прегледач ће отворити страницу. Пријавите се као `local-process`,
унесите измишљени кључ, на пример `demo-key-12345` (8–64 слова, цифре, цртице или
доње црте), и изаберите **Повежи се**. Вратите се у терминал и притисните Enter.
Порт и ИД везе разликују се при сваком покретању:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Ако притиснете Enter пре него што завршите, видећете други
`input_required` ред и `The server says the browser step isn't finished yet.`
Покрените поново и унесите `decline` да бисте видели јасан неуспех:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Користите `--no-browser` да бисте исписали URL уместо отварања прегледача. За HTTP,
покрените `python -W error url_server.py --http` у једном терминалу и
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` у другом.
Клијент шаље `Bearer local-alice`, зато се пријавите на страницу као `local-alice`.
Ове пријаве у сврху учења су јавне; права страница користи сопствену пријаву, на пример
OpenID Connect сесију.

### Како лабораторијска вежба испуњава безбедносна правила

Сва правила потичу са
[странице за прикупљање података](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
ако није другачије наведено.

| Правило | Строгост | У овој вежби |
| --- | --- | --- |
| Прикажите који сервер тражи информације | Клијент **МОРА** | Упит наводи сервер и његов транспорт. |
| Понудите јасне опције за одбијање и отказивање | Клијент **МОРА** | `decline` и `cancel` у упиту; `cancel` током чекања. |
| Не преузимајте унапред URL нити његове метаподатке | Клијент **НЕ СМЕ** | Клијент се никада не повезује са страницом; тестови бележе сваки захтев упућен страници. |
| Не отварајте URL без изричите сагласности | Клијент **НЕ СМЕ** | Само `open` покреће прегледач. |
| Прикажите цео URL пре давања сагласности | Клијент **МОРА** | `Full URL:` ред, са екранским записом не-АСКИИ знакова. |
| Истакните домен; упозорите на Punycode | Клијент **ТРЕБАЛО БИ** | `Destination: >>> host <<<` и упозорења. |
| Отворите URL тако да клијент и модел не могу да виде садржај или унос | Клијент **МОРА** | Отвара га системски прегледач; клијент никада не чита страницу. |
| Без података крајњег корисника или унапред потврђеног приступа у URL-у | Сервер **НЕ СМЕ** | Веза садржи само насумични ИД; страница и даље захтева пријављивање. |
| Корисник који доврши корак мора бити онај који га је започео | Сервер **МОРА** | Пријава на страници мора одговарати позиваоцу који је направио везу. |
| Повежите захтев за унос података са идентитетом клијента и корисника | Сервер **МОРА** | Веза и запечаћени `requestState` повезани су са позиваоцем. |
| Акредитиви не пролазе кроз клијент; сервер их не шаље клијенту | **МОРА** ([одељак о OAuth токовима](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Резултат алата само каже да је кључ остао на серверу. |
| Обрадите одбијање и отказивање | Сервер **МОРА** | Сервер одбацује везу и враћа резултат са грешком. |
| Користите HTTPS ван развојног окружења | Сервер **ТРЕБАЛО БИ** | HTTP на loopback адреси је само за ову вежбу. |

Ови избори служе за вежбање, а не представљају протоколска правила: свака веза ради једном и
истиче заједно са стањем захтева након десет минута, а страница проверава `Host`
и `Origin` и шаље `no-store` и рестриктивну Content Security Policy.
Режим URL-а повезује услугу треће стране; то није пријава на MCP сервер.
Сервери **НЕ СМЕЈУ** да се ослањају на режим URL-а да би сами ауторизовали кориснике.

### Провера режима URL-а

У `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Очекујте `Ran 27 tests` и `OK`. Тестови одговарају у име корисника путем уметнутих
повратних позива и делују као прегледач помоћу локалног HTTP клијента, тако да се не отвара
прави прегледач.

| Шта је доказано | Тестови у `test_url_mode.py` осим где је наведено |
| --- | --- |
| Локално укључивање уз сагласност | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Тачно одредиште и сагласност | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Без претходног преузимања | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Непрозирна корелација | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Тајна остаје ван клијента | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Поновни покушај за исход; без `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Образац у односу на URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Одбијање је јасан неуспех | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Исти корисник започиње и завршава | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Непознати `resultType` је неважећи | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Вежба еквивалентности (Java)

Пренесите клијент режима URL-а на савремени API Java SDK-а
(`io.modelcontextprotocol.modern`). Разрађено решење је у
[Java клијент режима URL-а](solution/java/README.md). То је само клијент; комуницира
са Python `url_server.py`.

1. Оглашавајте `elicitation.url` у могућностима клијента у сваком захтеву.
2. Када алат врати `input_required` са захтевом режима URL-а, испишите
   име сервера, цео URL и хост, а затим прочитајте `open`, `decline`, или
   `cancel`.
3. Отворите URL тек након `open`, са `java.awt.Desktop.browse` или тако што ћете
   га исписати. Не шаљите му HTTP захтеве из клијента.
4. Поновите првобитни `tools/call` са новим ИД-ом захтева, истим
   аргументима, тачним `requestState`, и `inputResponses.connect`.
5. Одбијте сваки `resultType` осим `complete` или `input_required`.
6. Усмерите га на `url_server.py --http` и проверите да исписује исте
   `complete:` и `error: decline:` редове као Python клијент.

Разрађено решење има 4 JUnit теста, а `parity_check.py` покреће 6 сценарија
који упоређују Java и Python транскрипте ред по ред. Остаје један недостатак:
Java SDK 2.2.0 прихвата резултат без `resultType` као `complete`, чак и од
сервера из 2026-07-28, и тест еквивалентности то бележи. Отварање правог прегледача је
**НЕПРОВЕРЕНО**; аутоматске провере користе `--no-browser`.

## Шта ово замењује

Захтев за унос података користи тренутни
[MRTR образац](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Не претвара застареле Sampling или Roots садржаје у препоручене API-је.
За генерисање модела користите постојеће
[клијенте директних провајдера](../03-llm-client/README.md) или
[директно позовите модел (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
За контекст користите [аргументе докумената са листе дозвољених](../17-stateless-core/README.md).
Погледајте [где је лекција 3.14 преместила](../14-sampling/README.md) и
[застарели регистар](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Порекло извора

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  и `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR водич](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  и `packages/server/src/server/requestStateCodec.ts`
  ([извор](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  и `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([извор](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Режим URL-а користи инсталиране `mcp==2.3.0` типове `ElicitRequestURLParams` и
  `InputRequiredResult` (`mcp_types/_types.py`)је подешен.
  из `ClientSession` (`mcp/client/session.py`), који заједно декларише обрасце и режиме URL-а
  кад год је неки `elicitation_callback` подешен.
- Спецификација: [прикупљање података](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [захтеви са више итерација (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` правила](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  и [дневник измена](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Забележена покретања и ограничења налазе се у [извештају о миграцији](../../working/mcp-2026-07-28-migration.md).
Вратите се на [путању учења модула](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->