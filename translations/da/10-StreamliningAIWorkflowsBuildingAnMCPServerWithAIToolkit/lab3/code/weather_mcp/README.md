# Weather MCP-server

Lær om typede værktøjer, ressourcer og prompts.
Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug CPython **3.13.17**, MCP SDK **2.3.0**, valgfrit debugpy **1.8.22**,
og valgfri Inspector **2.18.0**. Vejrdataene er et deterministisk testdatasæt,
ikke en liveprognose; der kræves ingen ekstern vejrkonto.

Dette er den kørbare ledsager til [Lab 3](../../README.md). Et værktøj udfører
vejrforespørgslen, en ressource forklarer testdatasættet, og en prompt giver en
genanvendelig anmodning til en model.

## Installation og kørsel

Fra denne mappe i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Lad serveren køre. Dens endpoint er `http://127.0.0.1:3001/mcp`.
Kør i stedet `& $python .\src\__init__.py stdio` via en MCP
klient for stdio; stdout er reserveret til protokolmeddelelser. Stop HTTP-serveren med
Ctrl+C, når du er færdig.

Hvis du bruger uv, skal du angive `UV_PROJECT_ENVIRONMENT` til en kort, dedikeret sti, f.eks.
`$env:TEMP\mcp10-weather-uv`. Hvis du vil bruge den inkluderede transitive afhængighedsopløsning, skal du køre
`uv sync --frozen --extra dev
--python 3.13.17`, og derefter `uv run --frozen python src/__init__.py http`.
Se [modulets installations- og platformsnoter](../../../README.md#install-and-test-the-complete-module).

## Afprøv alle funktioner

Følg [den fælles Inspector-opsætning](../../../inspector/README.md) i stedet for
at installere den gamle afhængighedspakke til Inspector 2.0. Den er valgfri og er ikke
en del af serverens runtime-afhængigheder.

| Handling | Input | Forventet resultat |
| --- | --- | --- |
| `server/discover` | Ingen argumenter | Indeholder `2026-07-28` og serveridentitet |
| `tools/list` | Ingen argumenter | `get_weather` med input- og outputskemaer |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, og en kilde med syntetiske data |
| `resources/read` | `weather://guide` | Forklarer testdataene |
| `prompts/get` | `weather_report`, Seattle | Forbehold om syntetiske data |

Vis ressourcer og prompts, før du læser dem. Tomme placeringer giver et
værktøjsresultat med `isError: true`; manglende ressourcer giver JSON-RPC-fejlen
`-32602`. SDK'et leverer de nødvendige `resultType`, identitetsmetadata og
cachetip uden brugerdefineret protokolserialisering.

I Agent Builder skal du manuelt tilføje det lokale Streamable HTTP-endpoint og
vælge din egen tilgængelige deployment. Der følger ingen `.aitk` konfiguration eller automatisk
forbindelse med. En cloudhostet agent kan ikke få adgang til din loopback-server.

## Fejlsøgning og test

Stop den eksisterende listener, vælg dette miljø i VS Code, og start:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Tilknyt Python Debugger til `127.0.0.1:5678`, sæt et breakpoint i `get_weather`,
og tilslut Inspector separat. Der findes ingen forudkonfigureret sammensat startprofil
. Hvis du vil udføre automatiseret validering, skal du installere
[testmiljøet i modulets rodmappe](../../../README.md#install-and-test-the-complete-module),
og derefter køre fra modulets mappe:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testene dækker vejr-værktøjet, ressourcen og prompten via det rigtige SDK.
Visuel fejlsøgning og forbindelser til Agent Builder kræver en interaktiv kontrol.

## Konfigurer HTTP sikkert

Angiv `PORT` før opstart for at vælge en anden port, og opdater klientens URL.
Serveren accepterer kun den tilsvarende loopback-Host/-Origin. Den har ingen
autentificering: offentliggør den ikke via en tunnel, og bind den ikke til en offentlig adresse.
Se
for produktionsgodkendelse, TLS, isolation og tilladelser pr. bruger [grænsen for deployment](../../../README.md#connect-and-deploy-safely).

## Fejlfinding

- Hvis listeneren ikke kan starte, fordi port 3001 er optaget, skal du stoppe den anden
  server eller angive `PORT` og opdatere klientens URL.
- Hvis Inspector ikke kan oprette forbindelse, skal du kontrollere, at serveren kører, og at du
  har valgt HTTP til loopback-URL'en eller stdio til Python-kommandoen.
- Hvis et værktøj melder om en ugyldig placering, skal du angive en ikke-tom streng på højst
  120 tegn. En manglende ressource er en protokolfejl, ikke vejrdata.

Gå tilbage til [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->