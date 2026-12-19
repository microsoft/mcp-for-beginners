# URL-modus-elicitationclient in Java

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is een Java-port van `url_client.py`, de client uit de les over het
[URL-moduslab](../../README.md#run-the-url-mode-lab). Deze gebruikt alleen de moderne
API (`io.modelcontextprotocol.modern`) van de officiële
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
en communiceert met de Python `url_server.py`. Voor dit lab is er geen Java-server.

De client toont de servernaam, de volledige URL en de doelhost, en
vraagt om toestemming voordat er iets wordt geopend. De client stuurt zelf nooit een verzoek naar de URL en
leert pas wat het resultaat is door de oorspronkelijke aanroep opnieuw te proberen `tools/call`.

## Vereisten

- Temurin JDK 25 (gecontroleerd met 25.0.5.1+2) en Maven 3.9.x.
- De [Python-oplossing](../python/README.md) omgeving, waarin
  `url_server.py` en de pariteitscontrole worden uitgevoerd.

## Bouwen en testen

Voer in `solution/java`:

```powershell
mvn -B -ntp verify
```

Verwacht `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` en
`BUILD SUCCESS`. De build schrijft `target/url-client.jar`.

## Uitvoeren

Via STDIO start de client `../python/url_server.py` met `python` vanuit
je `PATH`. Activeer de Python-omgeving en voer vervolgens in `solution/java`:

```powershell
java -jar target/url-client.jar
```

Voeg `--python <path>` toe om een andere interpreter te gebruiken, `--no-browser` om de
URL af te drukken in plaats van een browser te openen, of `--city` om de stad te wijzigen.

Typ `open`. Je standaardbrowser opent de pagina. Meld je aan als `local-process`,
voer een verzonnen sleutel in, zoals `demo-key-12345`, en selecteer **Connect**. Ga terug naar
de terminal en druk op Enter.

Start voor HTTP de server in `solution/python` met de omgeving geactiveerd:

```powershell
python -W error url_server.py --http
```

Voer vervolgens in een andere terminal in `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

De client verstuurt `Bearer local-alice`, dus meld je op de pagina aan als `local-alice`.
Bij deze uitvoering werd `--no-browser`gebruikt en werd één keer op Enter gedrukt voordat de browser
stap was voltooid. De poort en link-ID verschillen per uitvoering:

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

Start de server opnieuw, voer de client nogmaals uit en typ `decline` om een duidelijke
niet-succesvolle uitkomst te zien:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Pariteit met de Python-client controleren

Activeer de Python-omgeving en voer in `solution/java`na het bouwen het volgende uit:

```powershell
python -W error parity_check.py
```

Verwacht `Ran 6 tests` en `OK`. Voor elk scenario wordt een nieuwe `url_server.py`,
gestart, omdat de server een verbonden sleutel onthoudt. Het script typt de
antwoorden van de gebruiker en doet zich voor als browser: het laadt de pagina en verstuurt vervolgens het formulier met de
eigen `Origin`van de pagina. Er wordt geen echte browser geopend. De tests bewijzen het volgende:

- `test_http_open_connect_and_retry`: nadat poorten en link-ID's zijn gemaskeerd, zijn de
  Java- en Python-transcripties identiek. Beide tonen toestemming, een vroege
  nieuwe poging, de browserstap en vervolgens `complete:`.
- `test_http_decline`: identieke transcripties die eindigen met `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identieke transcripties; een
  onbekend antwoord leidt tot annulering en opent nooit de browser.
- `test_stdio_open_connect_and_retry`: identieke transcripties via STDIO, met
  de `local-process` aanmelding.
- `test_unknown_result_type_is_invalid_not_complete`: een proxy wijzigt de
  laatste `resultType` in `mystery`, waarna de Java-client faalt in plaats van een resultaat
  af te drukken.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: een proxy verwijdert
  de laatste `resultType`, waarna de Java-client het resultaat als voltooid accepteert.
  Zie [Wat de Java SDK hier wel en niet doet](#what-the-java-sdk-does-and-doesnt-do-here).

De JUnit-tests in `UrlClientTest` controleren URL-inspectie, het escapen van besturingstekens
en op lookalikes lijkende tekens, toestemming en het niet tweemaal openen van een link.

## Oefenstappen en bewijs

Dit zijn de zes stappen van de Java-pariteitsoefening uit de les.

1. **Adverteer `elicitation.url` bij elk verzoek.** De client registreert alleen
   een URL-handler met `ToolSpec.urlElicitation`, en de SDK bouwt de clientmogelijkheden voor elk
   verzoek op basis van de geregistreerde handlers op. `url_server.py`
   weigert een verzoek zonder `elicitation.url` met `-32021` voordat deze
   een link maakt, zodat de eerste aanroep en de vroege nieuwe poging dit beide aantonen.
2. **Toon de server, de volledige URL en de host, en vraag vervolgens om toestemming.** Zie
   `UrlModeUser.consent`; de transcripties komen overeen met die van de Python-client.
3. **Openen pas na `open`.** Alleen `open` roept `java.awt.Desktop.browse` (of
   drukt de URL af met `--no-browser`). De client heeft geen codepad dat
   een verzoek naar de URL verstuurt. `onlyOpenStartsTheBrowser` controleert de toestemmingsregel.
4. **De oorspronkelijke aanroep opnieuw proberen.** Elke `callOnce()` verstuurt een nieuw JSON-RPC-verzoek
   met een nieuwe ID. De nieuwe poging behoudt dezelfde argumenten, exact dezelfde `requestState`,
   en `inputResponses.connect`. De server accepteert de verzegelde status, die hij
   aan de aanroeper en de argumenten koppelt, en rondt de verwerking af.
5. **Een onbekende `resultType`.** De SDK doet dit, zoals
   `test_unknown_result_type_is_invalid_not_complete` Een ontbrekende
   `resultType` is een bekende lacune, die hierna wordt beschreven.
6. **Dezelfde regels afdrukken als de Python-client.** De vier transcriptietests
   vergelijken de volledige uitvoer, inclusief de `complete:` en `error: decline:` regels.

## Wat de Java SDK hier wel en niet doet

- **Doet:** `ToolSpec.callOnce()` geeft ofwel een `CallToolResult` of een
  `InputRequiredResult`terug, dus voert de client de rondes zelf uit en drukt elke
  `input_required` regel af, net als de Python-client. `call()` zou de rondes uitvoeren
  via de geregistreerde handler; zie
  [Zelf de rondes uitvoeren](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Doet:** Elk verzoek vermeldt alleen de elicitation-modi waarvoor een
  handler is. Deze client vermeldt alleen de URL-modus. De Python-client vermeldt zowel de formuliermodus
  als de URL-modus, omdat de SDK voor één callback beide adverteert.
- **Doet niet:** Een ontbrekende `resultType`. Sinds 2026-07-28 bevat een resultaat
  een `resultType`, en behandelt een client een ontbrekende waarde alleen als `complete` voor servers met eerdere revisies. Java SDK 2.2.0 decodeert een ontbrekende waarde voor elke server als
  , en de gedecodeerde records geven niet aan of deze
  `complete` ontbrak, zodat deze client de controle niet kan toevoegen.
  wijst deze af. `url_client.py` wijst deze af.
- **Verschilt bewust:** End-of-input in de terminal geldt als `cancel`.
  De Python-client stopt met een `EOFError`.
- **Verschilt bewust:** De client parseert URL's met `java.net.URI`, wat
  strikter is dan de parser van Python, `urlsplit`. De client annuleert een URL die `URI` niet kan worden geparseerd.
  De host wordt uit de onbewerkte authority gelezen, zodat niet-ASCII-hosts nog steeds de
  Punycode-waarschuwing krijgen.
- **NIET GEVERIFIEERD:** Een echte browser openen met `Desktop.browse`. De geautomatiseerde
  controles gebruiken `--no-browser`, dus er wordt geen browser gestart.
- **Niet behandeld:** Een Java-server in URL-modus, formuliermodus, Tasks en andere
  extensies.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->