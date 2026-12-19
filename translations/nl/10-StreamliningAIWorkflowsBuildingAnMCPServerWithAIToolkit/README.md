# MCP-workflows bouwen met Microsoft Foundry Toolkit

Les van de vorige module: [Module 07: lessen uit de eerste implementatie](../07-LessonsfromEarlyAdoption/README.md).
Pas de MCP-concepten toe op een browseragent, een weerserver en een
geautoriseerde Git/editorworkflow.
Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is een **gemiddelde** uitbreiding van het beginnerspad. Voltooi eerst de
eerdere lessen over MCP-clients, servers en tools. Elk lab duurt
**45–90 minuten**, exclusief software-installatie, downloads en eventuele inrichting van
cloudresources. De labs bouwen op elkaar voort; de Inspector-pagina is een
optionele referentie voor labs 2–4.

Een **agent** is een toepassing die een model en tools gebruikt om een
taak uit te voeren. De **host** voert de agent uit, een MCP- **client** verbindt deze met een
**server**, en de server biedt mogelijkheden zoals tools. Een tool voert
een bewerking uit; een resource levert gegevens; een prompt biedt een herbruikbare berichtsjabloon. Een
implementatie **is de benoemde instantie van een model bij je provider.** van je provider.
De Python-agent van het browserlab is bijvoorbeeld de host, `mcp.Client` is de
client en de browseradapter is de server.
**stdio** verbindt een lokale client en server via standaardinvoer en -uitvoer.
Streamable HTTP gebruikt in plaats daarvan HTTP-verzoeken; `127.0.0.1` is het loopbackadres van de huidige
computer, geen openbaar netwerkadres.

## Leertraject

| Lab | Wat je leert | Uitvoerbaar voorbeeld |
| --- | --- | --- |
| [1: Modellen en agents verkennen](lab1/README.md) | Implementaties vergelijken, prompts ontwerpen en de host/client/servergrens herkennen | Geen MCP-server in deze oefening met alleen de gebruikersinterface |
| [2: Een browseragent verbinden](lab2/README.md) | Tools ontdekken, Chromium automatiseren en toolaanroepen vertalen voor een modelprovider | [Browseradapter en agent](lab2/code/README.md) |
| [3: Een weerserver bouwen](lab3/README.md) | Getypeerde tools, resources en prompts publiceren; stdio en HTTP debuggen | [Weervoorbeeld](lab3/code/weather_mcp/README.md) |
| [4: Een ontwikkelworkflow automatiseren](lab4/README.md) | GitHub-klonen en editorstart autoriseren; testen zonder externe wijzigingen | [Git/editorvoorbeeld](lab4/code/github_mcp_server/README.md) |

De oorspronkelijke [workshopvideo](https://youtu.be/r34Csn3rkeQ) en schermafbeeldingen
dateren van vóór deze migratie. Gebruik de ingecheckte code en opdrachten in plaats van
oude Toolkit-sjabloonbestanden te reconstrueren.

## Versies en vereisten

De reproduceerbare basisversie is CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, en optioneel Inspector **2.18.0** met Node.js **26.14.0 LTS**.
De vastgezette versies van de modelprovider en browserbibliotheek zijn geteste, beschikbare versies,
geen beweringen dat dit de nieuwste gepubliceerde pakketten zijn.

Installeer eerst Python en Git. Installeer voor de visuele oefeningen VS Code,
de Python- en Python Debugger-extensies en
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot is optioneel. Voor de standaardbrowser- en
weerworkflows/of geautomatiseerde tests zijn geen Azure-resource of -referenties nodig.

**Microsoft Foundry** is de huidige productnaam. De UI-labels van Toolkit en
de beschikbaarheid van providers zijn afhankelijk van de extensieversie en het account. Een model-
implementatienaam hoort bij je resource; vervang deze niet door een modelnaam uit
een oude schermafbeelding. De optionele agent gebruikt
[Azure OpenAI in de v1-API van Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
op `/openai/v1/`, niet het verouderde GitHub Models-eindpunt of een gedateerde preview-API.

## De volledige module installeren en testen

Voer deze PowerShell-opdrachten uit vanuit deze map. Een kort pad voor de virtuele omgeving
voorkomt dat de verouderde maximale padlengte van Windows wordt overschreden in de `pywin32` afhankelijkheid.
Gebruik een nieuwe omgeving in plaats van de interpreter van een ander project opnieuw te gebruiken.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Er wordt een niet-nul aantal tests verwacht, zonder fouten. De standaarduitvoering van de agent start
Chromium, navigeert naar een meegeleverde pagina en drukt `resultType: "complete"` af met
`structuredContent.title` gelijk aan `MCP browser lesson`. Er wordt geen model aangeroepen.
Op macOS/en Linux gebruik je `python3`, een kort pad zoals `/tmp/mcp10-env`, en de
van die `bin/python`omgeving; voor de systeemvereisten van Playwright op Linux kan het nodig zijn
`python -m playwright install --with-deps chromium`.

De ingecheckte lockbestanden leggen exacte afhankelijkheidsversies en hashes vast. Als
alternatief voor pip kun je uv installeren **0.13.10** en uitvoeren:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Dit zijn lessen die vanuit de broncode worden uitgevoerd, geen geïnstalleerde Python-distributies. Als een
pakketserver niet beschikbaar is, gebruik dan een goedgekeurde mirror of los het TLS-
probleem op; schakel certificaatverificatie niet uit. Zie
[Inspector instellen](inspector/README.md) voor de optionele route via een broncodebuild.

### Afhankelijkheden wijzigen

Houd `pyproject.toml`, `uv.lock`, en `requirements.lock` met elkaar in overeenstemming. Gebruik na een
bewuste wijziging van afhankelijkheden de gedocumenteerde uv-versie om
beide lockbestanden vanuit deze map opnieuw te genereren:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Werk zo nodig de bovenstaande versie-basislijn bij. De validatieworkflow van Sample
controleert of het manifest overeenkomt met `uv.lock` en of de op hashes gecontroleerde
vereisten overeenkomen met een bevroren export. Vervolgens worden beide gedocumenteerde installatieroutes
in afzonderlijke schone omgevingen getest, inclusief de tests voor de lokale HTTP-client-/server
en de standaardflow van de browseragent voor lokale pagina's. Deze controles
verifiëren geen optionele toegang tot live modellen, Azure-aanmelding of externe GitHub-wijzigingen.

## De verbinding begrijpen

In deze voorbeelden kan een client dankzij ontdekking de identiteit,
ondersteunde versies en mogelijkheden van de server opvragen. De client gebruikt
`Client(..., mode="2026-07-28")` gevolgd door
`client.session.send_discover("2026-07-28")`, valideert het getypeerde antwoord
en neemt het over. Hiermee wordt de synthetische ontdekkingscache omzeild die in
de modus voor expliciete versies wordt gevuld. Dit controleert de aangekondigde versie en valt nooit
terug op `initialize`. SDK 2.3.0 verwerkt metadata per verzoek voor versie, clientmogelijkheden
en identiteit, HTTP- `Mcp-Method`/`Mcp-Name` headers en serveridentiteit,
cachehints en `resultType`. Elk HTTP-verzoek staat op zichzelf; de
voorbeelden gebruiken geen `Mcp-Session-Id`, hervatbare SSE of impliciete verbindingsstatus.

De tests doorlopen de SDK-routes voor tools, resources en prompts. Ze gebruiken
synthetische weergegevens, een tijdelijke lokale Git-repository, een vastgelegde editoraanroep
en gesimuleerde providerreacties. Ze maken geen GitHub-
repositories aan, openen geen editor, implementeren niets in Azure en brengen geen modelkosten met zich mee.

## Veilig verbinden en implementeren

Geef voor desktoptools de voorkeur aan stdio. HTTP is alleen gebonden aan `127.0.0.1`; de Host-/Origin-
toelatingslijst is ingeschakeld. Een agent die in de cloud wordt gehost, kan je lokale loopbackadres
niet bereiken. De HTTP-servers van het lab hebben geen authenticatie en zijn geen productieservices.
Stel ze niet bloot via openbare tunnels en wijzig het bindingsadres niet
naar `0.0.0.0` als snelle oplossing.

Implementeer voor productie TLS, MCP-autorisatie met tokens die aan de doelgroep zijn gebonden,
toolspecifieke machtigingen per gebruiker, een expliciete toelatingslijst voor origins, quota's, time-outs
en geïsoleerde workers. Stuur geen providerreferenties door naar MCP-servers en
accepteer geen server-/pagin tekst als autorisatie om wijzigingen uit te voeren. Raadpleeg de
[best practices voor MCP-beveiliging](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
voordat je implementeert.

## Problemen oplossen

- Als `python --version` niet 3.13.17 is, installeer dan die versie en maak de
  omgeving opnieuw aan voordat je het lockbestand installeert.
- Als Chromium niet is geïnstalleerd, voer dan de opdracht `playwright install chromium` opnieuw uit
  met dezelfde `$python` interpreter die je gebruikt om de agent uit te voeren.
- Als poort 3001 al in gebruik is, stop dan de andere server voordat je de
  volgende start, of stel `PORT` in en werk de client-URL bij.
- Als `server/discover` een time-out geeft, controleer dan de Python-versie, de omgeving en de
  serverfouten. De uitvoering is pas geslaagd als de ontdekking is voltooid.
- Een test met een fixture bewijst niet dat een live provider, een GitHub-kloon
  of een desktophost werkt. Voer de optionele live-stappen van elk lab afzonderlijk uit.

## Volgende stappen

Begin met [Lab 1](lab1/README.md). Ga na lab 4 verder met
[Module 11: praktische labs voor MCP-servers](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->