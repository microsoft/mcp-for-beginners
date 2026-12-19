# Lab 4: Een GitHub- en VS Code-workflow automatiseren

Bouw MCP-tools die een expliciet geautoriseerde GitHub-repository klonen en openen
de resulterende map in VS Code met de MCP SDK **2.3.0**.
Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Gemiddeld. **Duur:** 45–90 minuten, exclusief installatie, downloads
en het inrichten van cloudservices.

## Leerdoelen

- Maak onderscheid tussen de intentie van het model en de autorisatie van de operator.
- Beperk de toegang tot het bestandssysteem en processen voordat je tools aan een agent toevoegt.
- Geef getypeerde resultaten en expliciete uitvoeringsfouten terug.
- Test tools met neveneffecten via echte MCP-routes met geïsoleerde fixtures.
- Maak onderscheid tussen lokale voorbeeldcode en een geauthenticeerde productieservice.

## Vereisten

Voltooi [Labs 1-3](../README.md#learning-path). Installeer CPython **3.13.17**
en Git. Voor het daadwerkelijk starten van de editor is ook VS Code of VS Code
Insiders vereist, evenals expliciete toestemming van de operator. Voor foutopsporing is optioneel debugpy nodig
**1.8.22** en [Inspector **2.18.0**](../inspector/README.md).
Voor de tests is geen modelabonnement vereist.

## De tools ontwerpen

Lees [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Dit bestand biedt
`git_clone_repo` en `open_in_vscode`; de gekopieerde weertool is verwijderd.
De tools retourneren Pydantic-modellen, zodat clients machineleesbare uitvoer ontvangen.

De operator (de persoon die de server uitvoert) configureert een bestaande, daarvoor bestemde
`MCP_WORKSPACE`. Een allowlist is een expliciete verzameling toegestane waarden.
Elke aangevraagde map moet strikt binnen deze map worden opgelost. Voor klonen is bovendien
een exacte HTTPS-URL van GitHub in `MCP_ALLOWED_REPOSITORIES`.
vereist. Bestaande doelen worden geweigerd. Het Git-proces haalt geen submodules recursief op
en heeft een beperkte time-out. Er wordt geen shell gebruikt.

Een project openen is een afzonderlijke nevenwerking. Vereis `MCP_ALLOW_EDITOR=1`
en een vertrouwd native uitvoerbaar bestand in `MCP_VSCODE_EXE` of
`MCP_VSCODE_INSIDERS_EXE`. De tools zetten een door een model opgegeven pad niet om in
een shellopdracht en vertrouwen niet op Windows-bestandskoppelingen.

Een annotatie zoals `destructiveHint: false` is beschrijvende metadata, geen
autorisatieverlening. Voor een geauthenticeerde implementatie zijn nog steeds gebruikersspecifieke
machtigingen en een bevestigingsprocedure nodig voordat een repository wordt gekloond of een editor wordt gestart.

## Het voorbeeld uitvoeren

Volg de [exacte installatie- en opdrachtstappen van het voorbeeld](code/github_mcp_server/README.md).
Standaard werkt het ontdekken van tools, maar weigeren beide tools neveneffecten. Behoud deze
standaardinstelling terwijl je schema's en foutresultaten in Inspector verkent.
Probeer `git_clone_repo` met een HTTPS-URL van GitHub en een nieuwe relatieve map
zonder een allowlist te configureren. Verwacht een foutmelding dat de repository zich niet
in `MCP_ALLOWED_REPOSITORIES`bevindt; het klonen mag niet beginnen.

Voeg voor desktop Agent Builder of de Copilot-agentmodus handmatig het lokale
Streamable HTTP-eindpunt toe, of configureer het stdio-proces. Gebruik alleen een hostversie
die het doelprotocol ondersteunt en keur alleen de bedoelde tools goed.
Kies een beschikbaar model in je account; vertrouw niet op een modelnaam uit
de oude workshop.

Nadat de operator de werkruimte, de repository-allowlist en de editor heeft geconfigureerd,
is dit een voorbeeldprompt:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Toolprompts vervangen geen door de host afgedwongen bevestiging. Geef geen
referenties op en voer deze prompt niet uit tegen een echte repository tijdens geautomatiseerde
validatie.

## Test zonder externe wijzigingen

Vanuit de [validatieomgeving van de modulehoofdmap](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

De Git-test maakt en kloont een tijdelijke lokale repository. Alleen de externe GitHub-bron
wordt vervangen, zodat Git en het bestandssysteem daadwerkelijk binnen
de fixture worden gebruikt. De editortest legt de exacte native procesaanroep vast
zonder een toepassing te openen. Herhaalde doelen, ongeldige URL's, paden buiten de toegestane map,
machtigingsproblemen en time-outs leveren expliciete fouten op via MCP.

Deze tests bewijzen niet dat een echte GitHub-repository is gekloond of dat de desktop-GUI werkt. Voer zulke
controles alleen uit met afzonderlijke toestemming in een daarvoor bestemde map. Lees over de
[productiegrenzen](../README.md#connect-and-deploy-safely) voordat je
een service implementeert die processen start.

## Controleren en problemen oplossen

Waarom is de voorbeeldprompt geen voldoende autorisatie? Het model kan een tool aanvragen,
maar de server dwingt de werkruimte, de URL-allowlist en de editor
af; een productiehost heeft ook gebruikersspecifieke bevestiging nodig. Als een aanroep
na goedkeuring wordt geweigerd, controleer dan de exacte URL, de bestaande werkruimte en de
relatieve map aan de hand van de [instructies bij het voorbeeld](code/github_mcp_server/README.md#troubleshooting).

## Resultaten van de workshop

Je hebt geoefend met modelselectie, moderne tooldetectie, browserautomatisering,
getypeerde weermogelijkheden en workflowtools die rekening houden met autorisatie.
Vorige: [Lab 3: Een weerserver bouwen en debuggen](../lab3/README.md).
Ga verder naar
[Module 11](../../11-MCPServerHandsOnLabs/README.md), of bekijk opnieuw het
[overzicht van Module 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->