# Voorbeeld van een browseragent

Gebruik CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, en optioneel debugpy **1.8.22**.
Deze les richt zich op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De server gebruikt Playwright rechtstreeks in plaats van een externe MCP-server met een niet-vastgepinde versie te
starten.

Dit is de uitvoerbare begeleidende versie van [Lab 2](../README.md). Het start een MCP
server voor een meegeleverde pagina en een client die de enige alleen-lezen-tool aanroept.
Installeer Python 3.13.17 voordat je de onderstaande opdrachten uitvoert.

## Installeren en uitvoeren

Voer vanuit deze map in PowerShell het volgende uit:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

De standaardconfiguratie zonder referenties gebruikt stdio. Deze ontdekt de server expliciet,
drukt de protocolversie af `2026-07-28`, en retourneert een paginasamenvatting met de titel
`MCP browser lesson` en drie koppen. Chromium navigeert naar
`https://lesson.invalid/`, maar Playwright handelt dat verzoek af vanuit
`lesson.html`; elk ander netwerkverzoek wordt afgebroken.

Stel voor uv `UV_PROJECT_ENVIRONMENT` in op het korte, speciaal daarvoor bedoelde pad
`$env:TEMP\mcp10-browser-uv` voordat je synchroniseert. Voer deze opdrachten uit:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Bekijk de
[installatie- en platformnotities van de module](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP gebruiken

Ga in een terminal terug naar de map van dit voorbeeld en stel `$python` in op de
interpreter voor de omgeving die je hebt gemaakt. Voor pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Stel voor uv de projectomgeving in op hetzelfde pad dat je hebt gebruikt voor `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start de server:

```powershell
& $python .\browser_server.py http
```

Ga in een tweede terminal terug naar de map van dit voorbeeld en stel `$python` in op
de interpreter voor de omgeving die je hebt gemaakt. Voor pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Stel voor uv de projectomgeving in op hetzelfde pad dat je hebt gebruikt voor `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start vervolgens de client met een van beide omgevingen:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` wijzigt tegelijk de listener en de Host-/allowlist voor Origin. Werk ook de
client-URL bij. De server bindt alleen aan loopback; stel deze niet openbaar bloot. Deze
niet-geverifieerde onderwijsserver stop je met Ctrl+C wanneer je klaar bent.

## Optionele inferentie met Microsoft Foundry

Gebruik een bestaande implementatie die tools ondersteunt. Het endpoint moet de HTTPS-
basis-URL van de resource zijn, geen project-URL of een URL die al eindigt op `/openai/v1/`.
Stel referenties in via je terminal of een goedgekeurde secretmanager, nooit in broncode
beheer. Bijvoorbeeld:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Hiermee kies je voor betaalde inferentie. De client roept de
[v1 chat-completions-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
aan met de naam van je implementatie, asynchrone aanroepen, zonder automatische inferentieherhalingen,
en een begrensde tool-loop. De client gebruikt geen MCP Sampling of een verouderd GitHub Models-
endpoint. Meld providerfouten in plaats van ontbrekende referenties
of niet-beschikbare implementaties te vervangen door een hardcoded model.

## Inspecteren, debuggen en testen

Gebruik de [gedeelde Inspector-instructies](../../inspector/README.md) met
`browser_server.py stdio` of het HTTP-endpoint. Roep `inspect_lesson_page`
aan met `{}`. Als Chromium ontbreekt, geeft de tool een fout: voer de browserinstallatieopdracht uit
in plaats van aan te nemen dat een systeembrowser compatibel is.

Selecteer voor Python-breakpoints deze virtuele omgeving in VS Code en
start het script via Python Debugger, of voer het volgende uit:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Koppel de debugger aan poort 5678 en verbind de client afzonderlijk.
Er is geen vooraf geconfigureerd Toolkit-debugprofiel opgenomen.

Maak voor alle tests de [validatieomgeving in de hoofdmap van de module](../../README.md#install-and-test-the-complete-module),
en voer vervolgens vanuit de modulemap het volgende uit:

```powershell
& $python -m pytest -q tests
```

Dit test echte browseruitvoering, moderne stdio-/HTTP-discovery en wire
metadata, getypeerde toolberichten van providers en ongeldige provideraanroepen. Live
Foundry-inferentie en visuele hosts vereisen afzonderlijke interactieve validatie.

## Probleemoplossing

- Als de browsertool meldt dat Chromium ontbreekt, voer dan
  `& $python -m playwright install chromium` uit in dezelfde omgeving.
- Als er geen HTTP-verbinding tot stand komt, start dan eerst de server en controleer de URL en poort,
  en stop andere servers die die poort gebruiken.
- Als `server/discover` een time-out geeft, controleer dan de geselecteerde Python-versie en de
  omgeving en controleer op serverfouten. Een time-out betekent dat de discovery niet is
  voltooid; beschouw dit niet als een geslaagde uitvoering en gebruik niet stilzwijgend een ouder
  protocol. Als stdio niet beschikbaar blijft, probeer dan de lokale stappen voor
  [Streamable HTTP](#use-streamable-http) in plaats daarvan.
- Als `--model` meldt dat omgevingsvariabelen ontbreken, stel dan de drie
  `AZURE_OPENAI_...` hierboven beschreven waarden in. Controleer de toegang tot de implementatie en
  de details van providerfouten in plaats van referenties in bronbestanden te plaatsen.

Ga terug naar [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->