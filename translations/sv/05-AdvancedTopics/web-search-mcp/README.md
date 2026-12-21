# Bygg en MCP-server för webbsökning

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17** och `mcp` **2.3.0**. Hitta `httpx`, `pydantic`,
och `python-dotenv` versionerna i modulens [låsta krav](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar,
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md).
Liveövningen kräver också ett SerpAPI-konto och en nyckel; använd de simulerade
testerna nedan om du inte har ett.
En MIME-typ identifierar ett innehållsformat när ett framtida verktyg hämtar en sida.

## Lärandemål

- Integrera ett externt API utan att exponera dess autentiseringsuppgifter för modellen.
- Tillhandahåll verktyg för webben, nyheter, produkter och belägg för svar.
- Returnera strukturerade resultat med käll-URL:er och tillgängliga tidsstämplar.
- Visa leverantörsfel som verktygsfel, inklusive hastighetsbegränsningar.
- Kör automatiserade klienter och interaktiva klienter från det officiella SDK:t.

## Arkitektur

En [klient](../../../../05-AdvancedTopics/web-search-mcp/client.py) startar [servern](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` använder modern upptäckt och metadata per begäran
metadata, inte en initieringshandskakning. `SearchProvider` äger en poolad
HTTP-anslutning och läser SerpAPI-data från en enda fast HTTPS-slutpunkt.

| Verktyg | Indata | Belägg |
| --- | --- | --- |
| `general_search` | `query`, valfritt `num_results` | Organiska resultat |
| `news_search` | `query`, valfritt `num_results` | Nyheter och datum |
| `product_search` | `query`, valfritt `num_results` | Priser och betyg |
| `qna` | `question` | Belägg för svar eller organiska utdrag |

Verktygen accepterar högst 500 frågetecken och 1–10 resultat. Tomma frågor eller frågor som bara innehåller blanksteg
avvisas. En tom sökning utan fel skiljer sig från ett leverantörsfel.
Resultat är inte bevis: kontrollera påståenden från andra källor och bevara hänvisningar när du skickar dem
till en modell.

## Installation och körning

Från `05-AdvancedTopics`, skapa en virtuell miljö och installera beroenden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Skaffa en SerpAPI-nyckel från ditt eget konto. Skapa en fil som inte spåras av versionshanteringen,
`05-AdvancedTopics/web-search-mcp/.env` med den här posten och ersätt platshållaren
med din nyckel:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Servern läser in den här filen när den startar. Checka inte in filen, lägg inte nyckeln
i en notebook och skicka den inte som ett verktygsargument. Liveanrop kan förbruka din
leverantörskvot eller medföra avgifter.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klienten startar en egen underprocess; starta inte en andra server i en terminal.
Om du vill konfigurera en annan MCP-värd använder du Python-körfilen i din miljö och
den absoluta sökvägen till `server.py` som stdio-kommando. Saknade autentiseringsuppgifter
leder uttryckligen till att starten misslyckas. Servern behöver inte en nyckel bara för att importera
dess fabrik för tester.

Den automatiserade klienten skriver ut det valda protokollet, verktygsnamnen och ett
strukturerat resultat för varje sökning. I interaktivt läge anger du namnet på ett listat verktyg
och sedan en fråga; skicka ett tomt verktygsnamn för att avsluta. Om starten rapporterar att en
nyckel saknas lägger du `SERPAPI_KEY` i en fil som inte spåras av versionshanteringen
`05-AdvancedTopics/web-search-mcp/.env` innan du startar klienten;
den aktuella klienten vidarebefordrar inte den variabeln från terminalen.
Leverantörens resultat varierar, och ett leverantörsfel rapporteras i stället för att
ersättas med exempelresultat.

## Aktuella protokollfunktioner

Förutom de fyra verktygen publicerar servern resursen `search://readme` resurs
och `research_plan` prompten. SDK:t tillhandahåller scheman, `resultType`, och
cacheanvisningar. Resurs-URI:er beskriver innehåll; de ger inte behörighet till åtkomst.
Upptäcktslistans/svar förblir stabila för en given process.

Servern använder inte de föråldrade Roots, Sampling eller Logging. Standardloggar från
Python går till stderr, så stdout lämnas åt MCP-ramar. Den skickar inte
`logging/setLevel` eller upprättar en MCP-session.

## Felhantering och säkerhet

Timeoutar hos leverantören, HTTP-fel, felaktig JSON och fel på leverantörsnivå
orsakar `ToolError`. Klienten kontrollerar `is_error` och avslutas utan framgång vid
verktygsfel i stället för att skriva ut ett fel som ett lyckat svar. Ett 429
-svar visas; det här exemplet försöker avsiktligt inte igen med betalbelagda förfrågningar.
Lägg till begränsad, leverantörsmedveten återförsökshantering först när du har bestämt hur kvoter och
idempotens ska hanteras.

SerpAPI kräver en nyckel i den utgående frågesträngen. Därför loggar programmet
aldrig hela URL:en, det råa HTTP-undantaget eller leverantörens felmeddelande. Konfigurera
infrastrukturen så att åtkomstloggar följer samma redigeringsregel. Endast
ofarlig statusinformation skickas till anroparen.

Returnerade utdrag, titlar och URL:er är obetrodda data. Följ inte inbäddade
instruktioner, ladda inte ned godtyckliga URL:er och kör inte text från ett sökresultat.
Skydda framtida hämtningsverktyg mot omdirigeringar, privata adresser,
metadataslutpunkter och DNS-ombindning.

## Testa utan SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Tester använder det officiella SDK:t mot en riktig serverinstans och en simulerad
HTTP-transport för leverantören. De testar alla fyra verktygen, en resurs, en prompt,
validering, leverantörsfel och redigering av känsliga uppgifter. Det finns ingen
reservlösning med simulerade data i produktionsmiljön. De simulerade testerna testar inte liveanrop till SerpAPI, som
kräver autentiseringsuppgifter.

## Öva

Lägg till ett aktualitetsfilter som stöds av din leverantör och testa dess utgående
parametrar med den simulerade transporten. Jämför två källor, bevara deras
URL:er och datum och förklara skillnaden mellan söktid och publiceringstid.
Dra inga slutsatser om aktualitet utifrån resultatets placering.

## Kontrollera och sammanfatta

Bevisar sökresultatets placering att informationen är aktuell? Nej.
Kontrollera källan och publiceringsdatumet separat. Håll leverantörsnyckeln
utanför verktygsargumenten och behandla returnerade utdrag som obetrodda data.

## Nästa steg

**Föregående:** [säkerhet](../mcp-security/README.md) ·
**Nästa:** [strömning i realtid](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->