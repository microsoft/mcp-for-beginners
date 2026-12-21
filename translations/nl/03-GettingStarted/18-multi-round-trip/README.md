# Gebruikersinvoer in meerdere rondes

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Een gebruiker vragen een notitiestijl te kiezen zonder het oorspronkelijke toolverzoek
open te houden. De server retourneert `input_required`; de client verkrijgt een keuze en
probeert het opnieuw met een nieuwe aanvraag-ID. De tool geeft alleen een voorbeeld van de tekst: hij roept geen
model aan, slaat geen bestand op en voert geen actie in de echte wereld uit.

## Leerdoelen

- Adverteer formulieruitvraag in de clientmogelijkheden van elk verzoek.
- Herken `input_required`, `inputRequests`, en de beschermde `requestState`.
- Echo de status ongewijzigd terug met `inputResponses` en een nieuwe JSON-RPC-ID.
- Verwerk accepteren, weigeren, annuleren, ongeldige antwoorden en verlopen status.
- Koppel een vervolg aan de aanroeper en argumenten zonder te beweren dat herhaling wordt
  voorkomen of gebruikersinvoer als autorisatie te behandelen.
- Wijs een `resultType` die je client niet herkent af, in plaats van deze te behandelen
  als voltooid.
- Verzamel een geheim met URL-modusuitvraag: toon de exacte bestemming, vraag
  om toestemming, haal de URL nooit vooraf op en probeer het oorspronkelijke verzoek opnieuw voor de uitkomst.

## Vereisten

Voltooi [de clientles](../02-client/README.md) en
[stateless verzoeken](../17-stateless-core/README.md). Kies een implementatie:

| Taal | Runtime | Vastgezette SDK | Instructies |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-oplossing](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modulaire pakketten 2.4.0; Node-adapter 2.1.2 | [TypeScript-oplossing](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` en ASP.NET Core-integratie 2.4.1 | [C# oplossing](solution/dotnet/README.md) |

Er zijn geen cloudresources of modelreferenties nodig. Dit zijn de vastgezette
repositoryversies, niet de vroegste versies met ondersteuning; zie de
[tabel met minimale ondersteunde versies](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java heeft alleen een client voor URL-modus; zie
[Oefening voor gelijkwaardigheid (Java)](#parity-exercise-java). Rust is hier niet geïmplementeerd;
de afwezigheid ervan bewijst geen beperking van SDK-functionaliteit.

## Voer de uitwisseling uit en observeer deze

Volg de README van je taal. De client start standaard een echte STDIO-server.
Voor HTTP start je de server met `--http`, en geef je vervolgens
`--url http://127.0.0.1:8018/mcp` door aan de client.

| Fase | Feitelijk gedrag |
| --- | --- |
| Voor invoer | De client roept aan `preview_note` met `topic: "MCP"` en metadata over de formulieruitvraagmogelijkheid. |
| Invoer vereist | De server voltooit dat verzoek met `resultType: "input_required"`, een `style` invoerverzoek waarvan de methode `elicitation/create`is, en beschermde vervolgstatus. |
| Gebruikerskeuze | De client vraagt om `brief`, `detailed`, `decline`, of `cancel`. Onbekende invoer geldt niet als goedkeuring. Er wordt geen verzoek van server naar client gepusht. |
| Opnieuw proberen | De client roept dezelfde tool aan met dezelfde argumenten, een nieuwe JSON-RPC-ID, de exacte `requestState`, en `inputResponses.style`. Alle vereiste metadata wordt opnieuw verzonden. |
| Voltooiing | De server valideert de status en het antwoord en retourneert vervolgens `resultType: "complete"`. Accepteren `brief` levert `brief note about MCP`op; weigeren/of annuleren levert een foutresultaat zonder notitie op. |

Python en TypeScript tonen de twee aanroepen expliciet. C# gebruikt de
uitvraaghandler en automatische nieuwe poging van de SDK; de wire-tests controleren de nieuwe ID,
ongewijzigde status, argumenten en invoerreactie in plaats van ervan uit te gaan.

Een formulierinvoer aanvragen zonder die mogelijkheid retourneert `-32021`. Python en C#
controleren dit expliciet bij elke toolaanroep. De uitvraaghelper van TypeScript controleert
dit wanneer een invoerverzoek wordt geretourneerd, ook bij een nieuwe vraag na een ontbrekend antwoord.
Voor het retourneren van een reeds voltooid voorbeeld is geen uitvraag nodig. Alle drie
SDK-clients blijven de formuliermogelijkheid bij nieuwe pogingen adverteren.

### Controleer `resultType` dit voordat je handelt

Het [basisprotocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
stelt drie regels voor resultaten vast:

- Een resultaat **MOET** bevatten `resultType`. Een server met revisie 2026-07-28
  die dit weglaat, heeft een ongeldig resultaat verzonden.
- Een `resultType` waarde die de client niet herkent **MOET** als
  ongeldig worden beschouwd. De ondersteunde set bestaat uit de kernwaarden, `complete` en
  `input_required`, plus waarden uit uitbreidingen die via
  mogelijkheden zijn aangekondigd. Deze client kondigt er geen aan.
- Clients **MOETEN** een ontbrekende `resultType` behandelen als `complete` alleen voor
  achterwaartse compatibiliteit met servers op eerdere protocolrevisies, die
  het veld niet verzenden.

De Python-SDK wijst een toolresultaat zonder `resultType` af op een verbinding met revisie 2026-07-28,
maar accepteert een onbekende tekenreeks zoals `"mystery"`. De Python
clients dichten die leemte met een kleine `known()` controle die een fout oplevert
in plaats van een resultaat af te drukken. `test_result_type.py` toont beide gevallen aan met
de echte server.

## Bescherm de vervolgstatus

> [!WARNING]
> De HTTP-modus gebruikt openbare onderwijsidentiteiten `Bearer local-alice` en
> `Bearer local-bob`. Dit is geen productieauthenticatie: een andere lokale
> gebruiker kan zich voordoen als een van beide. De listeners binden aan loopback, beperken Host
> en wijzen browser-Origin-headers af. Stel ze niet bloot en tunnel ze niet door.

De server leidt de identiteit af bij deze lokale grens, nooit uit `clientInfo`
of een toolargument. STDIO gebruikt de procesgrens en `local-process`.
Productieomgevingen vereisen onafhankelijk gevalideerde referenties en autorisatie
per aanroep.

| Implementatie | Statusbescherming |
| --- | --- |
| Python | `RequestStateSecurity` met een willekeurige processlokale sleutel, vervaltijd, SDK-verzoekbinding en een callback voor aanroeperbinding. |
| TypeScript | `createRequestStateCodec` met een willekeurige sleutel en vervaltijd; ondertekende binding van methode/en aanroeper, plus beschermde tool-/en topicwaarden die bij een nieuwe poging worden gecontroleerd. Het token is ondertekend, **niet versleuteld**. |
| C# | Tijdelijke, tijdgebonden gegevensbescherming van ASP.NET Core; aanroeper, methode, tool en topic worden beschermd en bij een nieuwe poging gecontroleerd. Er worden geen sleutels naar het profiel van de gebruiker geschreven. |

De status verloopt na tien minuten. Tests stellen `SAMPLE_STATE_TTL_SECONDS=1` in op
om verloop te testen zonder lang te wachten. Alle implementaties verliezen hun sleutels bij
een herstart. Een echte implementatie met meerdere instanties vereist veilig gedeelde sleutels en een
consistente identiteitsgrens.

Houd tokens ondoorzichtig voor clients en plaats er geen geheimen in. Integriteit en
vervaltijd maken een token niet eenmalig. De test speelt opzettelijk een geldig
vervolg opnieuw af en ontvangt hetzelfde onschadelijke voorbeeld. Een tool die wijzigingen aanbrengt, zou
duurzame, aan de aanroeper gebonden idempotentie of transactionele nonceconsumptie vereisen.
Invoervalidatie en toestemming van de gebruiker vervangen autorisatie niet.

## Controleer het gedrag

Elke taal voert dezelfde vijf tests uit tegen de echte SDK-server. Ze testen
beide transporten, daadwerkelijke SDK-clients, gedeclareerde mogelijkheden, accepteren,/weigeren,/
annuleren, ongeldige stijlen, ontbrekende antwoorden, manipulatie, wijzigingen van aanroeper/en topic,
verloop en veilig opnieuw afspelen. Een doorsturende HTTP-recorder controleert de nieuwe ID van de SDK-client
bij een nieuwe poging en de exacte status-echo. Tests leveren alleen deterministische antwoorden
aan de tijdens de test gestarte client; de normale client wacht op de keuze van de gebruiker.

Gebruik Inspector 2.18.0 in de moderne modus om elke server te ontdekken en `preview_note`.
De vastgelegde controle van Inspector 2.17.0 omvatte **tooldetectie,**, niet de interactieve voltooiing van MRTR; gebruik de SDK-client of tests voor de volledige invoeruitwisseling.
de volledige invoeruitwisseling.

HTTP-tests starten pas nadat de server op een echte `server/discover`
aanvraag heeft geantwoord. De gedeelde `readiness.py` helper probeert het met tussenpozen opnieuw, maximaal 20
seconden lang, en geeft daarna de laatste foutmelding; zo veroorzaakt een trage machine geen
onterechte mislukking. De servers beginnen ook met luisteren voordat ze hun URL afdrukken.

## Vraag het in de browser zonder referenties bloot te leggen

Een formulier is als hardop antwoord geven op een vraag van een receptionist: de receptionist
hoort je antwoord en geeft het door. URL-modus is alsof de receptionist je naar een privéhokje van de bank
wijst. Je typt je pincode in het
hokje en de receptionist hoort die nooit. Wanneer je terugkomt,
vraagt de receptionist het opnieuw aan de bank, die aangeeft of je klaar bent.

In dit lab is de receptionist de MCP-client, het hokje een kleine pagina die de
server host op `127.0.0.1`, en opnieuw vragen betekent het oorspronkelijke toolverzoek
opnieuw proberen. De `demo_forecast` tool heeft een verzonnen API-sleutel nodig voordat deze een
verzonnen weersverwachting retourneert. De sleutel bereikt de client, diens logs of een model nooit.
Dit onderdeel is alleen in Python geïmplementeerd.

### Kies de formuliermodus of URL-modus

| | Formuliermodus (`preview_note`) | URL-modus (`demo_forecast`) |
| --- | --- | --- |
| De server verzendt | `mode: "form"`, `message`, en `requestedSchema` | `mode: "url"`, `message`, en `url`; geen velden |
| De persoon antwoordt | In de eigen interface van de client | Op de serverpagina, in een browser |
| De client retourneert | `accept` met `content`, `decline`, of `cancel` | `accept` (alleen toestemming), `decline`, of `cancel`; geen inhoud |
| Wie ziet het antwoord? | Client en daarna server | Alleen server |
| Gebruik dit voor | Niet-gevoelige keuzes, zoals een notitiestijl | Wachtwoorden, API-sleutels, toegangstokens en betaalgegevens |
| Opt-in van de client | `elicitation.form` (een leeg `elicitation` object betekent ook formuliermodus) | `elicitation.url` |

> [!IMPORTANT]
> Servers **MOGEN NIET** de formuliermodus gebruiken om wachtwoorden, API-sleutels, toegang
> tokens of betaalgegevens op te vragen, en **MOETEN** hiervoor de URL-modus gebruiken
> ([Elicitation: interactiemodel voor gebruikers](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Voeg nooit een wachtwoordveld toe aan een formulier, zelfs niet voor een demo.

### Volg de uitwisseling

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

1. **Aanmelden.** De client declareert
   `{"elicitation": {"form": {}, "url": {}}}` in de mogelijkheden van elk verzoek
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Servers **MOGEN NIET**
   een modus verzenden die de client niet ondersteunt
   ([mogelijkheden](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Zonder `url`retourneert de server fout `-32021` met
   `data.requiredCapabilities` en maakt deze geen link aan. Er is geen terugval op een formulier,
   omdat een geheim niet via de formuliermodus mag worden verzonden. De Python-SDK kondigt beide modi aan
   wanneer je een `elicitation_callback`doorgeeft, dus `url_client.py` worden formulierverzoeken geannuleerd
   die de client niet weergeeft.
2. **Koppel ondoorzichtig.** De link eindigt op een willekeurige ID van 32 tekens. Deze bevat
   geen gebruikersnaam, stad of sleutel. De server bewaart de eigenaar en vervaltijd in zijn eigen
   geheugen en plaatst dezelfde ID in `requestState`, die deze `MCPServer` verzegelt zodat
   de client deze niet kan lezen of wijzigen.
3. **Vraag om toestemming.** De client toont welke server het verzoek indient, de reden,
   de volledige URL en de gemarkeerde host, plus waarschuwingen voor Punycode, tekst
   vóór `@`, en niet-HTTPS-pagina's. Alleen `open` opent de browser; elk ander
   antwoord leidt tot annulering. De client haalt de URL of de bijbehorende metadata nooit op.
4. **Voltooi dit buiten de client om.** De pagina accepteert de sleutel alleen van dezelfde persoon
   die het verzoek startte, alleen vanaf de eigen origin en slechts één keer.
5. **Probeer opnieuw voor de uitkomst.** `accept` betekent 'Ik heb toestemming gegeven', niet 'Ik ben klaar.'
   De client probeert het oorspronkelijke `tools/call` opnieuw met een nieuwe JSON-RPC-ID, dezelfde
   argumenten, de exacte `requestState`, en `inputResponses.connect`.
   De server controleert zijn eigen opslag. Als de pagina nog niet klaar is,
   retourneert de server nog een `input_required` met dezelfde link, en vraagt de client niet
   opnieuw om toestemming.
   ([URL-modusverzoeken](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revisie 2026-07-28 heeft `notifications/elicitation/complete` en het veld
`elicitationId` verwijderd. De client achterhaalt de uitkomst door het oorspronkelijke
verzoek opnieuw te proberen; servers die nieuwe pogingen moeten correleren, plaatsen hun eigen identifier in
`requestState` ([changelog-item 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Wacht niet op een voltooiingsmelding.

### Voer het lab voor URL-modus uit

In `solution/python`, met de omgeving van de
[Python-oplossing](solution/python/README.md) actief:

```powershell
python -W error url_client.py
```

Typ `open`. Je standaardbrowser opent de pagina. Meld je aan als `local-process`,
voer een verzonnen sleutel in, zoals `demo-key-12345` (8-64 letters, cijfers, koppeltekens of
underscores), en selecteer **Verbinden**. Ga terug naar de terminal en druk op Enter.
De poort en link-ID verschillen bij elke uitvoering:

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

Als je op Enter drukt voordat je klaar bent, zie je een tweede
`input_required` regel en `The server says the browser step isn't finished yet.`
Voer het opnieuw uit en typ `decline` om een duidelijke niet-succesvolle uitkomst te zien:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Gebruik `--no-browser` om de URL af te drukken in plaats van een browser te openen. Voor HTTP,
voer uit `python -W error url_server.py --http` in de ene terminal en
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` in een andere.
De client verstuurt `Bearer local-alice`, meld je dus op de pagina aan als `local-alice`.
Deze oefenaanmeldingen zijn openbaar; een echte pagina gebruikt eigen aanmelding, zoals
een OpenID Connect-sessie.

### Hoe het lab aan de beveiligingsregels voldoet

Alle regels zijn afkomstig van de
[elicitation-pagina](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
tenzij anders vermeld.

| Regel | Sterkte | In dit lab |
| --- | --- | --- |
| Toon welke server om informatie vraagt | Client **MOET** | De prompt vermeldt de server en het transport ervan. |
| Bied duidelijke opties om te weigeren en te annuleren | Client **MOET** | `decline` en `cancel` bij de prompt; `cancel` terwijl er wordt gewacht. |
| Haal de URL of de bijbehorende metadata niet vooraf op | Client **MAG NIET** | De client maakt nooit verbinding met de pagina; tests tellen elk paginaverzoek. |
| Open de URL niet zonder expliciete toestemming | Client **MAG NIET** | Alleen `open` opent de browser. |
| Toon de volledige URL vóór toestemming | Client **MOET** | `Full URL:` regel, met niet-ASCII-tekens in escape-notatie. |
| Markeer het domein; waarschuw voor Punycode | Client **BEHOORT** | `Destination: >>> host <<<` en waarschuwingen. |
| Open de URL zodat de client en het model de inhoud of invoer niet kunnen zien | Client **MOET** | De systeembrowser opent de URL; de client leest de pagina nooit. |
| Geen gegevens van eindgebruikers of vooraf geauthenticeerde toegang in de URL | Server **MAG NIET** | De link bevat alleen een willekeurige ID; voor de pagina moet je nog steeds aanmelden. |
| De gebruiker die de stap voltooit, is dezelfde gebruiker die deze heeft gestart | Server **MOET** | De aanmelding op de pagina moet overeenkomen met de aanroeper die de link heeft aangemaakt. |
| Koppel elicitation aan de identiteit van de client en de gebruiker | Server **MOET** | De link en de verzegelde `requestState` zijn gekoppeld aan de aanroeper. |
| Inloggegevens gaan niet via de client; de server stuurt ze niet naar de client | **MOET** ([sectie over OAuth-flows](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Het toolresultaat vermeldt alleen dat de sleutel op de server is gebleven. |
| Afwijzing en annulering afhandelen | Server **MOET** | De server verwijdert de link en retourneert een foutresultaat. |
| Gebruik buiten de ontwikkelomgeving HTTPS | Server **BEHOORT** | Loopback-HTTP is alleen voor dit lab bedoeld. |

Deze keuzes zijn oefenmateriaal, geen protocolregels: elke link werkt één keer en
verloopt samen met de aanvraagstatus na tien minuten, en de pagina controleert `Host`
en `Origin` en verstuurt `no-store` en een beperkend Content Security Policy-beleid.
De URL-modus maakt verbinding met een externe dienst; je meldt je er niet mee aan bij de MCP-server.
Servers **MOGEN NIET** op de URL-modus vertrouwen om gebruikers zelf te autoriseren.

### URL-modus verifiëren

In `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Verwacht `Ran 27 tests` en `OK`. Tests beantwoorden namens de gebruiker via geïnjecteerde
callbacks en gedragen zich als de browser met een lokale HTTP-client, zodat er geen echte browser
wordt geopend.

| Wat is aangetoond | Tests in `test_url_mode.py` tenzij anders vermeld |
| --- | --- |
| Lokaal aanmelden met toestemming | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Exacte bestemming en toestemming | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Geen vooraf ophalen | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Ondoorzichtige correlatie | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Geheim blijft buiten de client | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Opnieuw proberen voor de uitkomst; geen `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulier versus URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Afwijzing is een duidelijke niet-succesvolle uitkomst | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Dezelfde gebruiker start en voltooit | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Onbekend `resultType` is ongeldig | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Oefening in equivalentie (Java)

Porteer de URL-mode-client naar de moderne API van de Java SDK
(`io.modelcontextprotocol.modern`). Een uitgewerkt antwoord staat in de
[Java-client voor URL-modus](solution/java/README.md). Dit is alleen een client; deze communiceert
met de Python `url_server.py`.

1. Adverteer `elicitation.url` in de clientmogelijkheden van elk verzoek.
2. Wanneer een tool `input_required` retourneert met een URL-mode-aanvraag, druk dan de
   servernaam, de volledige URL en de host af, en lees vervolgens `open`, `decline`, of
   `cancel`.
3. Open de URL alleen nadat `open`, door deze `java.awt.Desktop.browse` af te drukken of
   af te drukken. Verstuur geen HTTP-verzoek ernaartoe vanuit de client.
4. Probeer het oorspronkelijke `tools/call` opnieuw met een nieuwe aanvraag-ID, dezelfde
   argumenten, de exacte `requestState`, en `inputResponses.connect`.
5. Wijs elke `resultType` af die niet `complete` of `input_required`.
6. Richt deze op `url_server.py --http` en controleer of dezelfde
   `complete:` en `error: decline:` regels worden afgedrukt als door de Python-client.

Het uitgewerkte antwoord bevat 4 JUnit-tests, en `parity_check.py` voert 6 scenario's uit
waarin de transcripties van Java en Python regel voor regel worden vergeleken. Er blijft één tekortkoming:
Java SDK 2.2.0 accepteert een resultaat zonder `resultType` als `complete`, zelfs van een
server van 2026-07-28, en een equivalentietest legt dat vast. Het openen van een echte browser is
**NIET GEVERIFIEERD**; de geautomatiseerde controles gebruiken `--no-browser`.

## Wat dit vervangt

Elicitation gebruikt het huidige
[MRTR-patroon](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Hierdoor worden verouderde Sampling- of Roots-payloads geen aanbevolen API's.
Gebruik voor modelgeneratie de bestaande
[clients voor directe providers](../03-llm-client/README.md) of
[roep rechtstreeks een model aan (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Gebruik voor context [documentargumenten met een toelatingslijst](../17-stateless-core/README.md).
Zie [waar les 3.14 naartoe is verplaatst](../14-sampling/README.md) en het
[verouderde register](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Herkomst van bronnen

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  en `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR-handleiding](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  en `packages/server/src/server/requestStateCodec.ts`
  ([bron](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  en `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([bron](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- De URL-modus gebruikt de geïnstalleerde `mcp==2.3.0` typen `ElicitRequestURLParams` en
  `InputRequiredResult` (`mcp_types/_types.py`). De clientmogelijkheid komt
  van `ClientSession` (`mcp/client/session.py`), waarin formulier- en URL-
  modi samen worden gedeclareerd wanneer een `elicitation_callback` is ingesteld.
- Specificatie: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [verzoeken met meerdere rondreizen (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` regels](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  en [wijzigingslogboek](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Opgenomen uitvoeringen en beperkingen staan in het [migratierapport](../../working/mcp-2026-07-28-migration.md).
Ga terug naar het [leertraject van de module](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->