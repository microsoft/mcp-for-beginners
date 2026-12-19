# Brukerinndata over flere rundreiser

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Be en bruker velge en notatstil uten å holde den opprinnelige verktøyforespørselen
åpen. Serveren returnerer `input_required`; klienten innhenter et valg og
prøver på nytt med en ny forespørsels-ID. Verktøyet viser bare en forhåndsvisning av tekst: Det kaller ikke en
modell, lagrer ikke en fil og utfører ingen handling i den virkelige verden.

## Læringsmål

- Oppgi støtte for skjemabasert innhenting av inndata i hver forespørsels klientkapabiliteter.
- Gjenkjenne `input_required`, `inputRequests`, og beskyttet `requestState`.
- Returnere tilstanden uendret med `inputResponses` og en ny JSON-RPC-ID.
- Håndtere aksept, avslag, avbrytelse, feilformede svar og utløpt tilstand.
- Knytte en fortsettelse til den som kalte verktøyet og til argumentene, uten å hevde at dette
  hindrer gjenavspilling eller å behandle brukerinndata som autorisasjon.
- Avvise en `resultType` som klienten ikke gjenkjenner, i stedet for å behandle den
  som fullført.
- Samle inn en hemmelighet med URL-basert innhenting av inndata: Vis den nøyaktige destinasjonen, be
  om samtykke, aldri forhåndshent, og prøv den opprinnelige forespørselen på nytt for å få resultatet.

## Forutsetninger

Fullfør [klientleksjonen](../02-client/README.md) og
[tilstandsløse forespørsler](../17-stateless-core/README.md). Velg en implementasjon:

| Språk | Kjøremiljø | Låst SDK-versjon | Instruksjoner |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-løsning](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulære pakker 2.4.0; Node-adapter 2.1.2 | [TypeScript-løsning](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` og ASP.NET Core-integrasjon 2.4.1 | [C# løsning](solution/dotnet/README.md) |

Ingen skyressurser eller modelllegitimasjon er nødvendig. Dette er versjonene som er låst som mål i
kodebasen, ikke de tidligste utgivelsene med støtte; se
[tabellen over minsteversjoner med støtte](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java har bare en klient for URL-modus; se
[Paritetsøvelse (Java)](#parity-exercise-java). Rust er ikke implementert her;
fraværet er ikke et tegn på en funksjonsbegrensning i SDK-en.

## Kjør og observer utvekslingen

Følg README-filen for språket ditt. Klienten starter som standard en faktisk STDIO-server.
For HTTP starter du serveren med `--http`, og sender deretter
`--url http://127.0.0.1:8018/mcp` til klienten.

| Fase | Faktisk oppførsel |
| --- | --- |
| Før inndata | Klienten kaller `preview_note` med `topic: "MCP"` og metadata om støtte for skjemabasert innhenting av inndata. |
| Inndata kreves | Serveren fullfører forespørselen med `resultType: "input_required"`, en `style` forespørsel om inndata med metoden `elicitation/create`og beskyttet fortsettelsestilstand. |
| Brukervalg | Klienten ber om `brief`, `detailed`, `decline`eller `cancel`. Inndata som ikke gjenkjennes, regnes ikke som godkjenning. Ingen forespørsel sendes fra serveren til klienten. |
| Nytt forsøk | Klienten kaller samme verktøy med de samme argumentene, en ny JSON-RPC-ID, nøyaktig samme `requestState`og `inputResponses.style`. Alle nødvendige metadata sendes på nytt. |
| Fullføring | Serveren validerer tilstanden og svaret og returnerer deretter `resultType: "complete"`. Å godta `brief` gir `brief note about MCP`; avslag/avbrytelse gir et feilresultat uten notat. |

Python og TypeScript viser de to kallene eksplisitt. C# bruker SDK-ens
behandler for innhenting av inndata og automatiske nye forsøk; wire-testene verifiserer den nye ID-en,
den uendrede tilstanden, argumentene og inndatasvaret i stedet for å anta at de er riktige.

En forespørsel om skjemainndata uten denne kapabiliteten returnerer `-32021`. Python og C#
kontrollerer dette eksplisitt ved hvert verktøykall. TypeScripts hjelpefunksjon for innhenting av inndata kontrollerer det
når den returnerer en forespørsel om inndata, også når den spør på nytt etter et manglende svar.
Den krever ikke støtte for innhenting av inndata for å returnere en allerede fullført forhåndsvisning. Alle de tre
SDK-klientene fortsetter å oppgi støtte for skjemaer når de prøver på nytt.

### Kontroller `resultType` før du handler

Den [grunnleggende protokollen](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
fastsetter tre regler for resultater:

- Et resultat **MÅ** inneholde `resultType`. En server på revisjon 2026-07-28
  som utelater dette, har sendt et ugyldig resultat.
- En `resultType` verdi som klienten ikke gjenkjenner **MÅ** anses som
  ugyldig. De støttede verdiene er kjerneverdiene, `complete` og
  `input_required`, samt verdier fra utvidelser som oppgis gjennom
  kapabiliteter. Denne klienten oppgir ingen slike utvidelser.
- Klienter **MÅ** behandle en manglende `resultType` som `complete` bare for
  bakoverkompatibilitet med servere på tidligere protokollrevisjoner, som
  ikke sender feltet.

Python-SDK-en avviser et verktøyresultat uten `resultType` på en
2026-07-28-tilkobling, men den godtar en ukjent streng som `"mystery"`. Python-
klientene lukker dette hullet med en liten `known()` kontroll som gir en feil
i stedet for å skrive ut et resultat. `test_result_type.py` beviser begge tilfellene mot
den faktiske serveren.

## Beskytt fortsettelsestilstanden

> [!WARNING]
> HTTP-modus bruker offentlige undervisningsidentiteter `Bearer local-alice` og
> `Bearer local-bob`. De er ikke autentisering for produksjon: En annen lokal
> bruker kan utgi seg for å være hvem som helst av dem. Lytterne bindes til loopback, begrenser Host
> og avviser Origin-headere fra nettlesere. Ikke eksponer dem eller bruk tunneler til dem.

Serveren utleder identiteten ved denne lokale grensen, aldri fra `clientInfo`
eller et verktøyargument. STDIO bruker prosessgrensen og `local-process`.
Produksjonsmiljøer trenger uavhengig validert legitimasjon og autorisasjon for hvert kall.
Dette gjelder alle implementasjonene.

| Implementasjon | Beskyttelse av tilstand |
| --- | --- |
| Python | `RequestStateSecurity` med en tilfeldig prosesslokal nøkkel, utløpstid, SDK-binding til forespørselen og en tilbakeringingsfunksjon for binding til den som kaller. |
| TypeScript | `createRequestStateCodec` med en tilfeldig nøkkel og utløpstid; signert binding til metode/og den som kaller, samt beskyttede verdier for verktøy/og emne som kontrolleres ved nytt forsøk. Tokenet er signert, **ikke kryptert**. |
| C# | Midlertidig, tidsbegrenset databeskyttelse i ASP.NET Core; beskyttede verdier for den som kaller, metode, verktøy og emne kontrolleres ved nytt forsøk. Ingen nøkler skrives til brukerens profil. |

Tilstanden utløper etter ti minutter. Testene setter `SAMPLE_STATE_TTL_SECONDS=1` til
for å teste utløp uten lang ventetid. Alle implementasjonene mister nøklene sine ved
omstart. En faktisk distribusjon med flere instanser trenger sikkert delte nøkler og en
konsekvent identitetsgrense.

Hold tokener ugjennomsiktige for klienter og ikke legg hemmeligheter i dem. Integritet og
utløpstid gjør ikke et token til engangsbruk. Testen spiller bevisst av en gyldig
fortsettelse på nytt og mottar den samme ufarlige forhåndsvisningen. Et verktøy som endrer data, ville
trenge varig idempotens knyttet til den som kaller, eller transaksjonelt forbruk av en nonce.
Validering av inndata og brukersamtykke erstatter ikke autorisasjon.

## Verifiser oppførselen

Hvert språk kjører de samme fem testene mot sin faktiske SDK-server. De dekker
begge transportene, faktiske SDK-klienter, oppgitte kapabiliteter, aksept/avslag/
avbrytelse, ugyldige stiler, manglende svar, manipulering, endringer i personen som kaller/emne,
utløp og trygg gjenavspilling. En videresendende HTTP-opptaker kontrollerer SDK-klientens
nye ID ved nytt forsøk og nøyaktige retur av tilstanden. Testene gir deterministiske svar bare
til klienten som startes av testen; den vanlige klienten venter på brukerens valg.

Bruk Inspector 2.18.0 i moderne modus for å finne hver server og liste `preview_note`.
Den dokumenterte kontrollen med Inspector 2.17.0 dekket **oppdagelse av verktøy**, ikke interaktiv MRTR-
fullføring; bruk SDK-klienten eller testene for hele inndatautvekslingen.

HTTP-testene starter først etter at serveren har svart på en faktisk `server/discover`
forespørsel. Den felles hjelpefunksjonen `readiness.py` prøver på nytt med økende ventetid i opptil 20
sekunder og feiler deretter med den siste feilen, slik at en treg maskin ikke fører til en
falsk feil. Serverne begynner også å lytte før de skriver ut URL-en sin.

## Spør i nettleseren uten å eksponere legitimasjon

Et skjema er som å svare høyt på et spørsmål fra en resepsjonist: Resepsjonisten
hører svaret ditt og sender det videre. URL-modus er som at resepsjonisten viser
deg til et privat avlukke som tilhører banken. Du taster inn PIN-koden din i
avlukket, og resepsjonisten hører den aldri. Når du kommer tilbake, spør
resepsjonisten banken igjen, og banken sier om du er ferdig.

I denne øvelsen er resepsjonisten MCP-klienten, avlukket er en liten side som
serveren hoster på `127.0.0.1`, og det å spørre igjen er et nytt forsøk på det opprinnelige verktøy-
kallet. Verktøyet `demo_forecast` trenger en oppdiktet API-nøkkel før det returnerer en
oppdiktet prognose. Nøkkelen når aldri klienten, loggene dens eller en modell.
Denne delen er bare implementert i Python.

### Velg skjemamodus eller URL-modus

| | Skjemamodus (`preview_note`) | URL-modus (`demo_forecast`) |
| --- | --- | --- |
| Serveren sender | `mode: "form"`, `message`og `requestedSchema` | `mode: "url"`, `message`og `url`; ingen felt |
| Personen svarer | I klientens eget brukergrensesnitt | På serverens side i en nettleser |
| Klienten returnerer | `accept` med `content`, `decline`eller `cancel` | `accept` (bare samtykke), `decline`eller `cancel`; ikke noe innhold |
| Hvem ser svaret | Klienten, deretter serveren | Bare serveren |
| Brukes til | Ikke-sensitive valg, som en notatstil | Passord, API-nøkler, tilgangstokener, betalingslegitimasjon |
| Klienten velger støtte | `elicitation.form` (et tomt `elicitation` -objekt betyr også skjema) | `elicitation.url` |

> [!IMPORTANT]
> Servere **MÅ IKKE** bruke skjemamodus til å be om passord, API-nøkler, tilgangs-
> tokener eller betalingslegitimasjon, og **MÅ** bruke URL-modus for disse
> ([Innhenting av inndata: brukerinteraksjonsmodell](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Legg aldri til et passordfelt i et skjema, selv ikke i en demonstrasjon.

### Følg utvekslingen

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

1. **Velg støtte.** Klienten oppgir
   `{"elicitation": {"form": {}, "url": {}}}` i hver forespørsels
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servere **MÅ IKKE**
   sende en modus som klienten ikke støtter
   ([kapabiliteter](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Uten `url`returnerer serveren feilen `-32021` med
   `data.requiredCapabilities` og oppretter ingen lenke. Det finnes ingen reserveløsning med skjema,
   fordi en hemmelighet ikke kan bruke skjemamodus. Python-SDK-en oppgir støtte for begge modusene
   hver gang du sender en `elicitation_callback`, så `url_client.py` avbryter
   skjemaforespørsler den ikke viser.
2. **Korreler uten å avsløre innholdet.** Lenken slutter med en tilfeldig ID på 32 tegn. Den inneholder
   ikke brukernavn, by eller nøkkel. Serveren lagrer eieren og utløpstiden i sitt eget
   minne og legger den samme ID-en i `requestState`, som `MCPServer` forsegler slik at
   klienten ikke kan lese eller endre den.
3. **Be om samtykke.** Klienten viser hvilken server som spør, begrunnelsen,
   hele URL-en og den uthevede verten, samt advarsler om Punycode, tekst
   før `@`og sider som ikke bruker HTTPS. Bare `open` åpner nettleseren; alle andre
   svar regnes som avbrytelse. Klienten henter aldri URL-en eller metadataene til den.
4. **Fullfør utenfor den ordinære kanalen.** Siden godtar nøkkelen bare fra samme person
   som startet forespørselen, bare fra sin egen opprinnelse og bare én gang.
5. **Prøv på nytt for å få resultatet.** `accept` betyr «Jeg samtykket», ikke «Jeg er ferdig».
   Klienten prøver den opprinnelige `tools/call` på nytt med en ny JSON-RPC-ID, de
   samme argumentene, nøyaktig samme `requestState`og `inputResponses.connect`.
   Serveren kontrollerer sitt eget lager. Hvis siden ikke er fullført,
   returnerer serveren en ny `input_required` med samme lenke, og klienten
   ber ikke om samtykke på nytt
   ([Forespørsler i URL-modus](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revisjon 2026-07-28 fjernet `notifications/elicitation/complete` og
`elicitationId` -feltet. Klienten får vite resultatet ved å prøve den opprinnelige
forespørselen på nytt, og servere som må korrelere nye forsøk, legger sin egen identifikator i
`requestState` ([endringsloggpunkt 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Ikke vent på et fullføringsvarsel.

### Kjør URL-modus-labben

I `solution/python`, med miljøet fra
[Python-løsningen](solution/python/README.md) aktivt:

```powershell
python -W error url_client.py
```

Skriv `open`. Standardnettleseren åpner siden. Logg inn som `local-process`,
skriv inn en oppdiktet nøkkel, for eksempel `demo-key-12345` (8–64 bokstaver, sifre, bindestreker eller
understreker), og velg **Koble til**. Gå tilbake til terminalen og trykk Enter.
Porten og lenke-ID-en er forskjellige for hver kjøring:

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

Hvis du trykker Enter før du er ferdig, ser du en ny
`input_required` linje og `The server says the browser step isn't finished yet.`
Kjør på nytt og skriv inn `decline` for å se et tydelig mislykket resultat:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Bruk `--no-browser` for å skrive ut URL-en i stedet for å åpne en nettleser. For HTTP,
kjør `python -W error url_server.py --http` i én terminal og
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` i en annen.
Klienten sender `Bearer local-alice`, så logg inn på siden som `local-alice`.
Disse innloggingene for opplæring er offentlige; en ekte side bruker sin egen innlogging, for eksempel
en OpenID Connect-økt.

### Slik oppfyller labben sikkerhetsreglene

Alle reglene kommer fra
[eliciteringssiden](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
med mindre annet er angitt.

| Regel | Styrke | I denne labben |
| --- | --- | --- |
| Vis hvilken server som ber om informasjon | Klient **MÅ** | Ledeteksten angir serveren og transporten. |
| Tilby tydelige alternativer for å avslå og avbryte | Klient **MÅ** | `decline` og `cancel` i ledeteksten; `cancel` mens den venter. |
| Ikke forhåndshent URL-en eller metadataene dens | Klient **MÅ IKKE** | Klienten kobler aldri til siden; testene teller alle forespørsler til siden. |
| Ikke åpne URL-en uten uttrykkelig samtykke | Klient **MÅ IKKE** | Bare `open` åpner nettleseren. |
| Vis hele URL-en før samtykke | Klient **MÅ** | `Full URL:` linje, med tegn som ikke er ASCII, escape-kodet. |
| Fremhev domenet; advar om Punycode | Klient **BØR** | `Destination: >>> host <<<` og advarsler. |
| Åpne URL-en slik at klienten og modellen ikke kan se innholdet eller inndataene | Klient **MÅ** | Systemnettleseren åpner den; klienten leser aldri siden. |
| Ingen sluttbrukerdata eller forhåndsautentisert tilgang i URL-en | Server **MÅ IKKE** | Lenken inneholder bare en tilfeldig ID; siden krever fortsatt innlogging. |
| Brukeren som fullfører trinnet, er brukeren som startet det | Server **MÅ** | Innloggingen på siden må samsvare med den som opprettet lenken. |
| Knytt eliciteringen til klienten og brukeridentiteten | Server **MÅ** | Lenken og den forseglede `requestState` er knyttet til den som startet forespørselen. |
| Legitimasjon går ikke via klienten; serveren sender den ikke til klienten | **MÅ** ([avsnittet om OAuth-flyter](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Verktøyresultatet sier bare at nøkkelen forble på serveren. |
| Håndter avslag og avbrytelser | Server **MÅ** | Serveren forkaster lenken og returnerer et feilresultat. |
| Bruk HTTPS utenfor utviklingsmiljøet | Server **BØR** | HTTP på loopback er bare for denne labben. |

Disse valgene er øvelse, ikke protokollregler: hver lenke fungerer én gang og
utløper sammen med forespørselstilstanden etter ti minutter, og siden kontrollerer `Host`
og `Origin` og sender `no-store` og en restriktiv Content Security Policy.
URL-modus kobler til en tredjepartstjeneste; det er ikke innlogging på MCP-serveren.
Servere **MÅ IKKE** stole på URL-modus for å autorisere brukere hos seg selv.

### Verifiser URL-modus

I `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Forvent `Ran 27 tests` og `OK`. Testene svarer på vegne av personen gjennom injiserte
tilbakeringingsfunksjoner og fungerer som nettleseren med en lokal HTTP-klient, slik at ingen ekte nettleser
åpnes.

| Hva som er bevist | Tester i `test_url_mode.py` med mindre annet er angitt |
| --- | --- |
| Lokalt samtykke | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Nøyaktig mål og samtykke | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Ingen forhåndshenting | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Ugjennomsiktig korrelasjon | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Hemmeligheten forblir utenfor klienten | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Nytt forsøk for utfallet; ingen `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Skjema kontra URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Avslag gir et tydelig mislykket resultat | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Samme bruker starter og fullfører | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Ukjent `resultType` er ugyldig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Paritetsøvelse (Java)

Porter URL-modus-klienten til Java SDK-ens moderne API
(`io.modelcontextprotocol.modern`). En gjennomarbeidet løsning finnes i
[Java-klienten for URL-modus](solution/java/README.md). Den er bare en klient; den snakker
med Python `url_server.py`.

1. Annonser `elicitation.url` i klientfunksjonene for hver forespørsel.
2. Når et verktøy returnerer `input_required` med en URL-modus-forespørsel, skriv ut
   servernavnet, hele URL-en og verten, og les deretter `open`, `decline`, eller
   `cancel`.
3. Åpne URL-en først etter `open`, med `java.awt.Desktop.browse` eller ved å
   skrive den ut. Ikke send noen HTTP-forespørsel til den fra klienten.
4. Prøv den opprinnelige `tools/call` på nytt med en ny forespørsels-ID, de samme
   argumentene, nøyaktig `requestState`, og `inputResponses.connect`.
5. Avvis alle `resultType` andre enn `complete` eller `input_required`.
6. Pek den mot `url_server.py --http` og kontroller at den skriver ut de samme
   `complete:` og `error: decline:` linjene som Python-klienten.

Den gjennomarbeidede løsningen har fire JUnit-tester, og `parity_check.py` kjører seks scenarioer
som sammenligner Java- og Python-transkripsjonene linje for linje. Ett gap gjenstår:
Java SDK 2.2.0 godtar et resultat uten `resultType` som `complete`, også fra en
2026-07-28-server, og en paritetstest dokumenterer dette. Å åpne en ekte nettleser er
**IKKE VERIFISERT**; de automatiserte kontrollene bruker `--no-browser`.

## Hva dette erstatter

Elicitering bruker det gjeldende
[MRTR-mønsteret](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Det gjør ikke utdaterte Sampling- eller Roots-nyttelaster om til anbefalte API-er.
For modellgenerering bruker du de eksisterende
[klientene for direkte leverandørtilgang](../03-llm-client/README.md) eller
[kaller en modell direkte (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
For kontekst bruker du [tillatte dokumentargumenter](../17-stateless-core/README.md).
Se [der leksjon 3.14 flyttet](../14-sampling/README.md) og det
[utdaterte registeret](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Kildeproveniens

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  og `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-veiledningen](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  og `packages/server/src/server/requestStateCodec.ts`
  ([kilden](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  og `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([kilden](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL-modus bruker de installerte `mcp==2.3.0` typene `ElicitRequestURLParams` og
  `InputRequiredResult` (`mcp_types/_types.py`). Klientfunksjonen kommer
  fra `ClientSession` (`mcp/client/session.py`), som erklærer skjema- og URL-
  modusene samlet når en `elicitation_callback` er angitt.
- Spesifikasjon: [elicitering](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [forespørsler med flere rundreiser (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regler](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  og [endringslogg](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Registrerte kjøringer og begrensninger er beskrevet i [migreringsrapporten](../../working/mcp-2026-07-28-migration.md).
Gå tilbake til [læringsløpet for modulen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->