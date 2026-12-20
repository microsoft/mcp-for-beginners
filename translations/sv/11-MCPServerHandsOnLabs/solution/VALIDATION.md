# Valideringsunderlag

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valideringsdatum: **2026-12-03 UTC**. Miljö: Windows x64, isolerad
**CPython 3.13.17** virtuell miljö, officiella **mcp 2.3.0**.

## Återskapa kontrollerna

Från `11-MCPServerHandsOnLabs/solution`, använd:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Den virtuella miljön skapades med den valda CPython 3.13.17-
tolken. Beroenden installerades utan problem med vanlig pip och
certifikatverifiering efter att TLS-handskakningen för paketnedladdning med uv misslyckades.
Inga globala paket eller flaggor för att kringgå TLS användes.

## Observerade resultat

| Kontroll | Resultat och avgränsning |
| --- | --- |
| Återställning av beroenden | GODKÄNT i en ny isolerad miljö med de låsta kraven |
| Standardtestsvit med pytest | GODKÄNT: **39 godkända, 1 överhoppat**, med varningar behandlade som fel (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); inga SDK-föråldringsvarningar återstår |
| Beroendekonsistens | GODKÄNT: `python -m pip check` rapporterar inga trasiga krav |
| Python-kompilering | GODKÄNT: källkod och tester för runtime kompileras |
| Markdown-lintning | GODKÄNT: markdownlint-cli2 0.24.2, 17 Markdown-filer, inga problem; långa tabell-/kodrader undantas genom modulens avgränsade konfiguration |
| PowerShell-exempel | GODKÄNT: alla PowerShell-kodblock parsades med den inbyggda PowerShell-parsern; externa kommandon kördes inte enbart för att de kunde parsas |
| Officiell SDK-verktygsroutning | GODKÄNT för alla fem verktyg, båda söklägena, validering, nekade lagringsplatser, avbrytning och beroendefelsfall; uttrycklig wire-discovery verifierar/att serversvaret används och att den valda versionen bekräftas |
| Stdio JSON-RPC | GODKÄNT: discovery, obligatoriska resultattyper, fel för version som inte stöds `-32022`, fel för saknad resurs `-32602`, MRTR, operatörsloggning till stderr och ingen protokolloggnotifiering även när `logLevel` anges |
| Databasgräns | GODKÄNT med injicerad pool: transaktionslokalt tenant-sammanhang, bundna SQL-värden, återställning/och frigöring vid fel och avbrytning |
| Leverantörsgräns | GODKÄNT med riktig HTTP-klient och injicerad transport: distribution, omfattning, begärandekropp, vektorvalidering och redigerade fel |
| Dokumentexempel | Python-källkodsutdrag och SQL-/konfigurationssyntaxens/formatkontroller körs i standardtestsviten med pytest; dessa är inte körningar mot externa tjänster |
| Inspector 2.17.0 | GODKÄNT: moderna `tools/list` och `tools/call` för alla fem verktyg mot den riktiga stdio-appen/routern med externa beroenden enbart för testning |

Inspector byggdes från den officiella 2.17.0-versionens källkod vid
`2069a1a4d8c777360621f4c90c04017012bd5fae`, med Node.js **26.14.0**.
Detta är **interoperabilitetsbevis från ett bygge av källkoden**, och inte ett påstående om att den
publicerade npm-artefakten installerades. CLI-anropet använde appens Python-
tolk och
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, och
`--connect-timeout 15000`. Varje verktyg anropades sedan med `--method tools/call`,
dess `--tool-name`, och uttryckliga `--tool-args-json`.

SDK:t markerar sin hjälpfunktion för loggnotifieringar som föråldrad (SEP-2577).
Applikationen anropar den inte längre: rapportverktyget loggar ett sanerat radantal
via Pythons `logging` modul till stderr. Före den här ändringen
genererade testsviten fyra `MCPDeprecationWarning` meddelanden från hjälpfunktionsanropet; nu klarar den testerna utan problem när
varningar behandlas som fel. Stdio-wire-testet verifierar
att ingen `notifications/message` skickas även när en begäran innehåller
`io.modelcontextprotocol/logLevel`, att stderr-raden visas och att ingen
bestående ändring av loggnivån görs.

### Omvalidering av loggningsändringen 2026-12-04

Testsviten kördes om 2026-12-04 UTC med CPython 3.13.17 och de låsta
`mcp 2.3.0`. `httpx2` beroendena löstes till **2.16.2** i stället för den låsta
**2.17.0**: det tillgängliga paketindexet stannade vid 2.16.2 och TLS-handskakningen misslyckades för PyPI-filens
värd från den maskinen. `mcp 2.3.0` kräver endast
`httpx2>=2.10.0`, men den exakta **låsningen till 2.17.0 är OBESTYRKT** här. Inga
flaggor för att kringgå TLS eller globala installationer användes. Inspector **kördes** inte om för
den här loggningsändringen; Inspector-underlaget ovan är från före ändringen.

## Regressionstest för discovery i fast läge

SDK 2.3.0 förladdar syntetisk discovery för `Client(mode="2026-07-28")`;
`session.discover()` och kan returnera den utan att skicka en begäran. Exemplet och
protokolltesterna anropar nu `send_discover("2026-07-28")`, validerar råsvaret
som `DiscoverResult`, använder det och kontrollerar `session.protocol_version`.

Det nya regressionstestet för exempelprogrammets startpunkt misslyckades med den ursprungliga klienten:
det observerade ingen discovery-begäran. Det godkänns med den korrigerade klienten genom
riktig SDK-routning. Fokuserade kontroller av protokoll, stdio och dokumentation gav
**24 godkända** (vid den tidpunkten, med fyra varningar från SDK:ets logghjälpfunktion, som sedan har tagits bort):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Hela testsviten kördes om med resultatet ovan. Det tidigare Inspector-underlaget
är fortfarande fristående; Inspector kördes inte om för den här korrigeringen av Python-klienten.

## Uttryckligen overifierat

- **PostgreSQL i drift/pgvector/RLS:** ingen konfigurerad testdatabas med testdata.
  `test_live_database.py` hoppar uttryckligen över utan `TEST_DATABASE_URL`.
  Mockar och SQL-parsern räknas inte som bevis för RLS.
- **Foundry:** ingen aktiv slutpunkt, distribution eller Azure-autentiseringsuppgift; verklig inläsning,
  leverantörsauktorisering, likhetskvalitet, latens och kvotbeteende är overifierade.
- **VS Code:** ingen skrivbordsinteraktion eller test av interoperabilitet med en exakt värdversion.
- **Containrar:** ingen Docker-byggning/körd eller basavbildningens/plattform validerad.
- **Moln:** ingen Azure-distribution eller test av HTTP-auktoriseringsserverns/gateway,
  PostgreSQL-HA-/växling, mottagning i Application Insights eller mätning av molnkostnader.
- **Belastning/säkerhetskopia:** inget prestandatest i produktionsskala eller test av återställning från en aktiv säkerhetskopia./test.

Det här är externa acceptanstester med tydliga förutsättningar, inte skäl
att låta den körbara MCP-appen använda ett äldre protokoll. Lektionens
[källkarta/skiljer](../README.md) implementering från handledt arbete för
operatörer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->