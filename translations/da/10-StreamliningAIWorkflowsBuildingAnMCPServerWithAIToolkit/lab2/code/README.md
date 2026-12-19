# Eksempel på browseragent

Brug CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, og valgfrit debugpy **1.8.22**.
Denne lektion er målrettet [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serveren indlejrer Playwright direkte i stedet for at starte en ekstern
MCP-server uden fastlåst version.

Dette er den kørbare ledsager til [Lab 2](../README.md). Den starter en MCP
server til en medfølgende side og en klient, der kalder dens eneste skrivebeskyttede værktøj.
Installer Python 3.13.17, før du kører kommandoerne nedenfor.

## Installer og kør

Fra denne mappe i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Standardindstillingen uden legitimationsoplysninger bruger stdio. Den finder serveren eksplicit,
udskriver protokol `2026-07-28`, og returnerer en sideoversigt med titel
`MCP browser lesson` og tre overskrifter. Chromium navigerer
`https://lesson.invalid/`, men Playwright opfylder den anmodning fra
`lesson.html`; alle andre netværksanmodninger afbrydes.

For uv skal du angive `UV_PROJECT_ENVIRONMENT` til den korte, dedikerede sti
`$env:TEMP\mcp10-browser-uv` før synkronisering. Kør disse kommandoer:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Se
[modulets installations- og platformsnoter](../../README.md#install-and-test-the-complete-module).

## Brug Streamable HTTP

Gå tilbage til eksempelmapppen i en terminal, og angiv `$python` til den
fortolker, der tilhører det miljø, du oprettede. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv skal du angive projektmiljøet til den samme sti, som du brugte til `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start serveren:

```powershell
& $python .\browser_server.py http
```

Gå tilbage til eksempelmapppen i en anden terminal, og angiv `$python` til
fortolker, der tilhører det miljø, du oprettede. For pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

For uv skal du angive projektmiljøet til den samme sti, som du brugte til `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Start derefter klienten med et af miljøerne:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` ændrer lytteren og Host/-/Origin-tilladelseslisten samtidigt. Opdater også
klientens URL. Serveren bindes kun til loopback; eksponér ikke denne
undervisningsserver uden godkendelse offentligt. Stop den med Ctrl+C, når du er færdig.

## Valgfri inferens med Microsoft Foundry

Brug en eksisterende udrulning, der understøtter værktøjer. Endepunktet skal være HTTPS-
ressourcens basis-URL, ikke en projekt-URL eller en URL, der allerede slutter med `/openai/v1/`.
Angiv legitimationsoplysninger i din terminal eller en godkendt hemmelighedshåndtering, aldrig i kilde-
kontrol. For eksempel:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Dette tilvælger betalt inferens. Klienten kalder
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
med navnet på din udrulning, asynkrone kald, uden automatiske inferensforsøg igen
og med en begrænset værktøjsløkke. Den bruger ikke MCP Sampling eller et udfaset GitHub Models-
endepunkt. Indberet udbyderfejl i stedet for at erstatte manglende legitimationsoplysninger
eller utilgængelige udrulninger med en hardkodet model.

## Undersøg, fejlfind og test

Brug [de fælles Inspector-instruktioner](../../inspector/README.md) med
`browser_server.py stdio` eller HTTP-endepunktet. Kald `inspect_lesson_page`
med `{}`. Manglende Chromium medfører en værktøjsfejl: kør browserinstallations-
kommandoen i stedet for at antage, at en systembrowser er kompatibel.

For Python-breakpoints skal du vælge dette virtuelle miljø i VS Code og
starte scriptet via Python Debugger eller køre:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Tilknyt debuggeren til port 5678, og forbind klienten separat.
Der medfølger ingen forudkonfigureret Toolkit-fejlfindingsprofil.

Til alle test skal du oprette [valideringsmiljøet i modulets rodmappe](../../README.md#install-and-test-the-complete-module),
og derefter køre fra modulmappen:

```powershell
& $python -m pytest -q tests
```

Dette dækker faktisk browserkørsel, moderne stdio-/HTTP-registrering og wire-
metadata, typede værktøjsmeddelelser fra udbyderen og ugyldige udbyderkald. Live-
Foundry-inferens og visuelle værter kræver separat interaktiv validering.

## Fejlfinding

- Hvis browserværktøjet melder, at Chromium mangler, skal du køre
  `& $python -m playwright install chromium` i det samme miljø.
- Hvis HTTP ikke kan oprette forbindelse, skal du starte serveren først, kontrollere URL og port
  og stoppe andre servere, der bruger porten.
- Hvis `server/discover` får timeout, skal du kontrollere den valgte Python-version og
  miljøet og se efter serverfejl. En timeout betyder, at registreringen ikke blev
  fuldført; betragt det ikke som en vellykket kørsel, og brug ikke lydløst en ældre
  protokol. Hvis stdio stadig ikke er tilgængelig, kan du prøve de lokale
  [trin til Streamable HTTP](#use-streamable-http) i stedet.
- Hvis `--model` melder om manglende miljøvariabler, skal du angive de tre
  `AZURE_OPENAI_...` værdier, der er beskrevet ovenfor. Kontrollér udrulningens adgang og
  detaljerne om udbyderfejlen i stedet for at placere legitimationsoplysninger i kildefiler.

Gå tilbage til [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->