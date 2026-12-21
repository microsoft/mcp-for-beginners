# Kör de illustrativa scenarierna

Den här lokala applikationen testar hämtning av referensmaterial för kundsupport,
hämtning av utbildningsfall inom hälso- och sjukvård samt finansiell aritmetik med hjälp av
det officiella MCP Python SDK. Alla testdata är påhittade. Den anropar ingen modell,
skickar inget ärende och kommer inte åt någon elektronisk patientjournal (EHR), fattar inget ekonomiskt
beslut och använder ingen extern tjänst.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är den lokala övningen för [Lärdomar från tidig användning](../../README.md).
Avsätt 10–15 minuter för att köra och granska den, utöver installation av Python och
nedladdning av beroenden.

Den överordnade lektionen förklarar stdio, JSON-RPC, scheman och andra MCP-termer.
I Python registrerar en dekorator en funktion med servern, och en Pydantic-
modell beskriver och validerar strukturerade data.

## Lärandemål

- Kör klienten och identifiera resultaten från dess tre syntetiska verktyg.
- Förklara varför den hämtade prompten inte i sig säkerställer mänsklig granskning.

## Krav

- Python 3.10 eller senare; exempelbasen är CPython `3.13.17`.
- `mcp==2.3.0`, låst i `requirements.txt`.
- `pytest==9.2.0` för tester, låst i `requirements-test.txt`.

SDK- och protokollversioner är separata.

## Installera och kör

Öppna en terminal i förvarets rotkatalog och gå sedan till exempelkatalogen:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

I PowerShell på Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

På macOS eller Linux går du till `07-LessonsfromEarlyAdoption/samples/python`,
använder du `python3` för att skapa miljön, kör `export PYTHONUNBUFFERED=1`och
ersätter `.\.venv\Scripts\python.exe` med `./.venv/bin/python`.
Inga autentiseringsuppgifter krävs. Klienten startar och stänger en stdio-
underprocess; den lämnar ingen nätverkstjänst som lyssnar.

Vid en lyckad körning skickar klienten ut JSON med följande värden, bland
andra fält:

| Fält | Förväntat värde |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Testkommandot bör avslutas med ett testresultat där ett positivt antal tester har godkänts och inga
fel förekommer. Klienten anropar de tre verktygen, läser resursen och hämtar
granskningsprompten under en körning; den anropar ingen modell.

Kör `server.py` direkt endast när du ansluter en stdio MCP-klient. Den väntar på
JSON-RPC på stdin och är inte ett interaktivt terminalprogram. Skriv aldrig ut
diagnostik till stdout, eftersom den strömmen bär protokollmeddelanden.

## Felsökning

- **Python hittas inte:** Installera Python och öppna terminalen igen; använd
  `python --version` (eller `python3 --version` på macOS/Linux) för att kontrollera det.
- **Ett beroende går inte att installera:** Kontrollera nätverksåtkomst och paketens
  tillgänglighet och kör sedan installationskommandot igen i exempelkatalogen. Filerna
  med krav låser direkta beroenden, men inte alla transitiva paket.
- **En modul hittas inte:** Kör både installations- och klientkommandona med
  den virtuella miljöns Python, inte systemtolken.
- **Servern verkar vänta:** Stoppa en direktstartad `server.py` med
  Ctrl+C och kör `client.py` i stället. Servern förväntar sig protokollmeddelanden på
  stdin, inte kommandon som skrivs in.
- **`server/discover` får en timeout:** Kontrollera att `PYTHONUNBUFFERED=1` är inställt i
  terminalen och försök köra klienten igen. Det är oklart om det hjälper: SDK:t
  skickar inte den variabeln till serverns underprocess, och timeouter har inträffat även
  när den varit inställd. Om problemet kvarstår, anteckna hela felmeddelandet, Python-versionen
  och installerade paketversioner. Olåsta transitive beroenden kan skilja sig åt
  mellan installationer.
- **Ett test misslyckas eller resultatet skiljer sig:** Kontrollera Python- och installerade SDK-
  versioner och läs det rapporterade felet.

## Läs implementationen

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registrerar verktyg, en resurs och en prompt med hjälp av
`MCPServer` dekoratorer. Pydantic-modeller skapar strukturerade scheman för verktygsutdata.
Pythons `Literal` typer begränsar support- och hälso- och sjukvårdsindata till specifika
värden; scheman med decimaltal som strängar begränsar finansiella indata. Servern returnerar
uttryckliga verktygsfel för ogiltiga indata. Verktygsannoteringar beskriver beteendet
men ger eller upprätthåller inte behörigheter.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) använder miljöns egen `sys.executable` för
underprocessen. I det här SDK:t tillhandahåller endast klientläget med låst version syntetisk identifiering,
så klienten skickar uttryckligen `server/discover`, validerar de returnerade versionerna
och använder det verkliga resultatet. Ingen cachad identifiering godtas som belägg.

[tester/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) omfattar båda supportämnena,
hälso- och sjukvårdsfallet, alla annonserade primitiver, exakta gränser för förlust och avrundning,
ogiltiga argument, saknad resurs- `-32602`, den dokumenterade
klienten, råa metadata för moderna resultat och ej stödda versioner `-32022`.

## Ursprung och begränsningar

Registreringen följer officiell källkod på
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Exempel på verktyg och resurs](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Exempel på prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Klientimplementation](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementation av identifiering och användning](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Domänens testdata och aritmetik är egna undervisningsexempel, inte kopierade från
kundimplementationer eller kliniska eller/finansiella modeller. Endast lokal stdio testades.
HTTP, autentisering, driftsättning, modellroutning, efterlevnad, externa
servrar och körning utanför Windows testades inte. SDK:ts äldre
kompatibilitet är varken inaktiverad eller täckt av dessa tester.

## Sammanfattning och nästa steg

Gå tillbaka till de [tre scenarierna](../../README.md#three-illustrative-scenarios)
och jämför beskrivningarna med resultatet. Exemplet hämtar syntetiska
data och en granskningsprompt; det säkerställer inte godkännande och anropar ingen modell. Prova sedan
kunskapskontrollen i den överordnade lektionen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->