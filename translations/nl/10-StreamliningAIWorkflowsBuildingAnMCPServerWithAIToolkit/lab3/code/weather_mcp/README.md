# Weer-MCP-server

Leer getypeerde tools, resources en prompts kennen.
Deze les is bedoeld voor [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik CPython **3.13.17**, MCP SDK **2.3.0**, optioneel debugpy **1.8.22**,
en optioneel Inspector **2.18.0**. De weergegevens zijn een deterministische testfixture,
geen actuele weersvoorspelling; je hebt geen extern weeraccount nodig.

Dit is de uitvoerbare aanvulling op [Lab 3](../../README.md). Een tool voert
de weersopvraging uit, een resource licht de testfixture toe en een prompt biedt een
herbruikbaar verzoek aan een model.

## Installeren en uitvoeren

Voer vanuit deze map in PowerShell het volgende uit:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Laat de server draaien. Het endpoint is `http://127.0.0.1:3001/mcp`.
Voer voor stdio in plaats daarvan het volgende uit `& $python .\src\__init__.py stdio` via een MCP
client; stdout is gereserveerd voor protocolberichten. Stop de HTTP-server met
Ctrl+C wanneer je klaar bent.

Stel voor uv `UV_PROJECT_ENVIRONMENT` in op een kort, speciaal hiervoor bedoeld pad, zoals
`$env:TEMP\mcp10-weather-uv`. Voer het volgende uit om de vastgelegde transitieve afhankelijkheidsresolutie te gebruiken
`uv sync --frozen --extra dev
--python 3.13.17`, en vervolgens `uv run --frozen python src/__init__.py http`.
Bekijk de [installatie- en platformnotities van de module](../../../README.md#install-and-test-the-complete-module).

## Alle mogelijkheden uitproberen

Volg de [gedeelde Inspector-installatie-instructies](../../../inspector/README.md) in plaats van
de oude bundel met Inspector 2.0-afhankelijkheden te installeren. Deze is optioneel en maakt geen
deel uit van de runtime-afhankelijkheden van de server.

| Bewerking | Invoer | Verwacht resultaat |
| --- | --- | --- |
| `server/discover` | Geen argumenten | Bevat `2026-07-28` en serveridentiteit |
| `tools/list` | Geen argumenten | `get_weather` met invoer- en uitvoerschema's |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`en een bron met synthetische gegevens |
| `resources/read` | `weather://guide` | Licht de testfixturegegevens toe |
| `prompts/get` | `weather_report`, Seattle | Kanttekening over synthetische gegevens |

Vermeld resources en prompts voordat je ze uitleest. Lege locaties leveren een
toolresultaat op met `isError: true`; ontbrekende resources resulteren in een JSON-RPC-fout
`-32602`. De SDK levert de vereiste `resultType`, identiteitsmetadata en
cachingsuggesties, zonder aangepaste protocolserialisatie.

Voeg voor Agent Builder handmatig het lokale Streamable HTTP-endpoint toe en
selecteer een beschikbare implementatie naar keuze. Er is geen `.aitk` configuratie of automatische
verbinding beschikbaar. Een agent die in de cloud wordt gehost, heeft geen toegang tot je loopback-server.

## Fouten opsporen en testen

Stop de bestaande listener, selecteer deze omgeving in VS Code en start:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Koppel Python Debugger aan `127.0.0.1:5678`, stel een breakpoint in `get_weather`,
en maak afzonderlijk verbinding met Inspector. Er is geen vooraf geconfigureerd samengesteld startprofiel. Installeer voor geautomatiseerde validatie de
testomgeving in de hoofdmap van de module
[en voer vervolgens vanuit de modulemap het volgende uit:](../../../README.md#install-and-test-the-complete-module),
De tests controleren de weertool, resource en prompt via de echte SDK.

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Visuele foutopsporing en verbindingen met Agent Builder vereisen een interactieve controle.
HTTP veilig configureren

## Stel

in vóór het opstarten om een andere poort te kiezen en werk de client-URL bij. `PORT` De server accepteert alleen de overeenkomstige loopback-Host
Origin. Er is geen/authenticatie: publiceer de server niet via een tunnel en bind hem niet aan een openbaar adres.
Zie voor productieautorisatie, TLS, isolatie en machtigingen per gebruiker
de
grens voor implementatie [Problemen oplossen](../../../README.md#connect-and-deploy-safely).

## Als de listener niet kan starten omdat poort 3001 bezet is, stop dan de andere

- server of stel
  in en werk de client-URL bij. `PORT` Als Inspector geen verbinding kan maken, controleer dan of de server actief is en of je
- HTTP hebt geselecteerd voor de loopback-URL of stdio voor de Python-opdracht.
  Als een tool een ongeldige locatie meldt, geef dan een niet-lege tekenreeks op van maximaal
- 120 tekens. Een ontbrekende resource is een protocolfout, geen weergegeven.
  Ga terug naar

Lab 3 [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->