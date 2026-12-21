# Brugerinput over flere anmodningsrunder

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bed en bruger vælge en notestil uden at holde den oprindelige værktøjsanmodning
åben. Serveren returnerer `input_required`; klienten indhenter en beslutning og
forsøger igen med et nyt anmodnings-ID. Værktøjet viser kun en forhåndsvisning af teksten: Det kalder ikke en
model, gemmer ikke en fil og udfører ingen handling i den virkelige verden.

## Læringsmål

- Angiv understøttelse af formularelicitering i hver anmodnings klientkapabiliteter.
- Genkend `input_required`, `inputRequests`og beskyttet `requestState`.
- Send tilstanden uændret tilbage med `inputResponses` og et nyt JSON-RPC-ID.
- Håndter accept, afvisning, annullering, ugyldigt formaterede svar og udløbet tilstand.
- Bind en fortsættelse til dens kalder og argumenter uden at hævde, at
  genafspilning forhindres, eller behandle brugerinput som autorisation.
- Afvis en `resultType` som din klient ikke genkender, i stedet for at behandle den
  som fuldført.
- Indsaml en hemmelighed med URL-mode-elicitering: Vis den præcise destination, bed
  om samtykke, forhent aldrig indholdet, og gentag den oprindelige anmodning for at få resultatet.

## Forudsætninger

Gennemfør [klientlektionen](../02-client/README.md) og
[tilstandsløse anmodninger](../17-stateless-core/README.md). Vælg en implementering:

| Sprog | Runtime | Fastlåst SDK | Instruktioner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulære pakker 2.4.0; Node-adapter 2.1.2 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` og ASP.NET Core-integration 2.4.1 | [C# løsning](solution/dotnet/README.md) |

Der kræves ingen cloudressourcer eller modellegitimationsoplysninger. Dette er de versioner, der er fastlagt for
repositoriet, ikke de tidligste understøttende udgivelser; se
[tabellen over minimumsversioner](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java har kun en URL-mode-klient; se
[Paritetsøvelse (Java)](#parity-exercise-java). Rust er ikke implementeret her;
fraværet er ikke tegn på en begrænsning i SDK'ets funktionalitet.

## Kør og observer udvekslingen

Følg README-filen for dit sprog. Klienten starter som standard en rigtig STDIO-server.
For HTTP skal du starte serveren med `--http`og derefter sende
`--url http://127.0.0.1:8018/mcp` til klienten.

| Trin | Faktisk adfærd |
| --- | --- |
| Før input | Klienten kalder `preview_note` med `topic: "MCP"` og metadata om understøttelse af formularelicitering. |
| Input kræves | Serveren afslutter anmodningen med `resultType: "input_required"`, en `style` inputanmodning med metoden `elicitation/create`og beskyttet fortsættelsestilstand. |
| Brugerens beslutning | Klienten beder om `brief`, `detailed`, `decline`eller `cancel`. Ukendt input er ikke en godkendelse. Der sendes ikke en uopfordret anmodning fra serveren til klienten. |
| Nyt forsøg | Klienten kalder det samme værktøj med de samme argumenter, et nyt JSON-RPC-ID, den nøjagtige `requestState`og `inputResponses.style`. Alle påkrævede metadata sendes igen. |
| Fuldførelse | Serveren validerer tilstanden og svaret og returnerer derefter `resultType: "complete"`. Accept af `brief` giver `brief note about MCP`; afvisning/annullering giver et fejlresultat uden en note. |

Python og TypeScript viser de to kald eksplicit. C# bruger SDK'ets
eliciteringshåndtering og automatiske gentagelse; wiretestene verificerer det nye ID,
den uændrede tilstand, argumenterne og inputsvaret i stedet for at antage, at de er korrekte.

Anmodning om formularinput uden denne kapabilitet returnerer `-32021`. Python og C#
kontrollerer den eksplicit ved hvert værktøjskald. TypeScripts eliciteringshjælpefunktion kontrollerer den
ved returnering af en inputanmodning, også når der spørges igen efter et manglende svar.
Den kræver ikke elicitering for at returnere en allerede færdig forhåndsvisning. Alle tre
SDK-klienter angiver fortsat understøttelse af formularer ved deres nye forsøg.

### Kontroller `resultType` før du handler

Den [grundlæggende protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
fastsætter tre regler for resultater:

- Et resultat **SKAL** indeholde `resultType`. En server på revision 2026-07-28
  som udelader det, har sendt et ugyldigt resultat.
- En `resultType` værdi, som klienten ikke genkender, **SKAL** betragtes som
  ugyldig. Det understøttede sæt består af kerneværdierne `complete` og
  `input_required`samt værdier fra udvidelser, der er angivet via
  kapabiliteter. Denne klient angiver ingen.
- Klienter **SKAL** kun behandle en manglende `resultType` som `complete` af hensyn til
  bagudkompatibilitet med servere på tidligere protokolrevisioner, som
  ikke sender feltet.

Python-SDK'et afviser et værktøjsresultat uden `resultType` på en 2026-07-28
forbindelse, men accepterer en ukendt streng såsom `"mystery"`. Python
klienterne lukker dette hul med en lille `known()` kontrol, der udløser en fejl
i stedet for at udskrive et resultat. `test_result_type.py` dokumenterer begge tilfælde mod
den rigtige server.

## Beskyt fortsættelsestilstanden

> [!WARNING]
> HTTP-tilstand bruger offentlige undervisningsidentiteter `Bearer local-alice` og
> `Bearer local-bob`. De er ikke autentificering til produktionsbrug: En anden lokal
> bruger kan udgive sig for at være en af dem. Lytterne binder til loopback, begrænser Host
> og afviser browseres Origin-headere. De må ikke eksponeres eller tunneleres.

Serveren udleder identiteten ved denne lokale grænse, aldrig fra `clientInfo`
eller et værktøjsargument. STDIO bruger procesgrænsen og `local-process`.
Produktionsinstallationer kræver uafhængigt validerede legitimationsoplysninger og
autorisation ved hvert kald.

| Implementering | Tilstandsbeskyttelse |
| --- | --- |
| Python | `RequestStateSecurity` med en tilfældig proceslokal nøgle, udløbstid, binding til SDK-anmodningen og en callback til binding af kalderen. |
| TypeScript | `createRequestStateCodec` med en tilfældig nøgle og udløbstid; signeret metode/kalderbinding samt beskyttede værdier for værktøj/emne kontrolleres ved nyt forsøg. Tokenet er signeret, **ikke krypteret**. |
| C# | ASP.NET Core-databeskyttelse med midlertidige, tidsbegrænsede nøgler; beskyttet kalder, metode, værktøj og emne kontrolleres ved nyt forsøg. Ingen nøgler skrives til brugerens profil. |

Tilstanden udløber efter ti minutter. Test sætter `SAMPLE_STATE_TTL_SECONDS=1` til
for at afprøve udløb uden lang ventetid. Alle implementeringer mister deres nøgler ved
genstart. En reel installation med flere instanser kræver sikkert delte nøgler og en
konsekvent identitetsgrænse.

Hold tokens uigennemsigtige for klienter, og læg ikke hemmeligheder i dem. Integritet og
udløb gør ikke et token til et engangstoken. Testen genafspiller bevidst en gyldig
fortsættelse og modtager den samme harmløse forhåndsvisning. Et værktøj, der ændrer tilstand, ville
kræve vedvarende kalderbundet idempotens eller transaktionelt forbrug af en nonce.
Inputvalidering og brugersamtykke erstatter ikke autorisation.

## Verificer adfærden

Hvert sprog kører de samme fem test mod sin rigtige SDK-server. De dækker
begge transporter, faktiske SDK-klienter, angivne kapabiliteter, accept/afvisning/
annullering, ugyldige stilarter, manglende svar, manipulation, ændringer af kalder/emne,
udløb og sikker genafspilning. En videresendende HTTP-optager kontrollerer SDK-klientens
nye ID ved gentagelse og den nøjagtige tilbagesendelse af tilstanden. Testene leverer kun deterministiske svar
til den klient, som testen starter; den normale klient venter på brugerens valg.

Brug Inspector 2.18.0 i moderne tilstand til at finde hver server og vise `preview_note`.
Den registrerede kontrol med Inspector 2.17.0 dækkede **værktøjsregistrering**, ikke interaktiv MRTR
fuldførelse; brug SDK-klienten eller testene til den fulde inputudveksling.

HTTP-test starter først, når serveren svarer på en rigtig `server/discover`
anmodning. Den fælles `readiness.py` hjælpefunktion forsøger igen med stigende ventetid i op til 20
sekunder og fejler derefter med den seneste fejl, så en langsom maskine ikke medfører en
falsk fejl. Serverne begynder også at lytte, før de udskriver deres URL.

## Spørg i browseren uden at eksponere legitimationsoplysninger

En formular er som at besvare en receptionists spørgsmål højt: Receptionisten
hører dit svar og giver det videre. URL-tilstand er som at blive vist
hen til en privat boks, der tilhører banken. Du indtaster din pinkode i
boksen, og receptionisten hører den aldrig. Når du kommer tilbage,
spørger receptionisten banken igen, og banken fortæller, om du er færdig.

I denne øvelse er receptionisten MCP-klienten, boksen er en lille side, som
serveren hoster på `127.0.0.1`og det at spørge igen er en gentagelse af det oprindelige værktøjs
kald. Værktøjet `demo_forecast` kræver en opdigtet API-nøgle, før det returnerer en
opdigtet prognose. Nøglen når aldrig klienten, dens logfiler eller en model.
Denne del er kun implementeret i Python.

### Vælg formulartilstand eller URL-tilstand

| | Formulartilstand (`preview_note`) | URL-tilstand (`demo_forecast`) |
| --- | --- | --- |
| Serveren sender | `mode: "form"`, `message`og `requestedSchema` | `mode: "url"`, `message`og `url`; ingen felter |
| Personen svarer | I klientens egen brugerflade | På serverens side i en browser |
| Klienten returnerer | `accept` med `content`, `decline`eller `cancel` | `accept` (kun samtykke), `decline`eller `cancel`; intet indhold |
| Hvem ser svaret | Klienten, derefter serveren | Kun serveren |
| Bruges til | Ikke-følsomme valg, såsom en notestil | Adgangskoder, API-nøgler, adgangstokens, betalingsoplysninger |
| Klientens tilvalg | `elicitation.form` (et tomt `elicitation` objekt betyder også formular) | `elicitation.url` |

> [!IMPORTANT]
> Servere **MÅ IKKE** bruge formulartilstand til at anmode om adgangskoder, API-nøgler, adgangs
> tokens eller betalingsoplysninger og **SKAL** bruge URL-tilstand til dem
> ([Elicitering: model for brugerinteraktion](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Tilføj aldrig et adgangskodefelt til en formular, heller ikke til en demo.

### Følg udvekslingen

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

1. **Tilvælg.** Klienten angiver
   `{"elicitation": {"form": {}, "url": {}}}` i hver anmodnings
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servere **MÅ IKKE**
   sende en tilstand, som klienten ikke understøtter
   ([kapabiliteter](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Uden `url`returnerer serveren fejlen `-32021` med
   `data.requiredCapabilities` og opretter intet link. Der er ingen formular som reserveløsning,
   fordi en hemmelighed ikke kan bruge formulartilstand. Python-SDK'et angiver begge tilstande,
   hver gang du sender en `elicitation_callback`så `url_client.py` annullerer
   formularanmodninger, som den ikke viser.
2. **Korreler uigennemsigtigt.** Linket slutter med et tilfældigt ID på 32 tegn. Det indeholder
   intet brugernavn, ingen by og ingen nøgle. Serveren opbevarer ejer og udløbstid i sin egen
   hukommelse og lægger samme ID i `requestState`som `MCPServer` forsegler, så
   klienten ikke kan læse eller ændre det.
3. **Bed om samtykke.** Klienten viser, hvilken server der spørger, årsagen,
   den fulde URL og den fremhævede vært samt advarsler om Punycode, tekst
   før `@`og sider uden HTTPS. Kun `open` åbner browseren; ethvert andet
   svar er en annullering. Klienten henter aldrig URL'en eller dens metadata.
4. **Fuldfør via en separat kanal.** Siden accepterer kun nøglen fra den samme person,
   som startede anmodningen, kun fra sin egen origin og kun én gang.
5. **Gentag for at få resultatet.** `accept` betyder "jeg gav samtykke", ikke "jeg er færdig".
   Klienten gentager den oprindelige `tools/call` med et nyt JSON-RPC-ID, de
   samme argumenter, den nøjagtige `requestState`og `inputResponses.connect`.
   Serveren kontrollerer sit eget lager. Hvis siden ikke er fuldført,
   returnerer serveren endnu en `input_required` med det samme link, og klienten beder ikke
   om samtykke igen
   ([Anmodninger i URL-tilstand](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 fjernede `notifications/elicitation/complete` og
`elicitationId` feltet. Klienten får resultatet ved at gentage den oprindelige
anmodning, og servere, der skal korrelere gentagelser, lægger deres egen identifikator i
`requestState` ([ændringslogpunkt 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Vent ikke på en fuldførelsesmeddelelse.

### Kør URL-tilstandslaboratoriet

I `solution/python`, med miljøet fra
[Python-løsningen](solution/python/README.md) aktiv:

```powershell
python -W error url_client.py
```

Skriv `open`. Din standardbrowser åbner siden. Log ind som `local-process`,
indtast en opdigtet nøgle såsom `demo-key-12345` (8-64 bogstaver, tal, bindestreger eller
understregninger), og vælg **Opret forbindelse**. Gå tilbage til terminalen, og tryk på Enter.
Porten og link-id'et er forskellige ved hver kørsel:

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

Hvis du trykker på Enter, før du er færdig, vises endnu en
`input_required` linje og `The server says the browser step isn't finished yet.`
Kør igen, og skriv `decline` for at se et tydeligt resultat, der ikke er en succes:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Brug `--no-browser` til at udskrive URL'en i stedet for at åbne en browser. For HTTP skal du
køre `python -W error url_server.py --http` i én terminal og
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` i en anden.
Klienten sender `Bearer local-alice`, så log ind på siden som `local-alice`.
Disse øvelseslogins er offentlige; en rigtig side bruger sin egen loginmetode, f.eks.
en OpenID Connect-session.

### Sådan overholder laboratoriet sikkerhedsreglerne

Alle regler stammer fra
[elicitation-siden](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
medmindre andet er angivet.

| Regel | Styrke | I dette laboratorium |
| --- | --- | --- |
| Vis, hvilken server der anmoder om oplysninger | Klient **SKAL** | Prompten angiver serveren og dens transportmekanisme. |
| Tilbyd tydelige muligheder for at afvise og annullere | Klient **SKAL** | `decline` og `cancel` i prompten; `cancel` mens der ventes. |
| Hent ikke URL'en eller dens metadata på forhånd | Klient **MÅ IKKE** | Klienten opretter aldrig forbindelse til siden; testene tæller hver eneste sideanmodning. |
| Åbn ikke URL'en uden udtrykkeligt samtykke | Klient **MÅ IKKE** | Kun `open` åbner browseren. |
| Vis hele URL'en før samtykke | Klient **SKAL** | `Full URL:` linje med ikke-ASCII-tegn escaped. |
| Fremhæv domænet; advar om Punycode | Klient **BØR** | `Destination: >>> host <<<` og advarsler. |
| Åbn URL'en, så hverken klienten eller modellen kan se indholdet eller inputtet | Klient **SKAL** | Systembrowseren åbner den; klienten læser aldrig siden. |
| Ingen slutbrugerdata eller forhåndsgodkendt adgang i URL'en | Server **MÅ IKKE** | Linket indeholder kun et tilfældigt id; siden kræver stadig login. |
| Den bruger, der gennemfører trinnet, er den bruger, der startede det | Server **SKAL** | Login på siden skal svare til den bruger, der oprettede linket. |
| Knyt elicitation til klienten og brugerens identitet | Server **SKAL** | Linket og den forseglede `requestState` er knyttet til brugeren. |
| Legitimationsoplysninger passerer ikke gennem klienten; serveren sender dem ikke til klienten | **SKAL** ([afsnittet om OAuth-flows](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Værktøjsresultatet siger kun, at nøglen blev på serveren. |
| Håndter afvisning og annullering | Server **SKAL** | Serveren kasserer linket og returnerer et fejlresultat. |
| Brug HTTPS uden for udvikling | Server **BØR** | Loopback-HTTP er kun til dette laboratorium. |

Disse valg er øvelser, ikke protokolregler: hvert link virker én gang og
udløber sammen med anmodningstilstanden efter ti minutter, og siden kontrollerer `Host`
og `Origin` og sender `no-store` og en restriktiv Content Security Policy.
URL-tilstand opretter forbindelse til en tredjepartstjeneste; det er ikke login på MCP-serveren.
Servere **MÅ IKKE** stole på URL-tilstand til at godkende brugere over for sig selv.

### Verificér URL-tilstand

I `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Forvent `Ran 27 tests` og `OK`. Testene besvarer anmodninger på brugerens vegne via indsprøjtede
tilbagekald og fungerer som browseren ved hjælp af en lokal HTTP-klient, så ingen rigtig browser
åbnes.

| Hvad der er bevist | Test i `test_url_mode.py` medmindre andet er angivet |
| --- | --- |
| Lokalt tilvalg | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Præcis destination og samtykke | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Ingen forhåndshentning | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Uigennemsigtig korrelation | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Hemmeligheden forbliver uden for klienten | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Gentag for resultatet; ingen `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formular kontra URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Afvisning giver et tydeligt resultat, der ikke er en succes | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Samme bruger starter og afslutter | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Ukendt `resultType` er ugyldig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Paritetsøvelse (Java)

Port URL-tilstandsklienten til Java SDK'ets moderne API
(`io.modelcontextprotocol.modern`). En gennemarbejdet løsning findes i
[Java-klienten til URL-tilstand](solution/java/README.md). Den er kun en klient; den taler
med Python `url_server.py`.

1. Annoncér `elicitation.url` i klientens kapabiliteter i hver anmodning.
2. Når et værktøj returnerer `input_required` med en anmodning i URL-tilstand, skal du udskrive
   servernavnet, hele URL'en og værten og derefter læse `open`, `decline`, eller
   `cancel`.
3. Åbn kun URL'en efter `open`, med `java.awt.Desktop.browse` eller ved at
   udskrive den. Send ingen HTTP-anmodning til den fra klienten.
4. Gentag den oprindelige `tools/call` med et nyt anmodnings-id, de samme
   argumenter, den præcise `requestState`, og `inputResponses.connect`.
5. Afvis enhver `resultType` anden end `complete` eller `input_required`.
6. Ret den mod `url_server.py --http` og kontrollér, at den udskriver de samme
   `complete:` og `error: decline:` linjer som Python-klienten.

Den gennemarbejdede løsning har 4 JUnit-tests, og `parity_check.py` kører 6 scenarier
der sammenligner Java- og Python-transskriptionerne linje for linje. Der er stadig et hul:
Java SDK 2.2.0 accepterer et resultat uden `resultType` som `complete`, selv fra en
2026-07-28-server, og en paritetstest dokumenterer det. Åbning af en rigtig browser er
**UVERIFICERET**; de automatiserede kontroller bruger `--no-browser`.

## Hvad dette erstatter

Elicitation bruger den aktuelle
[MRTR-model](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Den gør ikke forældede Sampling- eller Roots-payloads til anbefalede API'er.
Til modelgenerering skal du bruge de eksisterende
[klienter med direkte udbyderadgang](../03-llm-client/README.md) eller
[kalde en model direkte (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Til kontekst skal du bruge [tilladelseslistede dokumentargumenter](../17-stateless-core/README.md).
Se [hvor lektion 3.14 flyttede](../14-sampling/README.md) og det
[forældede register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Kildeoprindelse

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  og `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-vejledningen](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  og `packages/server/src/server/requestStateCodec.ts`
  ([kilde](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  og `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([kilde](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL-tilstand bruger de installerede `mcp==2.3.0` typer `ElicitRequestURLParams` og
  `InputRequiredResult` (`mcp_types/_types.py`). Klientens kapabilitet kommer
  fra `ClientSession` (`mcp/client/session.py`), som erklærer formular- og URL-
  tilstande sammen, når en `elicitation_callback` er angivet.
- Specifikation: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [anmodninger med flere roundtrips (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  og [ændringslog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Registrerede kørsler og begrænsninger findes i [migrationsrapporten](../../working/mcp-2026-07-28-migration.md).
Gå tilbage til [læringsforløbet for modulet](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->