# MCP-server för väder

Lär dig om typade verktyg, resurser och promptar.
Den här lektionen är avsedd för [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd CPython **3.13.17**, MCP SDK **2.3.0**, valfria debugpy **1.8.22**,
och valfria Inspector **2.18.0**. Väderdata är en deterministisk testfixtur,
inte en aktuell prognos; inget externt väderkonto behövs.

Det här är det körbara komplementet till [Lab 3](../../README.md). Ett verktyg utför
vädersökningen, en resurs beskriver testfixturen och en prompt tillhandahåller en
återanvändbar begäran till en modell.

## Installera och kör

Från den här katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Låt servern fortsätta köras. Dess slutpunkt är `http://127.0.0.1:3001/mcp`.
För stdio i stället kör du `& $python .\src\__init__.py stdio` via en MCP
klient; stdout är reserverat för protokollmeddelanden. Stoppa HTTP-servern med
Ctrl+C när du är klar.

För uv anger du `UV_PROJECT_ENVIRONMENT` till en kort, dedikerad sökväg, till exempel
`$env:TEMP\mcp10-weather-uv`. Om du vill använda den incheckade transitiva låsningen kör du
`uv sync --frozen --extra dev
--python 3.13.17`, och sedan `uv run --frozen python src/__init__.py http`.
Se [modulens installations- och plattformsanteckningar](../../../README.md#install-and-test-the-complete-module).

## Öva på alla funktioner

Följ [den gemensamma Inspector-konfigurationen](../../../inspector/README.md) i stället för att
installera det gamla beroendepaketet för Inspector 2.0. Det är valfritt och ingår inte
i serverns körningsberoenden.

| Åtgärd | Indata | Förväntat resultat |
| --- | --- | --- |
| `server/discover` | Inga argument | Innehåller `2026-07-28` samt serveridentitet |
| `tools/list` | Inga argument | `get_weather` med indata- och utdatascheman |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`och en källa med syntetiska data |
| `resources/read` | `weather://guide` | Beskriver testfixturdata |
| `prompts/get` | `weather_report`, Seattle | Förbehåll om syntetiska data |

Lista resurser och promptar innan du läser dem. Tomma platser ger ett
verktygsresultat med `isError: true`; saknade resurser ger JSON-RPC-felet
`-32602`. SDK:t tillhandahåller obligatoriska `resultType`, identitetsmetadata och
cachetips utan anpassad serialisering av protokollet.

För Agent Builder lägger du manuellt till den lokala Streamable HTTP-slutpunkten och
väljer en tillgänglig distribution som du själv har. Ingen `.aitk` konfiguration eller automatisk
anslutning tillhandahålls. En molnbaserad agent kan inte komma åt din loopback-server.

## Felsök och testa

Stoppa den befintliga lyssnaren, välj den här miljön i VS Code och starta:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Anslut Python Debugger till `127.0.0.1:5678`, sätt en brytpunkt i `get_weather`,
och anslut Inspector separat. Det finns ingen förkonfigurerad sammansatt startprofil. För automatiserad validering installerar du
profil. För automatiserad validering installerar du
[testmiljön i modulens rotkatalog](../../../README.md#install-and-test-the-complete-module),
och kör sedan från modulens katalog:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testerna täcker väderverktyget, resursen och prompten via det riktiga SDK:t.
Visuell felsökning och anslutningar till Agent Builder måste kontrolleras interaktivt.

## Konfigurera HTTP på ett säkert sätt

Ange `PORT` före uppstart för att välja en annan port, och uppdatera klientens URL.
Servern accepterar endast motsvarande loopback-Host/Origin. Den har ingen
autentisering: exponera den inte via en tunnel eller bind den till en offentlig adress.
Information om auktorisering, TLS, isolering och behörigheter per användare i produktion finns i
den [driftsättningsgränsen](../../../README.md#connect-and-deploy-safely).

## Felsökning

- Om lyssnaren inte kan starta eftersom port 3001 är upptagen stoppar du den andra
  servern eller anger `PORT` och uppdaterar klientens URL.
- Om Inspector inte kan ansluta kontrollerar du att servern körs och att du har
  valt HTTP för loopback-URL:en eller stdio för Python-kommandot.
- Om ett verktyg rapporterar en ogiltig plats anger du en icke-tom sträng på högst
  120 tecken. En saknad resurs är ett protokollfel, inte väderdata.

Gå tillbaka till [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->