# URL-lägesklient för elicitering i Java

> Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är en Java-portering av `url_client.py`, klienten från lektionens
[URL-lägeslabb](../../README.md#run-the-url-mode-lab). Den använder bara det moderna
API:et (`io.modelcontextprotocol.modern`) från det officiella
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
och kommunicerar med Python- `url_server.py`. Det finns ingen Java-server för den här labben.

Klienten visar servernamnet, hela URL:en och målvärden och
frågar innan den öppnar något. Den skickar aldrig någon begäran till själva URL:en och
får reda på resultatet först genom att försöka igen med det ursprungliga `tools/call`.

## Förkunskaper

- Temurin JDK 25 (kontrollerat med 25.0.5.1+2) och Maven 3.9.x.
- Python- [lösningen](../python/README.md) miljö, som kör
  `url_server.py` och paritetskontrollen.

## Bygg och testa

I `solution/java`:

```powershell
mvn -B -ntp verify
```

Förvänta dig `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` och
`BUILD SUCCESS`. Bygget skapar `target/url-client.jar`.

## Kör

Via STDIO startar klienten `../python/url_server.py` med `python` från
din `PATH`. Aktivera Python-miljön och kör sedan i `solution/java`:

```powershell
java -jar target/url-client.jar
```

Lägg till `--python <path>` om du vill använda en annan interpreter, `--no-browser` för att skriva ut
URL:en i stället för att öppna en webbläsare, eller `--city` för att ändra stad.

Skriv `open`. Din standardwebbläsare öppnar sidan. Logga in som `local-process`,
ange en påhittad nyckel, till exempel `demo-key-12345`, och välj **Anslut**. Gå tillbaka till
terminalen och tryck på Retur.

För HTTP startar du servern i `solution/python` med dess miljö aktiverad:

```powershell
python -W error url_server.py --http
```

Sedan, i en annan terminal i `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Klienten skickar `Bearer local-alice`, så logga in på sidan som `local-alice`.
Den här körningen använde `--no-browser`, och Retur trycktes ned en gång innan webbläsarsteget
hade slutförts. Porten och länk-ID:t skiljer sig vid varje körning:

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

Starta om servern, kör klienten igen och skriv `decline` för att se ett tydligt
icke-godkänt resultat:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verifiera pariteten med Python-klienten

Med Python-miljön aktiverad, i `solution/java`, efter bygget:

```powershell
python -W error parity_check.py
```

Förvänta dig `Ran 6 tests` och `OK`. Varje scenario startar en ny `url_server.py`,
eftersom servern kommer ihåg en ansluten nyckel. Skriptet skriver in personens
svar och agerar som webbläsaren: det läser in sidan och skickar sedan formuläret med
sidans egen `Origin`. Ingen riktig webbläsare öppnas. Testerna visar att:

- `test_http_open_connect_and_retry`: när portar och länk-ID:n maskeras är
  Java- och Python-utskrifterna identiska. Båda visar samtycke, ett tidigt
  nytt försök, webbläsarsteget och sedan `complete:`.
- `test_http_decline`: identiska utskrifter som avslutas med `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identiska utskrifter; ett
  okänt svar avbryter och öppnar aldrig webbläsaren.
- `test_stdio_open_connect_and_retry`: identiska utskrifter via STDIO, med
  inloggningen `local-process` som
- `test_unknown_result_type_is_invalid_not_complete`: en proxy ändrar
  det sista `resultType` till `mystery`, och Java-klienten misslyckas i stället för att
  skriva ut ett resultat.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: en proxy tar bort
  det sista `resultType`, och Java-klienten godtar resultatet som slutfört.
  Se [Vad Java SDK gör och inte gör här](#what-the-java-sdk-does-and-doesnt-do-here).

JUnit-testerna i `UrlClientTest` täcker URL-inspektion, escapning av kontrolltecken
och tecken som liknar varandra, samtycke och att inte öppna en länk två gånger.

## Övningssteg och belägg

Det här är de sex stegen i lektionens Java-paritetsövning.

1. **Annonsera `elicitation.url` vid varje begäran.** Klienten registrerar bara
   en URL-hanterare med `ToolSpec.urlElicitation`, och SDK:t bygger varje
   begärans klientfunktioner utifrån de registrerade hanterarna. `url_server.py`
   avvisar en begäran utan `elicitation.url` med `-32021` innan den skapar
   en länk, så både det första anropet och det tidiga försöket igen visar detta.
2. **Visa servern, hela URL:en och värden och fråga sedan.** Se
   `UrlModeUser.consent`; utskrifterna matchar Python-klientens.
3. **Öppna endast efter `open`.** Endast `open` anropar `java.awt.Desktop.browse` (eller
   skriver ut URL:en med `--no-browser`). Klienten har ingen kodväg som skickar
   en begäran till URL:en. `onlyOpenStartsTheBrowser` kontrollerar samtyckesregeln.
4. **Försök igen med det ursprungliga anropet.** Varje `callOnce()` skickar en ny JSON-RPC-begäran
   med ett nytt ID. Försöket igen använder samma argument, exakt samma `requestState`,
   och `inputResponses.connect`. Servern godtar det förseglade tillståndet, som den
   binder till anroparen och argumenten, och slutför.
5. **Avvisa en okänd `resultType`.** SDK:t gör detta, vilket
   `test_unknown_result_type_is_invalid_not_complete` visar. Ett värde som saknas för
   `resultType` är en känd brist, som beskrivs härnäst.
6. **Skriv ut samma rader som Python-klienten.** De fyra utskriftstesterna
   jämför hela utdata, inklusive `complete:` och `error: decline:` raderna.

## Vad Java SDK gör och inte gör här

- **Gör:** `ToolSpec.callOnce()` returnerar antingen en `CallToolResult` eller en
  `InputRequiredResult`, så klienten kör omgångarna själv och skriver ut varje
  `input_required` rad, precis som Python-klienten. `call()` skulle köra omgångarna
  åt dig via den registrerade hanteraren; se
  [Köra omgångarna själv](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Gör:** Varje begäran anger endast de eliciteringslägen som har en
  hanterare. Den här klienten anger endast URL-läget. Python-klienten anger både formulär-
  och URL-läget, eftersom dess SDK annonserar båda för en och samma återanropsfunktion.
- **Gör inte:** Avvisa ett värde som saknas för `resultType`. Från och med 2026-07-28 innehåller ett resultat
  fältet `resultType`, och en klient behandlar ett värde som saknas som `complete` endast
  för servrar med tidigare revisioner. Java SDK 2.2.0 avkodar ett värde som saknas som
  `complete` för alla servrar, och de avkodade posterna anger inte om värdet
  saknades, så klienten kan inte lägga till kontrollen. `url_client.py` avvisar det.
- **Avsiktligt annorlunda:** Slut på indata i terminalen räknas som `cancel`.
  Python-klienten avslutas med ett `EOFError`.
- **Avsiktligt annorlunda:** Klienten tolkar URL:er med `java.net.URI`, vilket
  är striktare än Pythons `urlsplit`. Den avbryter en URL som `URI` inte kan tolkas.
  Den hämtar värden från den råa auktoriteten, så även värdar med icke-ASCII-tecken får
  Punycode-varningen.
- **EJ VERIFIERAT:** Öppna en riktig webbläsare med `Desktop.browse`. De automatiserade
  kontrollerna använder `--no-browser`, så ingen webbläsare startas.
- **Täcks inte:** En Java-URL-lägesserver, formulärläge, Tasks och andra
  tillägg.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->