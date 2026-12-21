# Verifiera Python-exemplen i modul 03

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd CPython **3.13.17** och MCP Python SDK **2.3.0**.

## Det här får du lära dig

Använd den här valfria referensen på mellannivå tillsammans med
[Testning och felsökning](../../08-testing/README.md).
Det ingår i lektionens uppskattade tidsåtgång på 45–90 minuter, exklusive installation.
Du kör kontrollerna för Python-exemplen och skiljer verklig MCP-trafik från
simulerade providersvar.

## Förkunskaper

Gå igenom [Första Python-servern](../../01-first-server/solution/python/README.md)
och läs [Modul 02](../../../02-Security/README.md) innan du går igenom exemplen på auktorisering
exemplen. Om du vill repetera klienter, verktyg och transporter kan du läsa
[Grundläggande begrepp](../../../01-CoreConcepts/README.md). Börja i förvarsroten
med den virtuella miljön från lektionen om den första servern aktiverad. Kör
`python --version` för att bekräfta vilken tolk som används.

## Så fungerar kontrollerna

En *testfixtur* förbereder ett test och städar upp efteråt. Fixturerna startar
servrar på den lokala datorn och skapar tillfälliga signeringsnycklar. Modellprovidern
är simulerad; förfrågningarna till MCP-servrarna är verkliga. Du behöver inte
något molnkonto eller någon åtkomsttoken.

## Kör testsviten

### Steg 1: Installera testpaketen

Kör följande i den aktiva miljön:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Steg 2: Kör båda testuppsättningarna

Skicka båda katalogerna till pytest så att du testar exemplen och kalkylatorn:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

En lyckad körning avslutas med pytests `passed` antal och utan några fel. Om
pytest inte kan importera ett paket använder du `python -m pip --version` för att kontrollera
miljön innan du upprepar steg 1. Om ett test misslyckas kör du steg 2 igen med
`-x` för att avbryta vid det första felet och se dess namn.

## Vad varje exempelkatalog täcker

Alla sökvägar nedan är relativa till `03-GettingStarted`. Information om tokenbegrepp
(JWT och de publika nycklar som används för att verifiera en sådan)finns i
[Enkel autentisering](../../11-simple-auth/README.md).
MRTR betyder [begäran med flera rundresor][mrtr]: servern
kan be sin klient om ytterligare indata.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Exempelkatalog | Omfattning |
| --- | --- |
| `01-first-server/solution/python` | Upptäckt, båda verktygen och en mall |
| `02-client/solution/python` | Klienten startas utanför sin egen katalog; valfri kodsökning via stdio |
| `03-llm-client/solution/python` | Verktygsresultat skickas tillbaka till en simulerad modell |
| `05-stdio-server/solution/python` | Fyra verktyg och ogiltiga argument |
| `06-http-streaming/solution/python` | Förlopp, routning och HTTP-huvuden |
| `10-advanced/code/python` | Verktygsdefinitioner, validering och klient |
| `11-simple-auth/code/basic/python` | Tokenverifiering och `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokensignering; ingen MCP-server |
| `11-simple-auth/solution/python` | Tokenverifiering och `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer-huvud, verktygslista och godkännandemetadata mot en lokal ersättare; ingen Azure |
| `samples/python` | Kalkylatorverktyg, division med noll och klient |

Vissa exempel delar hjälpkomponenter: de två autentiseringsexemplen använder samma
tokentester.
Kör båda sökvägarna i steg 2 så att du testar den gemensamma koden såväl som
kalkylatorn. Testsviten kompilerar också Python-kodsnuttar från utvalda lektioner
och kör testexemplet och Toolkit-kalkylatorn offline.

## Protokoll- och säkerhetskontroller

Upptäckt frågar en server vad den har stöd för. Klienter låser fast `mode="2026-07-28"`,
skickar en faktisk `server/discover` med
`client.session.send_discover("2026-07-28")`, validerar `DiscoverResult`och
antar den. I det här SDK:t returnerar `session.discover()` ensamt det syntetiska
cachelagrade resultat som installerats av det låsta läget. Automatisk återgång till äldre beteende och ett
syntetiskt resultat är inte bevis på stöd för den moderna varianten.
Andra tester granskar meddelandena direkt. De kontrollerar resultattype,
om resultat kan återanvändas, om upprepade verktygslistor behåller samma
ordning och om en version som inte stöds returnerar `-32022`.
Testerna omfattar verktygen, resurserna och resursmallarna. Dessa
servrar erbjuder inte prompts.

HTTP-kontrollerna kräver POST-anrop med matchande versionsmetadata/för metod/och namn, och utan
äldre initiering, sessionshuvuden eller fristående GET-ström.
Auktoriseringstesterna skiljer mellan saknade eller ogiltiga autentiseringsuppgifter (401)
och autentiseringsuppgifter utan behörighet för åtgärden (403). De
kontrollerar även signaturer, giltighetstid samt tokenens utfärdare och avsedda mottagare.
MRTR-testerna använder [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), en testserver för
begäran om indata, i stället för de borttagna Sampling-exemplen. De testar
verkliga anrop via stdio och HTTP, godkännande,/avböjande,/avbrytande, manipulering, utgången giltighetstid,
ändrade argument, avvisning av fortsättning mellan verktyg och anropare samt
identisk återuppspelning. Testet av autentiserat subjekt använder fortfarande den verkliga JWT
-verifieraren från autentiseringslösningen.

## Begränsningar

Testsviten testar inte någon verklig modellprovider, inloggning eller driftsättning.
Testfixturen lagrar poster i minnet; en omstart raderar dessa data.
Förseglat tillstånd hindrar inte identisk återuppspelning från att skapa ytterligare en
post. Ändringar i produktionsmiljö kräver beständig idempotens knuten till anroparen och
auktorisering för varje åtgärd. Fixturen är inte ett exempel på driftsättning.

Vidare läsning: [officiell SDK-testning](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
och [auktorisering](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontrollera din förståelse

Om ett test av modellklienten godkänns, vilken väg testade det? Den simulerade modellen
kan begära ett verktyg och få resultatet via en verklig MCP-klient och
server. Testet omfattade inte ditt aktiva providerkonto.

## Sammanfattning och nästa steg

Du kan använda de lokala kontrollerna för att testa verktyg, transporter och auktorisering
utan att skicka data till en provider. Gå tillbaka till
[Testning och felsökning](../../08-testing/README.md) för att utforma en egen kontroll.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->