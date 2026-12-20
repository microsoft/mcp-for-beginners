# Användarinmatning med flera rundresor

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Be en användare välja en anteckningsstil utan att hålla den ursprungliga verktygsbegäran
öppen. Servern returnerar `input_required`; klienten får ett beslut och
försöker igen med ett nytt begärande-ID. Verktyget förhandsgranskar bara text: det anropar inte en
modell, sparar ingen fil och utför ingen verklig åtgärd.

## Lärandemål

- Annonsera formulärbaserad elicitering i varje begärans klientfunktioner.
- Känn igen `input_required`, `inputRequests`och skyddad `requestState`.
- Återspegla tillståndet oförändrat med `inputResponses` och ett nytt JSON-RPC-ID.
- Hantera godkännande, avböjande, avbrytande, felaktiga svar och utgånget tillstånd.
- Knyt en fortsättning till dess anropare och argument utan att hävda att du förhindrar
  återuppspelning eller behandlar användarinmatning som auktorisering.
- Avvisa ett `resultType` som klienten inte känner igen i stället för att behandla det
  som slutfört.
- Samla in en hemlighet med URL-lägeselicitering: visa den exakta destinationen, be om
  samtycke, förhandsladda aldrig och försök igen med den ursprungliga begäran för att få resultatet.

## Förkunskaper

Slutför [klientlektionen](../02-client/README.md) och
[tillståndslösa begäranden](../17-stateless-core/README.md). Välj en implementation:

| Språk | Körmiljö | Låst SDK-version | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-lösning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulära paket 2.4.0; Node-adapter 2.1.2 | [TypeScript-lösning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` och ASP.NET Core-integrering 2.4.1 | [C# lösning](solution/dotnet/README.md) |

Inga molnresurser eller modellautentiseringsuppgifter krävs. Detta är projektets
låsta målversioner, inte de tidigaste versionerna med stöd; se
[tabellen över lägsta stödda versioner](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java har endast en klient för URL-läge; se
[paritetsövningen (Java)](#parity-exercise-java). Rust är inte implementerat här;
frånvaron innebär inte att SDK-funktionen saknas.

## Kör och observera utbytet

Följ README-filen för ditt språk. Klienten startar som standard en riktig STDIO-server.
För HTTP startar du servern med `--http`och skickar sedan
`--url http://127.0.0.1:8018/mcp` till klienten.

| Steg | Faktiskt beteende |
| --- | --- |
| Före inmatning | Klienten anropar `preview_note` med `topic: "MCP"` och metadata för formulärelicitering i klientfunktionerna. |
| Inmatning krävs | Servern slutför den begäran med `resultType: "input_required"`, en `style` indatabegäran vars metod är `elicitation/create`och skyddat fortsättningstillstånd. |
| Användarens beslut | Klienten frågar efter `brief`, `detailed`, `decline`eller `cancel`. Okänd inmatning är inte ett godkännande. Ingen begäran skickas från servern till klienten. |
| Nytt försök | Klienten anropar samma verktyg med samma argument, ett nytt JSON-RPC-ID, exakt `requestState`och `inputResponses.style`. Alla obligatoriska metadata skickas på nytt. |
| Slutförande | Servern validerar tillståndet och svaret och returnerar sedan `resultType: "complete"`. Om användaren godkänner `brief` ger det `brief note about MCP`; om användaren avböjer/eller avbryter returneras ett felresultat utan någon anteckning. |

Python och TypeScript visar de två anropen uttryckligen. C# använder SDK:ts
eliciteringshanterare och automatiska nytt försök; trådstesterna verifierar det nya ID:t,
oförändrade tillståndet, argumenten och indatasvaret i stället för att förutsätta dem.

Om formulärinmatning begärs utan den funktionen returneras `-32021`. Python och C#
kontrollerar detta uttryckligen vid varje verktygsanrop. TypeScripts eliciteringshjälpfunktion kontrollerar
när den returnerar en indatabegäran, även vid en ny fråga efter ett saknat svar.
Den kräver inte elicitering för att returnera en redan färdig förhandsgranskning. Alla tre
SDK-klienterna fortsätter att annonsera formulärfunktionen vid nya försök.

### Kontrollera `resultType` innan du agerar

Det [grundläggande protokollet](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
fastställer tre regler för resultat:

- Ett resultat **MÅSTE** innehålla `resultType`. En server enligt revision 2026-07-28
  som utelämnar detta har skickat ett ogiltigt resultat.
- Ett `resultType` värde som klienten inte känner igen **MÅSTE** betraktas som
  ogiltigt. Den uppsättning som stöds omfattar kärnvärdena, `complete` och
  `input_required`, samt värden från tillägg som annonseras via
  funktioner. Den här klienten annonserar inga.
- Klienter **MÅSTE** behandla ett saknat `resultType` som `complete` endast för
  bakåtkompatibilitet med servrar enligt tidigare protokollrevisioner, som
  inte skickar fältet.

Python-SDK:t avvisar ett verktygsresultat utan `resultType` på en 2026-07-28
anslutning, men godtar en okänd sträng som `"mystery"`. Python
klienter åtgärdar den bristen med en liten `known()` kontroll som utlöser ett fel
i stället för att skriva ut ett resultat. `test_result_type.py` visar båda fallen mot
den riktiga servern.

## Skydda fortsättningstillstånd

> [!WARNING]
> HTTP-läget använder offentliga identiteter för utbildningsändamål `Bearer local-alice` och
> `Bearer local-bob`. De är inte autentisering för produktion: en annan lokal
> användare kan utge sig för att vara endera. Lyssnarna är bundna till loopback, begränsar Host
> och avvisar Origin-rubriker från webbläsare. Exponera eller tunnla dem inte.

Servern härleder identiteten vid den här lokala gränsen, aldrig från `clientInfo`
eller ett verktygsargument. STDIO använder processgränsen och `local-process`.
Produktionsdistributioner kräver oberoende validerade autentiseringsuppgifter och auktorisering för varje anrop.
.

| Implementation | Tillståndsskydd |
| --- | --- |
| Python | `RequestStateSecurity` med en slumpmässig processlokal nyckel, förfallotid, SDK-bindning till begäran och en återanropsfunktion för anroparbindning. |
| TypeScript | `createRequestStateCodec` med en slumpmässig nyckel och förfallotid; signerad metod-/och anroparbindning samt skyddade verktygs-/och ämnesvärden som kontrolleras vid nytt försök. Tokenen är signerad, **inte krypterad**. |
| C# | ASP.NET Cores tillfälliga dataskydd med tidsbegränsning; skyddad anropare, metod, verktyg och ämne kontrolleras vid nytt försök. Inga nycklar skrivs till användarens profil. |

Tillståndet upphör efter tio minuter. Testerna anger `SAMPLE_STATE_TTL_SECONDS=1` till
för att testa att tillståndet löper ut utan lång väntan. Alla implementationer förlorar sina nycklar vid
omstart. En verklig distribution med flera instanser behöver säkert delade nycklar och en
konsekvent identitetsgräns.

Håll tokenar ogenomskinliga för klienter och lägg inte hemligheter i dem. Integritet och
förfallotid gör inte en token engångsbaserad. Testet återspelar avsiktligt en giltig
fortsättning och får samma ofarliga förhandsgranskning. Ett verktyg som ändrar tillstånd skulle
behöva beständig anroparbunden idempotens eller transaktionell förbrukning av engångsnonce.
Indatavalidering och användarsamtycke ersätter inte auktorisering.

## Verifiera beteendet

Varje språk kör samma fem tester mot sin riktiga SDK-server. De omfattar
båda transporterna, faktiska SDK-klienter, deklarerade funktioner, godkännande,/avböjande,/
avbrytande, ogiltiga stilar, saknade svar, manipulering, ändringar av anroparens/ämne,
förfallotid och säker återspelning. En vidarebefordrande HTTP-insamlare kontrollerar SDK-klientens
nya försöks-ID och den exakta återspeglingen av tillståndet. Testerna tillhandahåller deterministiska svar endast
till den teststartade klienten; den vanliga klienten väntar på användarens val.

Använd Inspector 2.18.0 i modernt läge för att identifiera varje server och lista `preview_note`.
Den registrerade kontrollen med Inspector 2.17.0 omfattade **identifiering av verktyg,**, inte interaktivt slutförande med MRTR;
använd SDK-klienten eller testerna för hela inmatningsutbytet.

HTTP-tester startar först när servern svarar på en riktig `server/discover`
begäran. Den gemensamma `readiness.py` hjälpfunktionen försöker igen med backoff i upp till 20
sekunder och misslyckas sedan med det senaste felet, så en långsam dator orsakar inte ett
falskt fel. Servrarna börjar också lyssna innan de skriver ut sin URL.

## Fråga i webbläsaren utan att exponera autentiseringsuppgifter

Ett formulär är som att svara högt på en fråga från en receptionist: receptionisten
hör svaret och för det vidare. URL-läget är som att receptionisten hänvisar
dig till ett privat bås som tillhör banken. Du skriver in din PIN-kod i
båset, och receptionisten får aldrig höra den. När du kommer tillbaka
frågar receptionisten banken igen, och banken meddelar om du är klar.

I den här övningen är receptionisten MCP-klienten, båset är en liten sida som
servern är värd för på `127.0.0.1`och att fråga igen innebär ett nytt försök med det ursprungliga verktygs-
anropet. Verktyget `demo_forecast` behöver en påhittad API-nyckel innan det returnerar en
påhittad prognos. Nyckeln når aldrig klienten, dess loggar eller en modell.
Den här delen är bara implementerad i Python.

### Välj formulärläge eller URL-läge

| | Formulärläge (`preview_note`) | URL-läge (`demo_forecast`) |
| --- | --- | --- |
| Servern skickar | `mode: "form"`, `message`och `requestedSchema` | `mode: "url"`, `message`och `url`; inga fält |
| Personen svarar | I klientens eget gränssnitt | På serverns sida i en webbläsare |
| Klienten returnerar | `accept` med `content`, `decline`eller `cancel` | `accept` (endast samtycke), `decline`, eller `cancel`; inget innehåll |
| Vem ser svaret | Klienten, sedan servern | Endast servern |
| Används för | Icke-känsliga val, till exempel en anteckningsstil | Lösenord, API-nycklar, åtkomsttokenar, betalningsuppgifter |
| Klientens godkännande | `elicitation.form` (ett tomt `elicitation` objekt betyder också formulärläge) | `elicitation.url` |

> [!IMPORTANT]
> Servrar **FÅR INTE** använda formulärläge för att begära lösenord, API-nycklar, åtkomst-
> tokenar eller betalningsuppgifter, och **MÅSTE** använda URL-läge för dem
> ([Elicitering: modell för användarinteraktion](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Lägg aldrig till ett lösenordsfält i ett formulär, inte ens i en demo.

### Följ utbytet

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

1. **Aktivera stödet.** Klienten deklarerar
   `{"elicitation": {"form": {}, "url": {}}}` i varje begärans
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servrar **FÅR INTE**
   skicka ett läge som klienten inte stöder
   ([funktioner](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Utan `url`returnerar servern felet `-32021` med
   `data.requiredCapabilities` och skapar ingen länk. Det finns ingen reservlösning med formulär,
   eftersom hemligheter inte får hanteras i formulärläge. Python-SDK:t annonserar båda lägena
   när du anger någon `elicitation_callback`, så `url_client.py` avbryter
   formulärbegäranden som det inte visar.
2. **Korrelera ogenomskinligt.** Länken slutar med ett slumpmässigt ID på 32 tecken. Det innehåller
   inget användarnamn, ingen stad och ingen nyckel. Servern lagrar ägaren och förfallotiden i sitt eget
   minne och lägger samma ID i `requestState`, vilket `MCPServer` förseglar så att
   klienten inte kan läsa eller ändra det.
3. **Be om samtycke.** Klienten visar vilken server som frågar, anledningen,
   hela URL:en och den markerade värden, samt varningar för Punycode och text
   före `@`. Endast `open` öppnar webbläsaren; alla andra
   svar innebär avbrytande. Klienten hämtar aldrig URL:en eller dess metadata.
4. **Slutför utanför bandet.** Sidan godtar nyckeln endast från samma person
   som startade begäran, endast från sin egen källa och endast en gång.
5. **Försök igen för att få resultatet.** `accept` betyder ”jag samtyckte”, inte ”jag är klar”.
   Klienten försöker igen med den ursprungliga `tools/call` med ett nytt JSON-RPC-ID, samma
   argument, exakt `requestState`och `inputResponses.connect`.
   Servern kontrollerar sitt eget lager. Om sidan inte är klar
   returnerar servern ytterligare en `input_required` med samma länk, och klienten frågar inte
   om samtycke igen
   ([URL-lägesbegäranden](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 tog bort `notifications/elicitation/complete` och fältet
`elicitationId` . Klienten får reda på resultatet genom att försöka igen med den ursprungliga
begäran, och servrar som behöver korrelera nya försök lägger sin egen identifierare i
`requestState` ([ändringsloggpunkt 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Vänta inte på en avisering om slutförande.

### Kör URL-lägeslabben

I `solution/python`, med miljön från
[Python-lösningen](solution/python/README.md) aktiv:

```powershell
python -W error url_client.py
```

Skriv `open`. Din standardwebbläsare öppnar sidan. Logga in som `local-process`,
ange en påhittad nyckel, till exempel `demo-key-12345` (8–64 bokstäver, siffror, bindestreck eller
understreck), och välj **Anslut**. Gå tillbaka till terminalen och tryck på Retur.
Porten och länk-ID:t skiljer sig åt vid varje körning:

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

Om du trycker på Retur innan du är klar visas en andra
`input_required` rad och `The server says the browser step isn't finished yet.`
Kör igen och skriv `decline` för att se ett tydligt misslyckat resultat:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Använd `--no-browser` för att skriva ut URL:en i stället för att öppna en webbläsare. För HTTP,
kör `python -W error url_server.py --http` i en terminal och
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` i en annan.
Klienten skickar `Bearer local-alice`, så logga in på sidan som `local-alice`.
Dessa inloggningar i övningssyfte är offentliga; en riktig sida använder sin egen inloggning, till exempel
en OpenID Connect-session.

### Så uppfyller labben säkerhetsreglerna

Alla regler kommer från
[eliciteringssidan](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
om inget annat anges.

| Regel | Kravnivå | I den här labben |
| --- | --- | --- |
| Visa vilken server som begär information | Klient **MÅSTE** | Prompten anger servern och dess transport. |
| Erbjud tydliga alternativ för att avböja och avbryta | Klient **MÅSTE** | `decline` och `cancel` vid prompten; `cancel` medan den väntar. |
| Hämta inte URL:en eller dess metadata i förväg | Klient **FÅR INTE** | Klienten ansluter aldrig till sidan; testerna räknar varje sidförfrågan. |
| Öppna inte URL:en utan uttryckligt samtycke | Klient **FÅR INTE** | Endast `open` öppnar webbläsaren. |
| Visa hela URL:en innan samtycke ges | Klient **MÅSTE** | `Full URL:` rad, med tecken som inte är ASCII escapade. |
| Markera domänen; varna för Punycode | Klient **BÖR** | `Destination: >>> host <<<` och varningar. |
| Öppna URL:en så att klienten och modellen inte kan se innehållet eller inmatningen | Klient **MÅSTE** | Systemwebbläsaren öppnar den; klienten läser aldrig sidan. |
| Ingen slutanvändardata eller förautentiserad åtkomst i URL:en | Server **FÅR INTE** | Länken innehåller bara ett slumpmässigt ID; sidan kräver fortfarande inloggning. |
| Användaren som slutför steget är samma användare som startade det | Server **MÅSTE** | Inloggningen på sidan måste motsvara den anropare som skapade länken. |
| Bind eliciteringen till klientens och användarens identitet | Server **MÅSTE** | Länken och den förseglade `requestState` är bundna till anroparen. |
| Autentiseringsuppgifter passerar inte genom klienten; servern skickar dem inte till klienten | **MÅSTE** ([avsnittet om OAuth-flöden](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Verktygsresultatet anger bara att nyckeln stannade på servern. |
| Hantera avböjande och avbrytande | Server **MÅSTE** | Servern kastar bort länken och returnerar ett felresultat. |
| Använd HTTPS utanför utvecklingsmiljö | Server **BÖR** | Loopback-HTTP är bara avsett för den här labben. |

De här valen är övningsmoment, inte protokollregler: varje länk fungerar en gång och
upphör att gälla tillsammans med begärandetillståndet efter tio minuter, och sidan kontrollerar `Host`
och `Origin` och skickar `no-store` samt en restriktiv Content Security Policy.
URL-läget ansluter till en tredjepartstjänst; det är inte inloggning på MCP-servern.
Servrar **FÅR INTE** förlita sig på URL-läget för att auktorisera användare åt sig själva.

### Verifiera URL-läget

I `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Förvänta dig `Ran 27 tests` och `OK`. Tester svarar för personen via injicerade
återanrop och agerar webbläsare med en lokal HTTP-klient, så ingen riktig webbläsare
öppnas.

| Vad som bevisas | Tester i `test_url_mode.py` om inget annat anges |
| --- | --- |
| Lokalt med användarens godkännande | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exakt destination och samtycke | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Ingen hämtning i förväg | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Ogenomskinlig korrelation | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Hemligheten stannar utanför klienten | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Nytt försök för utfallet; ingen `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulär kontra URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Avböjande ger ett tydligt misslyckat resultat | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Samma användare startar och slutför | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Okänd `resultType` är ogiltig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Paritetsövning (Java)

Portera URL-lägesklienten till Java SDK:s moderna API
(`io.modelcontextprotocol.modern`). Ett genomarbetat svar finns i
[Java-klienten för URL-läge](solution/java/README.md). Det är endast en klient; den kommunicerar
med Python- `url_server.py`.

1. Annonsera `elicitation.url` i klientens funktioner för varje begäran.
2. När ett verktyg returnerar `input_required` med en URL-lägesbegäran skriver du ut
   servernamnet, hela URL:en och värden, och läser sedan `open`, `decline`, eller
   `cancel`.
3. Öppna URL:en först efter `open`, med `java.awt.Desktop.browse` eller genom att
   skriva ut den. Skicka inga HTTP-begäranden till den från klienten.
4. Försök igen med den ursprungliga `tools/call` med ett nytt begärande-ID, samma
   argument, den exakta `requestState`, och `inputResponses.connect`.
5. Avvisa alla `resultType` andra än `complete` eller `input_required`.
6. Rikta den mot `url_server.py --http` och kontrollera att den skriver ut samma
   `complete:` och `error: decline:` rader som Python-klienten.

Det genomarbetade svaret har fyra JUnit-tester, och `parity_check.py` kör sex scenarier
som jämför Java- och Python-transkriptionerna rad för rad. En lucka återstår:
Java SDK 2.2.0 godtar ett resultat utan `resultType` som `complete`, även från en
server från 2026-07-28, och ett paritetstest dokumenterar detta. Att öppna en riktig webbläsare är
**OBEKRÄFTAT**; de automatiserade kontrollerna använder `--no-browser`.

## Vad detta ersätter

Elicitering använder det aktuella
[MRTR-mönstret](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Det gör inte föråldrade Sampling- eller Roots-payloads till rekommenderade API:er.
För modellgenerering kan du använda de befintliga
[klienterna för direktleverantörer](../03-llm-client/README.md) eller
[anropa en modell direkt (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
För kontext kan du använda [tillåtna dokumentargument](../17-stateless-core/README.md).
Se [där lektion 3.14 flyttade](../14-sampling/README.md) och det
[föråldrade registret](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Källproveniens

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  och `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-guiden](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  och `packages/server/src/server/requestStateCodec.ts`
  ([källa](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  och `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([källa](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL-läget använder de installerade `mcp==2.3.0` typerna `ElicitRequestURLParams` och
  `InputRequiredResult` (`mcp_types/_types.py`). Klientens funktion kommer
  från `ClientSession` (`mcp/client/session.py`), som deklarerar formulär- och URL-
  lägen tillsammans när ett `elicitation_callback` anges.
- Specifikation: [elicitering](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [begäranden med flera rundturer (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  och [ändringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Dokumenterade körningar och begränsningar finns i [migreringsrapporten](../../working/mcp-2026-07-28-migration.md).
Gå tillbaka till [modulens inlärningsväg](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->