# Eksempel på nettleseragent

Bruk CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, og valgfri debugpy **1.8.22**.
Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serveren bruker Playwright direkte i stedet for å starte en ekstern
MCP-server uten låst versjon.

Dette er det kjørbare tillegget til [Lab 2](../README.md). Den starter en MCP
server for en medfølgende side og en klient som kaller det ene skrivebeskyttede verktøyet.
Installer Python 3.13.17 før du kjører kommandoene nedenfor.

## Installer og kjør

Fra denne katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Standardoppsettet uten legitimasjon bruker stdio. Det oppdager serveren eksplisitt,
skriver ut protokollen `2026-07-28`, og returnerer et sidesammendrag med tittelen
`MCP browser lesson` og tre overskrifter. Chromium navigerer til
`https://lesson.invalid/`, men Playwright oppfyller den forespørselen fra
`lesson.html`; alle andre nettverksforespørsler avbrytes.

For uv angir du `UV_PROJECT_ENVIRONMENT` til den korte, dedikerte banen
`$env:TEMP\mcp10-browser-uv` før synkronisering. Kjør disse kommandoene:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Se
[modulens oppsetts- og plattformmerknader](../../README.md#install-and-test-the-complete-module).

## Bruk Streamable HTTP

I én terminal går du tilbake til denne eksempelkatalogen og angir `$python` til
tolken for miljøet du opprettet. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv angir du prosjektmiljøet til samme bane som du brukte for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start serveren:

```powershell
& $python .\browser_server.py http
```

I en annen terminal går du tilbake til denne eksempelkatalogen og angir `$python` til
tolken for miljøet du opprettet. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv angir du prosjektmiljøet til samme bane som du brukte for `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start deretter klienten med ett av miljøene:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` endrer lytteren og Host-/og Origin-tillatelseslisten samlet. Oppdater
klientens URL også. Serveren bindes bare til loopback; ikke eksponer denne
uautentiserte undervisningsserveren offentlig. Stopp den med Ctrl+C når du er ferdig.

## Valgfri Microsoft Foundry-inferens

Bruk en eksisterende utrulling som støtter verktøy. Endepunktet må være HTTPS-basis-URL-en for
ressursen, ikke en prosjekt-URL eller en URL som allerede slutter på `/openai/v1/`.
Angi legitimasjon i terminalen eller i et godkjent hemmelighetslager, aldri i kildekontroll.
For eksempel:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Dette aktiverer betalt inferens. Klienten kaller
[v1 chat completions-API-et](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
med utrullingsnavnet ditt, asynkrone kall, ingen automatiske inferensforsøk på nytt,
og en begrenset verktøyløkke. Den bruker ikke MCP Sampling eller et utfaset GitHub Models-endepunkt.
Rapporter leverandørfeil i stedet for å erstatte manglende legitimasjon
eller utilgjengelige utrullinger med en hardkodet modell.

## Inspiser, feilsøk og test

Bruk [de delte Inspector-instruksjonene](../../inspector/README.md) med
`browser_server.py stdio` eller HTTP-endepunktet. Kall `inspect_lesson_page`
med `{}`. Hvis Chromium mangler, oppstår det en verktøyfeil: Kjør kommandoen for å installere nettleseren
i stedet for å anta at en systemnettleser er kompatibel.

For Python-bruddpunkter velger du dette virtuelle miljøet i VS Code og
starter skriptet via Python Debugger, eller kjører:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Koble feilsøkeren til port 5678, og koble til klienten separat.
Ingen forhåndskonfigurert Toolkit-feilsøkingsprofil er inkludert.

For alle tester oppretter du [valideringsmiljøet i modulroten](../../README.md#install-and-test-the-complete-module),
og kjører deretter fra modulens katalog:

```powershell
& $python -m pytest -q tests
```

Dette dekker faktisk nettleserkjøring, moderne stdio,/HTTP-oppdagelse og wire-
metadata, typede verktøymeldinger fra leverandøren og ugyldige leverandørkall. Live
Foundry-inferens og visuelle verter krever separat interaktiv validering.

## Feilsøking

- Hvis nettleserverktøyet melder at Chromium mangler, kjør
  `& $python -m playwright install chromium` i samme miljø.
- Hvis HTTP ikke kobler til, starter du serveren først og kontrollerer URL-en og porten,
  og stopper eventuelle andre servere som bruker porten.
- Hvis `server/discover` får tidsavbrudd, kontrollerer du den valgte Python-versjonen og
  miljøet og ser etter serverfeil. Et tidsavbrudd betyr at oppdagelsen ikke ble
  fullført; ikke betrakt det som en vellykket kjøring, og ikke bruk en eldre
  protokoll i det stille. Hvis stdio fortsatt ikke er tilgjengelig, prøver du de lokale
  [trinnene for Streamable HTTP](#use-streamable-http) i stedet.
- Hvis `--model` melder at miljøvariabler mangler, angir du de tre
  `AZURE_OPENAI_...` verdiene som er beskrevet ovenfor. Kontroller tilgang til utrullingen og
  detaljer om leverandørfeil i stedet for å legge legitimasjon i kildefiler.

Gå tilbake til [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->