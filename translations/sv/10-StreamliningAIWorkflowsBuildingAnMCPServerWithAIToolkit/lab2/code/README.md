# Exempel på webbläsaragent

Använd CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, och valfri debugpy **1.8.22**.
Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Servern använder Playwright direkt i stället för att starta en extern, opinnad
MCP-server.

Det här är det körbara komplementet till [Labb 2](../README.md). Den startar en MCP-
server för en medföljande sida och en klient som anropar dess enda skrivskyddade verktyg.
Installera Python 3.13.17 innan du kör kommandona nedan.

## Installera och kör

Från den här katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Standardalternativet utan autentiseringsuppgifter använder stdio. Det identifierar uttryckligen servern,
skriver ut protokoll `2026-07-28`och returnerar en sammanfattning av sidan med titel
`MCP browser lesson` och tre rubriker. Chromium navigerar
`https://lesson.invalid/`men Playwright hämtar den begäran från
`lesson.html`; alla andra nätverksbegäranden avbryts.

För uv anger du `UV_PROJECT_ENVIRONMENT` till den korta, dedikerade sökvägen
`$env:TEMP\mcp10-browser-uv` innan synkroniseringen. Kör dessa kommandon:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Se
[modulens installations- och plattformsanteckningar](../../README.md#install-and-test-the-complete-module).

## Använd Streamable HTTP

I en terminal går du tillbaka till den här exempelkatalogen och anger `$python` till den
tolk som tillhör miljön du skapade. För pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

För uv anger du samma sökväg för projektmiljön som du använde för `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Starta servern:

```powershell
& $python .\browser_server.py http
```

I en andra terminal går du tillbaka till den här exempelkatalogen och anger `$python` till
tolken som tillhör miljön du skapade. För pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

För uv anger du samma sökväg för projektmiljön som du använde för `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Starta sedan klienten med endera miljön:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ändrar lyssnaren och Host-/Origin-tillåtelselistan tillsammans. Uppdatera
klientens URL också. Servern binds endast till loopback; exponera inte den här
oautentiserade utbildningsservern offentligt. Stoppa den med Ctrl+C när du är klar.

## Valfri inferens med Microsoft Foundry

Använd en befintlig verktygskompatibel distribution. Slutpunkten måste vara resursens HTTPS-
bas-URL, inte en projekt-URL eller en URL som redan slutar på `/openai/v1/`.
Ange autentiseringsuppgifter i terminalen eller i en godkänd hemlighetshanterare, aldrig i käll-
kod. Till exempel:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Detta aktiverar betald inferens. Klienten anropar
[v1 API för chattkompletteringar](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
med distributionsnamnet, asynkrona anrop, inga automatiska inferensåterförsök
och en begränsad verktygsslinga. Den använder inte MCP Sampling eller en utfasad GitHub Models-
slutpunkt. Rapportera leverantörsfel i stället för att ersätta saknade autentiseringsuppgifter
eller otillgängliga distributioner med en hårdkodad modell.

## Inspektera, felsök och testa

Använd [de delade Inspector-instruktionerna](../../inspector/README.md) med
`browser_server.py stdio` eller HTTP-slutpunkten. Anropa `inspect_lesson_page`
med `{}`. Saknad Chromium ger ett verktygsfel: kör installationskommandot för webbläsaren
i stället för att anta att en systemwebbläsare är kompatibel.

För Python-brytpunkter väljer du den här virtuella miljön i VS Code och
startar skriptet via Python Debugger eller kör:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Anslut felsökaren till port 5678 och anslut klienten separat.
Ingen förkonfigurerad Toolkit-felsökningsprofil ingår.

För alla tester skapar du [valideringsmiljön i modulens rotkatalog](../../README.md#install-and-test-the-complete-module),
och kör sedan från modulkatalogen:

```powershell
& $python -m pytest -q tests
```

Detta täcker faktisk webbläsarkörning, modern stdio-/HTTP-identifiering och tråd-
metadata, typade verktygsmeddelanden från leverantören och ogiltiga leverantörsanrop. Live-
inferens med Foundry och visuella värdar kräver separat interaktiv validering.

## Felsökning

- Om webbläsarverktyget rapporterar att Chromium saknas kör du
  `& $python -m playwright install chromium` i samma miljö.
- Om HTTP inte ansluter startar du servern först, kontrollerar URL och port
  och stoppar eventuell annan server som använder porten.
- Om `server/discover` får timeout kontrollerar du den valda Python-versionen och
  miljön och letar efter serverfel. En timeout innebär att identifieringen inte
  slutfördes; betrakta det inte som en lyckad körning och använd inte i tysthet ett äldre
  protokoll. Om stdio fortfarande inte är tillgängligt kan du prova de lokala
  [stegen för Streamable HTTP](#use-streamable-http) i stället.
- Om `--model` rapporterar att miljövariabler saknas anger du de tre
  `AZURE_OPENAI_...` värdena som beskrivs ovan. Kontrollera åtkomsten till distributionen och
  leverantörens felinformation i stället för att lägga autentiseringsuppgifter i källfiler.

Gå tillbaka till [Labb 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->