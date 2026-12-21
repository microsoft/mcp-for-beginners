# URL-modus-eliciteringsklient i Java

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette er en Java-portering av `url_client.py`, klienten fra leksjonens
[URL-modus-lab](../../README.md#run-the-url-mode-lab). Den bruker bare det moderne
API-et (`io.modelcontextprotocol.modern`) i den offisielle
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
og kommuniserer med Python `url_server.py`. Det finnes ingen Java-server for denne laben.

Klienten viser servernavnet, hele URL-en og måladressen, og
spør før den åpner noe. Den sender aldri en forespørsel til selve URL-en, og
den finner bare ut hvordan det gikk ved å prøve den opprinnelige `tools/call`.

## Forutsetninger

- Temurin JDK 25 (testet med 25.0.5.1+2) og Maven 3.9.x.
- Python- [løsningen](../python/README.md) miljøet, som kjører
  `url_server.py` og paritetskontrollen.

## Bygg og test

I `solution/java`:

```powershell
mvn -B -ntp verify
```

Forvent `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` og
`BUILD SUCCESS`. Bygget skriver `target/url-client.jar`.

## Kjør

Over STDIO starter klienten `../python/url_server.py` med `python` fra
din `PATH`. Aktiver Python-miljøet, og kjør deretter i `solution/java`:

```powershell
java -jar target/url-client.jar
```

Legg til `--python <path>` for å bruke en annen tolk, `--no-browser` for å skrive ut
URL-en i stedet for å åpne en nettleser, eller `--city` for å endre byen.

Skriv `open`. Standardnettleseren din åpner siden. Logg på som `local-process`,
skriv inn en oppdiktet nøkkel, for eksempel `demo-key-12345`, og velg **Koble til**. Gå tilbake til
terminalen og trykk Enter.

For HTTP starter du serveren i `solution/python` med miljøet aktivert:

```powershell
python -W error url_server.py --http
```

Deretter, i en annen terminal i `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klienten sender `Bearer local-alice`, så logg på siden som `local-alice`.
Denne kjøringen brukte `--no-browser`, og Enter ble trykket én gang før nettleseren
var ferdig. Porten og lenke-ID-en er forskjellige for hver kjøring:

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

Start serveren på nytt, kjør klienten igjen, og skriv `decline` for å se en tydelig
ikke-suksess:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Kontroller pariteten med Python-klienten

Med Python-miljøet aktivert, i `solution/java`, etter bygget:

```powershell
python -W error parity_check.py
```

Forvent `Ran 6 tests` og `OK`. Hvert scenario starter en ny `url_server.py`,
fordi serveren husker en tilkoblet nøkkel. Skriptet skriver inn personens
svar og fungerer som nettleseren: det laster siden og sender deretter skjemaet med
sidens egen `Origin`. Ingen ekte nettleser åpnes. Testene viser:

- `test_http_open_connect_and_retry`: Når porter og lenke-ID-er er maskert, er
  Java- og Python-transkripsjonene identiske. Begge viser samtykke, et tidlig
  nytt forsøk, nettlesertrinnet og deretter `complete:`.
- `test_http_decline`: identiske transkripsjoner som avsluttes med `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identiske transkripsjoner; et
  ukjent svar avbryter og åpner aldri nettleseren.
- `test_stdio_open_connect_and_retry`: identiske transkripsjoner over STDIO, med
  den `local-process` innloggingen.
- `test_unknown_result_type_is_invalid_not_complete`: en proxy endrer den
  siste `resultType` til `mystery`, og Java-klienten feiler i stedet for å
  skrive ut et resultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: en proxy fjerner
  den siste `resultType`, og Java-klienten godtar resultatet som fullstendig.
  Se [Hva Java SDK-et gjør og ikke gjør her](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit-testene i `UrlClientTest` dekker URL-inspeksjon, escaping av kontroll-
og tegn som ligner, samtykke og at en lenke ikke åpnes to ganger.

## Øvelsestrinn og dokumentasjon

Dette er de seks trinnene i leksjonens Java-paritetsøvelse.

1. **Annonser `elicitation.url` ved hver forespørsel.** Klienten registrerer bare
   en URL-handler med `ToolSpec.urlElicitation`, og SDK-et bygger klientfunksjonene for hver
   forespørsel ut fra de registrerte handlerne. `url_server.py`
   avviser en forespørsel uten `elicitation.url` med `-32021` før den oppretter
   en lenke, så både det første kallet og det tidlige nye forsøket bekrefter dette.
2. **Vis serveren, hele URL-en og verten, og spør deretter.** Se
   `UrlModeUser.consent`; transkripsjonene samsvarer med Python-klientens.
3. **Åpne bare etter `open`.** Bare `open` kaller `java.awt.Desktop.browse` (eller
   skriver ut URL-en med `--no-browser`). Klienten har ingen kodebane som sender
   en forespørsel til URL-en. `onlyOpenStartsTheBrowser` kontrollerer samtykkeregelen.
4. **Prøv det opprinnelige kallet på nytt.** Hver `callOnce()` sender en ny JSON-RPC-forespørsel
   med en ny ID. Det nye forsøket beholder de samme argumentene, nøyaktig samme `requestState`,
   og `inputResponses.connect`. Serveren godtar den forseglede tilstanden, som den
   knytter til kalleren og argumentene, og fullfører.
5. **Avvis en ukjent `resultType`.** SDK-et gjør dette, som
   `test_unknown_result_type_is_invalid_not_complete` viser. En manglende
   `resultType` er et kjent gap som beskrives neste.
6. **Skriv ut de samme linjene som Python-klienten.** De fire transkripsjonstestene
   sammenligner hele utskriften, inkludert `complete:` og `error: decline:` linjene.

## Hva Java SDK-et gjør og ikke gjør her

- **Gjør:** `ToolSpec.callOnce()` returnerer enten en `CallToolResult` eller en
  `InputRequiredResult`, så klienten kjører rundene selv og skriver ut hver
  `input_required` linje, som Python-klienten. `call()` ville kjørt rundene
  for deg via den registrerte handleren; se
  [Kjør rundene selv](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Gjør:** Hver forespørsel oppgir bare eliciteringsmodusene som har en
  handler. Denne klienten oppgir bare URL-modus. Python-klienten oppgir både skjemamodus
  og URL-modus, fordi SDK-et annonserer begge for én tilbakeringing.
- **Gjør ikke:** Avviser en manglende `resultType`. Fra og med 2026-07-28 inneholder et resultat
  et `resultType`, og en klient behandler en manglende verdi som `complete` bare
  for servere på eldre revisjoner. Java SDK 2.2.0 dekoder en manglende verdi som
  `complete` for alle servere, og de dekodede postene angir ikke om den
  manglet, så denne klienten kan ikke legge til kontrollen. `url_client.py` avviser den.
- **Ulikt med hensikt:** Slutt på inndata i terminalen regnes som `cancel`.
  Python-klienten avslutter med en `EOFError`.
- **Ulikt med hensikt:** Klienten tolker URL-er med `java.net.URI`, som er
  strengere enn Pythons `urlsplit`. Den avbryter en URL som `URI` ikke kan tolkes.
  Den leser verten fra den rå autoriteten, så verter som inneholder tegn utenfor ASCII får fortsatt
  Punycode-advarselen.
- **IKKE VERIFISERT:** Åpning av en ekte nettleser med `Desktop.browse`. De automatiserte
  kontrollene bruker `--no-browser`, så ingen nettleser startes.
- **Ikke dekket:** En Java-server med URL-modus, skjemamodus, Tasks og andre
  utvidelser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->