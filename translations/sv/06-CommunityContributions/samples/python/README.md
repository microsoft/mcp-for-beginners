# Exempel på lokalt CSV-bidrag

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad tid:** 45–90 minuter, exklusive installation och
hämtning av beroenden.

Den här servern, skapad för kursplanen, använder det officiella Python-SDK:t för att demonstrera
ett användbart bidrag utan databas, modell, API-nyckel eller nätverkstjänst.
Den använder `mcp==2.3.0` och CPython `3.13.17`. SDK:ts lägsta Python-version
är 3.10; andra körmiljöer har inte validerats fullständigt för det här exemplet.

## Det här ska du göra

Kör en klient som startar en lokal server, hittar dess verktyg och ber det
sammanfatta, filtrera och konvertera CSV (text med kommaseparerade värden) . Ändra sedan
klientens filter och förutsäg resultatet. Du behöver grundläggande kunskaper om Python, JSON,
terminalen och MCP-verktygsanrop från
[kurslektionen för communityn](../../README.md).

Du behöver en lokal kopia av det här kodarkivet, CPython `3.13.17`, en terminal
och nätverksåtkomst för att installera de låsta paketen. Du behöver inget konto eller någon API-nyckel.
Använd syntetiska data: lägg inte in personliga eller konfidentiella CSV-data i
exempelkod, offentliga ärenden eller loggar.

## Konfigurera och kör

Gå till exempelkatalogen från kodarkivets rot och skapa en isolerad
Python-miljö. Paketinstallationen kräver nätverksåtkomst, men det gör inte körningen av
exemplet.

I Windows PowerShell, med den valda CPython-versionen på `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

På macOS eller Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Kontrollera versionsutdata innan du fortsätter. Testerna och klienten har körts på
Linux med CPython `3.13.17`. De exakta stegen för att skapa en ny virtuell miljö och
CPython `3.13.17` på macOS och Windows är **INTE VERIFIERADE** eftersom de inte
har körts. På Windows med CPython `3.13.14`förekom tillfälliga tidsgränsöverskridanden vid verktygsidentifiering och
avstängning; de behöver inte innebära att något är fel med konfigurationen.
För enbart körning installerar du `requirements.txt` i stället; testkommandot
kräver `requirements-test.txt`.

Klienten startar `csv_server.py` med samma tolk, skickar faktiska
`server/discover`, kontrollerar och använder resultatet, listar verktyget och anropar alla
tre åtgärder. Den låser fast den moderna versionen; den återgår inte till en
äldre initieringshandskakning. Fel vidarebefordras i stället för att skrivas ut
som lyckade resultat. Servern skriver endast protokollmeddelanden till stdout;
SDK-diagnostik skrivs till stderr.

JSON-utdata innehåller `protocol: "2026-07-28"`, ett verktyg med namnet
`csv_processor`, en sammanfattning med `rowCount: 2`, ett filter som returnerar Grace i
New York samt två konverterade poster. `supported_versions` är den faktiska
lista som servern annonserar, inte ett hårdkodat antagande om att den bara stöder
en enda version.

## Prova ett annat filter

1. Öppna `client.py` i en textredigerare. Leta reda på `filter_value="York"` och ändra
   `York` till `London`. Spara filen.
2. Kör klienten igen från exempelkatalogen med samma tolk:
   `.\.venv\Scripts\python.exe client.py` i PowerShell eller
   `.venv/bin/python client.py` på macOS/och Linux.
3. I `results.filter`ska `filteredRowCount` vara `1` och `data` vara
   innehålla Ada i London i stället för Grace i New York. Sammanfattningen och
   konverteringen ska fortfarande innehålla båda posterna.
4. Ändra `London` tillbaka till `York` och spara. Kör klienten och testerna igen för att
   återställa och verifiera det ursprungliga exemplet.

Varför matchade filtret London? Det kontrollerar om filtervärdet förekommer
som en skiftlägeskänslig, bokstavlig delsträng i fältet `city` .

## Felsökning

- **Python-versionen skiljer sig eller kommandot hittas inte:** Installera CPython
  `3.13.17` och se till att den versionsmärkta tolken finns i terminalens sökväg.
  Återskapa den virtuella miljön med den tolken.
- **Paketinstallationen misslyckas:** Kontrollera nätverksåtkomsten och kör installationskommandot
  igen från den här katalogen. Testberoendena installerar också SDK:t.
- **`No module named mcp` eller `pytest`:** använd Python i den virtuella miljön
  som visas ovan och installera `requirements-test.txt` i den miljön.
- **`server/discover` överskrider tidsgränsen:** Kontrollera att den virtuella miljön använder den
  dokumenterade Python-versionen och de dokumenterade beroendena, och försök sedan igen. Klienten väntar
  tio sekunder på ett svar; en långsam serverstart kan överskrida den gränsen.
- **Ett fel om CSV-rubriker eller radbredd:** Använd unika, icke-tomma rubriker
  och samma antal fält i varje rad. Se begränsningarna nedan.
- **Klienten eller testerna misslyckas efter filterexperimentet:** Återställ `York` i
  `client.py`; testet av den dokumenterade klienten förväntar sig det ursprungliga exemplet.

## Verktygskontrakt

Alla anrop kräver `csv_data` (CSV-text) och `operation`.

| Åtgärd | Ytterligare argument | Strukturerat resultat |
| --- | --- | --- |
| `summary` | Inga | Kolumner, antal, de fem första exempelraderna |
| `filter` | `filter_column`, `filter_value` | Antal och matchande poster |
| `convert` | Inga | `columns`, `rowCount`, alla rader i `data` |

Sammanfattningsfält är `columns`, `columnCount`, `rowCount`, och `sampleRows`.
Filterfält är `originalRowCount`, `filteredRowCount`, och `data`.

Filtreringen använder en skiftlägeskänslig **bokstavlig delsträng** som matchning, inte ett reguljärt
uttryck. Ett tomt filtervärde matchar varje rad. Filterargument för
andra åtgärder ger fel. Konverteringen bevarar värden som strängar,
även identifierare som `"001"`. En CSV-fil som bara innehåller rubriker är giltig och returnerar
inga datarader.

Servern accepterar högst 16 384 UTF-8-byte, 100 datarader och 32 kolumner.
Rubriker måste vara icke-tomma och unika, och varje post måste ha samma bredd
som rubrikerna. Citerade kommatecken och radbrytningar stöds. Tomma poster utan fält
avvisas som felaktig bredd. Saknade indata, åtgärder som inte stöds,
felaktig CSV och överskridna begränsningar ger synliga felresultat från verktyget.

Servern accepterar inte URL:er, öppnar inte filer, utvärderar inte formler och härleder inte
numeriska datatyper. Konverteringen returnerar JSON-kompatibla poster; den
exporterar inte ett kalkylblad. Detta är begränsningar på applikationsnivå, inte begränsningar för transportnivåns
meddelandestorlek eller anropsfrekvens. En värd bör fortfarande begränsa inkommande meddelanden,
samtidighet och de totala processresurserna. Den här lokala övningen
demonstrerar inte fjärrdistribution via HTTP, autentisering, publicering i register
eller integrering med värdens gränssnitt.

## Tester

`python -m pytest -q` testar det installerade officiella SDK:t med verkliga underprocesser och
stdio, inte en simulerad transport. Testerna omfattar identifiering, det genererade indataschemat,
alla tre åtgärderna, bokstavlig filtrering, citerade fält, bevarade
strängvärden, tomma resultat, felaktig indata, exakta begränsningar och överträdelser
av begränsningar samt den dokumenterade klienten. Ett test av råa protokollmeddelanden verifierar moderna
metadata, fullständiga resultatomslag och avvisning av versioner som inte stöds
utan att skicka `initialize`.

Det finns inget kompilerings- eller/byggsteg för dessa Python-källfiler. Installation,
importer, tester och en körning av klienten från början till slut är de relevanta körbara
kontrollerna; detta är inte en paketerad distributionsbyggnad.

## Referenser

CSV-funktionaliteten är kursplansspecifik kod, inte ett inbyggt MCP-standardbibliotek.
Utforska SDK-API:erna som används här:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, scheman som härleds från typer och det officiella paketnamnet.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  verktygsregistrering och serverkörning via stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` för synliga applikationsfel.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  klientläge med fastlåst version och typad identifiering/listnings-/och anropsresultat.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` och `adopt`.

Protokollreferens:
[MCP-versionering och kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Viktigaste slutsatserna

Klienten hittar ett lokalt verktyg och anropar det med CSV-text. Servern
returnerar strukturerade resultat, bevarar strängar och avvisar ogiltig indata.

## Nästa steg

Gå tillbaka till [kurslektionen för communityn](../../README.md), eller fortsätt till
[Lärdomar från tidig användning](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->