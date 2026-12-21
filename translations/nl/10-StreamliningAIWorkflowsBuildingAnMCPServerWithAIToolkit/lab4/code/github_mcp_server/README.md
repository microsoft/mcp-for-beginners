# GitHub-workflow-MCP-server

Leer expliciete toestemming te geven voor het klonen van Git-repositories en het starten van editors.
Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gebruik CPython **3.13.17**, MCP SDK **2.3.0**, optioneel debugpy **1.8.22**,
en optioneel Inspector **2.18.0**. Deze lokale leermiddelen zijn geen
geverifieerde productieservice.

Dit is de uitvoerbare aanvulling op [Practicum 4](../../README.md). De server biedt
twee tools, maar de gebruiker moet expliciet toestemming geven voor de neveneffecten ervan.
Een allowlist is de verzameling repository-URL's die de gebruiker toestaat.

## Installeren en uitvoeren

Voer dit vanuit deze map uit in PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Het endpoint is `http://127.0.0.1:3001/mcp`. Gebruik voor stdio-clients dezelfde
interpreter met `src\__init__.py stdio`. Beide tools worden meteen vermeld,
maar neveneffecten worden geweigerd totdat de gebruiker machtigingen heeft ingesteld.
Stop de HTTP-server met Ctrl+C wanneer je klaar bent.

Stel voor uv `UV_PROJECT_ENVIRONMENT` in op een kort, speciaal daarvoor bestemd pad, zoals
`$env:TEMP\mcp10-github-uv`. Voer voor de vastgelegde transitieve afhankelijkheidsresolutie
`uv sync --frozen --extra dev
--python 3.13.17`uit en voer daarna `uv run --frozen python src/__init__.py http`.
Zie de [installatie- en platformnotities van de module](../../../README.md#install-and-test-the-complete-module).

## Een specifieke workflow autoriseren

Stop de listener voordat je de omgeving wijzigt. Selecteer in je eigen terminal
een speciale, bestaande werkruimte die niet de cursuscheckout is.
Gebruik een HTTPS GitHub-repository waarvoor je leesrechten hebt:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Maak `C:\mcp-workshop` eerst zelf aan; de server kiest geen werkruimte
voor je. Op macOS/en Linux gebruik je een absoluut, systeemeigen pad naar het uitvoerbare VS Code-bestand, geen
shell-wrapper. Insiders gebruikt `MCP_VSCODE_INSIDERS_EXE` en het
`use_insiders: true` toolargument.

| Tool | Argumenten | Geslaagd gestructureerd resultaat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Map en URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Map en editor |

Gebruik voor het klonen een exacte URL uit de allowlist en een nieuwe relatieve doelmap.
Voor het starten van de editor is een bestaande relatieve map en optioneel `use_insiders`.
Meerdere goedgekeurde repository-URL's kunnen worden gescheiden door komma's. Wildcards,
inloggegevens in URL's, lokale Git-URL's en willekeurige hosts worden niet geaccepteerd.
Submodules worden niet recursief gekloond. Mapargumenten moeten volledig
binnen de werkruimte vallen. Geef onbetrouwbare lokale gebruikers geen schrijftoegang tot die
werkruimte: padcontroles vormen geen sandbox tegen gelijktijdige wijzigingen in het bestandssysteem.

Test eerst de detectie en het weigeringsgedrag met de
[gedeelde instructies voor Inspector](../../../inspector/README.md). Voor een echte kloon
zijn toestemming van de gebruiker en netwerktoegang vereist. Een toolresultaat dat bevestigt dat de editor is gestart,
bewijst niet dat de GUI is weergegeven of dat het project betrouwbaar is.
Controleer gekloonde code en gebruik VS Code Workspace Trust voordat je extensies,
taken of projectscripts inschakelt.

## Debuggen en testen

Stop de listener en start deze met debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Selecteer in VS Code de omgeving en koppel Python Debugger aan poort 5678.
Verbind de MCP-client afzonderlijk; er bestaat geen automatisch Toolkit-startprofiel.

Gebruik de
[validatieomgeving in de hoofdmap van de module](../../../README.md#install-and-test-the-complete-module).
Voer dit uit vanuit de modulemap:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

De tests gebruiken een tijdelijke Git-repository, een onderschept editorproces en echte MCP
toolaanroepen. Ze klonen niets van GitHub, wijzigen de cursuscheckout niet
en starten geen echte editor.

## Beperkingen voor implementatie

HTTP bindt aan loopback met een exacte Host/Origin-allowlist. Stel `PORT` in om
dit te wijzigen en alle client-URL's bij te werken. Stel de listener zonder verificatie niet openbaar beschikbaar.
Gebruik voor desktopapplicaties bij voorkeur stdio. Voor productiegebruik zijn de
[autorisatie- en isolatiemaatregelen](../../../README.md#connect-and-deploy-safely)
nodig die in het moduleoverzicht worden beschreven.

## Probleemoplossing

- Als het klonen wordt geweigerd, controleer dan of de URL exact overeenkomt met een vermelding in
  `MCP_ALLOWED_REPOSITORIES`, en of `MCP_WORKSPACE` bestaat. Start de
  server opnieuw nadat je omgevingsvariabelen hebt gewijzigd.
- Kies een andere relatieve map als het doel al bestaat. Controleer na een
  time-out het gedeeltelijke doel voordat je het opnieuw probeert.
- Als het starten van de editor wordt geweigerd, controleer dan je toestemming, `MCP_ALLOW_EDITOR`,
  het systeemeigen pad naar het uitvoerbare bestand en de bestaande map. Een poging om de editor te starten
  bewijst niet dat er een editorvenster is geopend.
- Als poort 3001 bezet is, stop dan de andere listener of stel `PORT` in en werk de
  client-URL bij.

Ga terug naar [Practicum 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->