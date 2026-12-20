# Dokumentationssökning och studieplaner med MCP

Använd det officiella MCP Python SDK för att söka i dokumentation och skapa en
studieplan vecka för vecka. Båda kommandoradsscenarierna körs som standard mot en riktig lokal
MCP-server, utan autentiseringsuppgifter eller nätverksåtkomst efter installationen.
Samma klienter stöder fjärranslutna Streamable HTTP-slutpunkter.

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här lösningen stöder [dokumentationsfallet](../../README.md), en
övning på mellannivå som beräknas ta 45–90 minuter, exklusive installation. Genomför
den [klientintroduktionen](../../../../03-GettingStarted/02-client/README.md)
först. Klienten begär en sökning och den lokala servern tillhandahåller en liten,
utvald uppsättning referenser. Genomgången nedan ansluter till den lokala servern
via Streamable HTTP med `--server`. Utan `--server` (eller med
`--server demo`), startar klienten den lokala servern och kommunicerar via
standardinmatning och standardutmatning (stdio) i stället.

## Förutsättningar och installation

Använd Python 3.10 eller senare. Det här exemplet testades med Python 3.13.17 och
`mcp==2.3.0`. Från den här katalogen:

```shell
python -m venv .venv
```

Aktivera miljön:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Ingen Azure OpenAI-modell, inga Azure-autentiseringsuppgifter och ingen betald distribution krävs.

## Starta offlineservern

Starta demon från den här katalogen i en aktiverad terminal, med loopback som värd:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Låt den fortsätta köras under övningarna och kör klientkommandona nedan i en
andra aktiverad terminal i samma katalog. Stoppa servern med Ctrl+C
när du är klar. Loopback accepterar endast anslutningar från din dator; den här demon
har ingen autentisering och är inte en produktionsdistribution.

## Scenario 1: Sök i dokumentation

Kör en interaktiv sökning:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Ange `Azure Functions`, `Key Vault`, eller `MCP`; ange `exit` eller `quit` för att avsluta.
För en reproducerbar enstaka sökning:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Servern `demo_server.py` exponerar verktyget `microsoft_docs_search` med
`MCPServer`. Det söker i en liten utvald referensuppsättning och märker
varje svar `OFFLINE DEMO`; det låtsas inte hämta aktuellt innehåll från Learn.
Ett ämne som inte matchar ger meddelandet ”Inga lokala referenser matchar”.
För kommandot med en enda sökning kan du förvänta dig `MCP 2026-07-28: server discovery verified.`
och ett `OFFLINE DEMO` resultat som innehåller URL:en till översikten över Azure Functions.

## Scenario 2: Skapa en studieplan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Utelämna argumenten för att ange ämne och tidslängd interaktivt. Tidslängden
begränsas till 1–12 veckor för att begränsa fjärrbegäranden. Klienten söker efter
grunderna under vecka 1, självstudier under mellanliggande veckor och en projekt/genomgång under
den sista veckan. En plan på en vecka börjar med grunderna.

Utdata innehåller ett avsnitt per vecka och verktygets dokumentationsinnehåll,
inklusive eventuella käll-URL:er. Det här är en deterministisk, sökbaserad plan, **inte**
ett LLM-genererat svar eller en verifierad certifieringskursplan. Resultaten kan överlappa
mellan veckorna; offlinedemon har avsiktligt bara några få referenser. Granska
källorna och anpassa övningarna efter dina inlärningsmål.
Kontrollera att kommandot ovan innehåller `# Study plan: Azure Functions` och avsnitt
`## Week 1` till och med `## Week 4`. Ett värde på noll veckor avvisas innan anslutning.

## Felsökning

- **`No module named mcp`:** Aktivera den virtuella miljön och kör om
  installationskommandona ovan med samma `python` körbara fil.
- **Aktivering blockeras i PowerShell:** Kör den virtuella miljöns
  tolk direkt med `-m pip` för installationen och för både server-
  och klientkommandona ovan, och ersätt `python` med `.\.venv\Scripts\python.exe`.
- **Inga lokala referenser matchar:** Prova `Azure Functions`, `Key Vault`, eller `MCP`.
  Offlinedemon söker inte efter godtyckliga ämnen.
- **Fjärridentifieringen misslyckas:** Kontrollera URL:en och leverantörens versioner som stöds.
  Använd endast `--legacy-server` avsiktligt för en äldre slutpunkt; det
  bevisar inte stöd för det aktuella protokollet.
- **Sökverktyget saknas:** Kontrollera att den valda servern exponerar
  `microsoft_docs_search`; alla MCP-servrar tillhandahåller inte det verktyget.
- **Identifiering via lokal stdio får tidsgränsöverskridande:** På Windows med Python 3.13.14 och
  `mcp==2.3.0`överskreds tidsgränsen för standarddemon under `server/discover` i en
  miljö. Om du ställde in `$env:PYTHONUNBUFFERED = "1"` i PowerShell lyckades vissa stdio-anrop
  i den miljön, men det eliminerade inte alla
  tidsgränsöverskridanden. Använd [HTTP-servern på loopback](#start-the-offline-server) i stället
  om ett anrop fortfarande misslyckas. Resultaten kan skilja sig åt med andra konfigurationer.

## Moderna fjärrservrar

Välj en egen modern slutpunkt med `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Den [offlineservern](#start-the-offline-server) ovan är ett exempel. Låt den vara
bunden till loopback; den har ingen autentisering.

Klienten använder **MCP 2026-07-28** uttryckligen. Den skickar `server/discover`,
validerar serverns `supportedVersions`, använder det resultatet, listar verktyg och
anropar sedan `microsoft_docs_search`. SDK:ns datumläge kan enbart initiera identifiering lokalt, så
det uttryckliga `send_discover` är viktigt när du kontrollerar en server.
Det finns ingen modern `initialize` handskakning. SDK:t tillhandahåller metadata per begäran
och HTTP-routningshuvuden, inklusive `Mcp-Method` och `Mcp-Name` för verktygsanrop.

En avvisad identifiering avslutas med en process som returnerar en kod som inte är noll. Klienten
byter aldrig automatiskt till en äldre version. Textinnehåll antas inte vara JSON; resultat som endast innehåller strukturerat innehåll
serialiseras, och verktygsfel, tomma resultat och innehåll som inte är text och inte stöds
leder uttryckligen till fel i stället för att ge en studieplan som verkar lyckad.

## Microsoft Learn: Uttrycklig interoperabilitet med äldre versioner

Den **3 december 2026**, returnerade en verklig SDK-begäran till
`https://learn.microsoft.com/api/mcp` resultat
`Method 'server/discover' is not available.` för livesökning och en tvåveckorsplan
lyckades endast med uttrycklig interoperabilitet med äldre versioner, och förhandlade fram **2025-06-18**.
Det är inte ett bevis på att den externa tjänsten stöder MCP 2026-07-28.

De [trådobservationerna från 5 december](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
visar fortfarande det moderna identifieringsfelet och en separat katalog för den äldre handskakningen/med
listning. De observerade återigen 2025-06-18, utan att anropa något verktyg. Dessa daterade
registreringar kompletterar observationen från 3 december, men ersätter den inte.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Det här är skrivskyddade nätverksanrop. `--legacy-server` skriver ut den faktiska förhandlade
versionen till stderr och kräver en uttryckligen vald slutpunkt. Använd den endast när
du avser att testa en äldre extern server, inte för att intyga stöd för den moderna versionen.
Ta bort flaggan och kör den strikta identifieringskontrollen igen när leverantören uppgraderar.
Ingen API-nyckel eller Azure-konto behövs för dessa Learn-sökningar.

## Reproducerbar offlinevalidering

Från arkivets rotkatalog, efter installation av kraven för det här exemplet:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Testerna startar faktiska `MCPServer` instanser, använder det installerade `Client`och
matar endast in utdata från dokumentationsleverantören. HTTP-testerna granskar faktiska begäranden
som skickas via loopback: identifiering, verktygslistning/och anrop, versionsmetadata,
`Mcp-Method`, `Mcp-Name`samt avsaknad av en initieringshandskakning eller sessionsrubrik
. De testar även CLI-underprocesserna, stdio-standardläget, veckoinnehåll,
indatabegränsningar och felpropagering. De kontaktar inte molntjänster.

Offlinetesterna fastställer inte att VS Code, autentiserade leverantörer eller
molndistributioner från tredje part stöder den avsedda versionen.

## Scenario 3: Dokumentation i redigeraren

Information om den inbyggda Copilot-konfigurationen finns i `mcpServers` exemplet i
[genomgången i redigeraren](../scenario3/README.md). Den medföljande
[konfigurationsfilen](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) använder det redigerarhanterade `servers`
formatet enbart för kompatibilitet med befintliga lokala testmiljöer; använd det inte som en inbyggd
konfiguration i `.mcp.json`arbetsytans rotkatalog. VS Code hanterar sin egen protokollkompatibilitet, så
konfigurationen i sig bekräftar inte stöd för den avsedda versionen.

## Källor

- [Officiellt Python SDK på v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Klientimplementation](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementation av sessionsidentifiering](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionshantering för MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)

## Nästa steg

Gå tillbaka till [fallstudien](../../README.md#check-your-understanding) för att jämföra
lokala och fjärrbaserade sökningar, eller prova den valfria [VS Code-grenen](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->