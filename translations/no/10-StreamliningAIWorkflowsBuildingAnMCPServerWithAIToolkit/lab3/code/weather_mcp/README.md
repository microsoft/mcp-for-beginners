# Weather MCP-server

Lær om typede verktøy, ressurser og prompter.
Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk CPython **3.13.17**, MCP SDK **2.3.0**, valgfri debugpy **1.8.22**,
og valgfri Inspector **2.18.0**. Værdataene er et deterministisk testdatasett,
ikke en direkte værmelding; ingen ekstern værkonto er nødvendig.

Dette er den kjørbare følgen til [Lab 3](../../README.md). Et verktøy utfører
værkallet, en ressurs forklarer testdatasettet, og en prompt gir en
gjenbrukbar forespørsel til en modell.

## Installer og kjør

Fra denne katalogen i PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

La serveren kjøre. Endepunktet er `http://127.0.0.1:3001/mcp`.
For stdio i stedet, kjør `& $python .\src\__init__.py stdio` gjennom en MCP
klient; stdout er reservert for protokollmeldinger. Stopp HTTP-serveren med
Ctrl+C når du er ferdig.

For uv, angi `UV_PROJECT_ENVIRONMENT` til en kort, dedikert bane, for eksempel
`$env:TEMP\mcp10-weather-uv`. For å bruke den innsendte transitive oppløsningen, kjør
`uv sync --frozen --extra dev
--python 3.13.17`, deretter `uv run --frozen python src/__init__.py http`.
Se [modulens oppsetts- og plattformmerknader](../../../README.md#install-and-test-the-complete-module).

## Test alle funksjonene

Følg [det delte Inspector-oppsettet](../../../inspector/README.md) i stedet for
å installere den gamle avhengighetspakken for Inspector 2.0. Den er valgfri og er ikke
en del av serverens kjøretidsavhengigheter.

| Operasjon | Inndata | Forventet resultat |
| --- | --- | --- |
| `server/discover` | Ingen argumenter | Inkluderer `2026-07-28` og serveridentitet |
| `tools/list` | Ingen argumenter | `get_weather` med skjemaer for inndata og utdata |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, og en kilde med syntetiske data |
| `resources/read` | `weather://guide` | Forklarer testdata |
| `prompts/get` | `weather_report`, Seattle | Forbehold om syntetiske data |

List opp ressurser og prompter før du leser dem. Tomme steder gir et
verktøyresultat med `isError: true`; manglende ressurser bruker JSON-RPC-feilen
`-32602`. SDK-et leverer påkrevde `resultType`, identitetsmetadata og
cachehint uten egendefinert protokollserialisering.

For Agent Builder må du legge til det lokale Streamable HTTP-endepunktet manuelt og
velge en tilgjengelig utrulling selv. Ingen `.aitk` konfigurasjon eller automatisk
tilkobling tilbys. En skybasert agent kan ikke få tilgang til loopback-serveren din.

## Feilsøk og test

Stopp den eksisterende lytteren, velg dette miljøet i VS Code, og start:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Koble Python Debugger til `127.0.0.1:5678`, sett et bruddpunkt i `get_weather`,
og koble til Inspector separat. Det finnes ingen forhåndskonfigurert sammensatt startprofil. For automatisert validering installerer du
deretter kjører du fra modulens katalog:
[modulens rotmiljø for tester](../../../README.md#install-and-test-the-complete-module),
og kjør deretter fra modulens katalog:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testene dekker værverktøyet, ressursen og prompten gjennom den ekte SDK-en.
Visuell feilsøking og Agent Builder-tilkoblinger krever en interaktiv kontroll.

## Konfigurer HTTP på en sikker måte

Angi `PORT` før oppstart for å velge en annen port, og oppdater klientens URL.
Serveren godtar bare den tilsvarende loopback-verdien for Host/Origin
autentisering: ikke eksponer den via en tunnel eller bind den til en offentlig adresse.
For produksjonsautorisasjon, TLS, isolasjon og tillatelser per bruker, se
grensen for produksjonssetting [grensen for produksjonssetting](../../../README.md#connect-and-deploy-safely).

## Feilsøking

- Hvis lytteren ikke kan starte fordi port 3001 er opptatt, stopp den andre
  serveren eller angi `PORT` og oppdater klientens URL.
- Hvis Inspector ikke kan koble til, kontroller at serveren kjører og at du
  valgte HTTP for loopback-URL-en eller stdio for Python-kommandoen.
- Hvis et verktøy rapporterer en ugyldig plassering, oppgi en streng som ikke er tom og på høyst
  120 tegn. En manglende ressurs er en protokollfeil, ikke værdata.

Gå tilbake til [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->