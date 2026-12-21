# URL-tilstandens eliciteringsklient i Java

> Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er en Java-port af `url_client.py`, klienten fra lektionens
[URL-tilstandslaboratorium](../../README.md#run-the-url-mode-lab). Den bruger kun den moderne
API (`io.modelcontextprotocol.modern`) fra det officielle
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
og kommunikerer med Python `url_server.py`. Der findes ingen Java-server til dette laboratorium.

Klienten viser servernavnet, den fulde URL og destinationsværten og
beder om samtykke, før den åbner noget. Den sender aldrig en anmodning til selve URL'en, og
den finder kun ud af resultatet ved at prøve det oprindelige `tools/call`.

## Forudsætninger

- Temurin JDK 25 (testet med 25.0.5.1+2) og Maven 3.9.x.
- Den [Python-løsning](../python/README.md) miljø, som kører
  `url_server.py` og paritetskontrollen.

## Byg og test

I `solution/java`:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` og
`BUILD SUCCESS`. Bygningen skriver `target/url-client.jar`.

## Kør

Via STDIO starter klienten `../python/url_server.py` med `python` fra
din `PATH`. Aktivér Python-miljøet, og gør derefter følgende i `solution/java`:

```powershell
java -jar target/url-client.jar
```

Tilføj `--python <path>` for at bruge en anden fortolker, `--no-browser` for at udskrive
URL'en i stedet for at åbne en browser, eller `--city` for at ændre byen.

Skriv `open`. Din standardbrowser åbner siden. Log ind som `local-process`,
indtast en opdigtet nøgle, f.eks. `demo-key-12345`, og vælg **Opret forbindelse**. Gå tilbage til
terminalen, og tryk på Enter.

For HTTP skal serveren startes i `solution/python` med miljøet aktiveret:

```powershell
python -W error url_server.py --http
```

Derefter, i en anden terminal i `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klienten sender `Bearer local-alice`, så log ind på siden som `local-alice`.
Denne kørsel brugte `--no-browser`, og der blev trykket på Enter én gang, før browserens
trin var færdigt. Porten og link-id'et er forskelligt ved hver kørsel:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Genstart serveren, kør klienten igen, og skriv `decline` for at se et tydeligt
resultat, der ikke er en succes:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Kontrollér pariteten med Python-klienten

Med Python-miljøet aktiveret, i `solution/java`, efter bygningen:

```powershell
python -W error parity_check.py
```

Forvent `Ran 6 tests` og `OK`. Hvert scenarie starter en ny `url_server.py`,
fordi serveren husker en tilsluttet nøgle. Scriptet indtaster personens
svar og fungerer som browseren: det indlæser siden og sender derefter formularen med
sidens egen `Origin`. Ingen rigtig browser åbnes. Testene beviser:

- `test_http_open_connect_and_retry`: når porte og link-id'er maskeres, er
  Java- og Python-transskriptionerne identiske. Begge viser samtykke, en tidlig
  gentagelse, browsertrinnet og derefter `complete:`.
- `test_http_decline`: identiske transskriptioner, der slutter med `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identiske transskriptioner; et
  ukendt svar annullerer og åbner aldrig browseren.
- `test_stdio_open_connect_and_retry`: identiske transskriptioner via STDIO med
  det `local-process` login.
- `test_unknown_result_type_is_invalid_not_complete`: en proxy ændrer den
  endelige `resultType` til `mystery`, og Java-klienten fejler i stedet for at
  udskrive et resultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: en proxy fjerner
  den endelige `resultType`, og Java-klienten accepterer resultatet som fuldført.
  Se [Hvad Java SDK'et gør og ikke gør her](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit-testene i `UrlClientTest` dækker URL-inspektion, escaping af kontrol-
og lookalike-tegn, samtykke og at et link ikke åbnes to gange.

## Øvelsestrin og dokumentation

Dette er de seks trin i lektionens Java-paritetsøvelse.

1. **Annoncér `elicitation.url` ved hver anmodning.** Klienten registrerer kun
   en URL-handler med `ToolSpec.urlElicitation`, og SDK'et bygger hver
   anmodnings klientfunktioner ud fra de registrerede handlers. `url_server.py`
   afviser en anmodning uden `elicitation.url` med `-32021` før den opretter
   et link, så både det første kald og den tidlige gentagelse beviser det.
2. **Vis serveren, den fulde URL og værten, og bed derefter om.** Se
   `UrlModeUser.consent`; transskriptionerne matcher Python-klientens.
3. **Åbn kun efter `open`.** Kun `open` kalder `java.awt.Desktop.browse` (eller
   udskriver URL'en med `--no-browser`). Klienten har ingen kodevej, der sender
   en anmodning til URL'en. `onlyOpenStartsTheBrowser` kontrollerer samtykkereglen.
4. **Gentag det oprindelige kald.** Hver `callOnce()` sender en ny JSON-RPC-anmodning
   med et nyt id. Gentagelsen bevarer de samme argumenter, den nøjagtige `requestState`,
   og `inputResponses.connect`. Serveren accepterer den forseglede tilstand, som den
   knytter til kaldet og argumenterne, og fuldfører.
5. **Afvis en ukendt `resultType`.** SDK'et gør dette, som
   `test_unknown_result_type_is_invalid_not_complete` viser. En manglende
   `resultType` er et kendt hul, beskrevet nedenfor.
6. **Udskriv de samme linjer som Python-klienten.** De fire transskriptionstests
   sammenligner hele outputtet, inklusive `complete:` og `error: decline:` linjer.

## Hvad Java SDK'et gør og ikke gør her

- **Gør:** `ToolSpec.callOnce()` returnerer enten en `CallToolResult` eller en
  `InputRequiredResult`, så klienten selv kører runderne og udskriver hver
  `input_required` linje ligesom Python-klienten. `call()` ville køre runderne
  for dig via den registrerede handler; se
  [Kør selv runderne](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Gør:** Hver anmodning angiver kun de eliciteringstilstande, der har en
  handler. Denne klient angiver kun URL-tilstand. Python-klienten angiver både form-
  og URL-tilstand, fordi dens SDK annoncerer begge for ét callback.
- **Gør ikke:** Afvis en manglende `resultType`. Fra 2026-07-28 indeholder et resultat
  en `resultType`, og en klient behandler en manglende værdi som `complete` kun
  for servere på tidligere revisioner. Java SDK 2.2.0 afkoder en manglende værdi som
  `complete` for alle servere, og de afkodede records fortæller ikke, om den
  manglede, så denne klient kan ikke tilføje kontrollen. `url_client.py` afviser det.
- **Anderledes med vilje:** Slut på input i terminalen tæller som `cancel`.
  Python-klienten stopper med en `EOFError`.
- **Anderledes med vilje:** Klienten fortolker URL'er med `java.net.URI`, som
  er strengere end Pythons `urlsplit`. Den annullerer en URL, der `URI` ikke kan fortolkes.
  Den læser værten fra den rå autoritet, så værter med ikke-ASCII får stadig
  Punycode-advarslen.
- **IKKE VERIFICERET:** Åbning af en rigtig browser med `Desktop.browse`. De automatiserede
  kontroller bruger `--no-browser`, så ingen browser starter.
- **Ikke dækket:** En Java-server i URL-tilstand, formtilstand, Tasks og andre
  udvidelser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->