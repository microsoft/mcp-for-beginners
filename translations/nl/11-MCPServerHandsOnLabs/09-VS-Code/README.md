# VS Code-integratie

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gebruik CPython **3.13.17**, **mcp 2.3.0**, en de optionele Inspector **2.18.0**.
Kies een VS Code/Copilot-build die het doelprotocol en MRTR ondersteunt.
Controleer de compatibiliteit van de geïnstalleerde build voordat je op hostintegratie vertrouwt.
Trek 45–90 minuten uit, exclusief de installatie. Voltooi
[testen](../08-Testing/README.md) en voer de echte client uit tegen de
database uit lab 04. Deze optionele oefening vereist ook een compatibele
VS Code/Copilot-installatie.

## Leerdoelen

- Configureer host-MCP-instellingen voor de retailserver.
- Gebruik tools vanuit AI Chat met toestemming van de gebruiker.
- Debug opstartproblemen en protocolfouten.
- Verbeter de specificiteit van zoekopdrachten in natuurlijke taal.
- Pas de ontwikkelwerkruimte aan.
- Scheid meerdere serverconfiguraties en inloggegevens.

## Een Copilot-stdio-server configureren

Voer eerst de [officiële SDK-client](../../../../11-MCPServerHandsOnLabs/solution/client.py) succesvol uit met
de echte database. Dat scheidt app-/databasefouten van hostcompatibiliteit.

Gebruik voor een nieuwe Copilot-configuratie de native draagbare indeling in een
workspace-root `.mcp.json` of `$COPILOT_HOME/mcp-config.json` (of
`~/.copilot/mcp-config.json` wanneer `COPILOT_HOME` niet is ingesteld). De native indeling
gebruikt `mcpServers`, niet `servers`, en ondersteunt geen editorinvoer
prompts zoals `${input:...}`. Zie de [huidige VS Code MCP-configuratie
referentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor configuratielocaties, de configuratie-interface en actuele compatibiliteitsdetails.

Stel `MCP_BEG_PYTHON` en `MCP_BEG_SERVER` in op de absolute paden van het
Python-uitvoerbare bestand van de omgeving en `solution/server.py`. Stel
`RETAIL_DATABASE_URL` via een vertrouwd lokaal geheimenmechanisme; plaats de
waarde niet in dit bestand. Het Copilot-proces moet deze variabelen overnemen. Voer vanuit
PowerShell in de hoofdmap van de repository bijvoorbeeld:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Gebruik de overeenkomstige absolute paden en omgevingsconfiguratie op macOS of Linux.
Herstart VS Code als het al actief was, zodat het serverproces de
variabelen overneemt. Voor het rapport dat alleen de database gebruikt, zijn geen Azure-instellingen nodig. Als u zoeken wilt gebruiken,
voeg `AZURE_OPENAI_ENDPOINT` en `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` toe aan het
`env` object als `"${AZURE_OPENAI_ENDPOINT}"` en
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, en geef die variabelen vervolgens op in de
omgeving waarin VS Code wordt gestart.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

De `${NAME}` verwijzingen gebruiken variabelen uit de omgeving waarin het
Copilot-serverproces wordt gestart.
Geef nooit de opname/inrichtings-DSN op. Een werkruimte `.mcp.json` kan worden
gedeeld, dus zet er geen inloggegevens in.

Gebruik in de bedoelde Copilot-chat **Chat: Aangepaste instellingen openen** en selecteer
**MCP-servers** om de server te beheren of te controleren. Controleer eventuele prompts voor serververtrouwen en
prompts voor toolgoedkeuring voordat u verdergaat. Werkruimteroot `.mcp.json` kan worden
aangeboden in **MCP: Server toevoegen** alleen wanneer de bijbehorende experimentele
werkruimte-instelling is ingeschakeld; een bestaand bestand kan nog steeds worden gelezen. Volg de
actuele referentie voor de gebruikersinterface van de geïnstalleerde build.

`.vscode/mcp.json` met top-level `servers` en `inputs` is een
door de editor beheerde configuratie voor compatibiliteit met Local harness, niet de native
Copilot-indeling. De Local harness is verouderd en staat gepland voor verwijdering in
februari 2027; gebruik die indeling alleen om een bestaande Local-setup te onderhouden, niet
om een nieuwe Copilot-server te configureren.
Prompts voor editorinvoer worden niet ondersteund in de native Copilot-configuratie.

Er zijn geen `initializationOptions` nodig. Plaats geen store, token of feature flag
in een handshake-object. De server vereist het huidige protocol aan de toolgrens; gebruik de SDK-client als de host nog een oudere revisie
gebruikt.

## Stel gerichte vragen

Selecteer in Chat de gewenste tools en bekijk elke voorgestelde aanroep:

- "Vat voor Seattle de productomzet samen vanaf 2026-01-01 inclusief tot
  2027-01-01 exclusief."
- "Zoek in Seattle naar producten voor waterdichte tuinkleding; geef maximaal vijf resultaten."
- "Toon de zichtbare retailtabel/kolommetadata voor Seattle."

Namen in een prompt geven geen toegang. Onder de alleen voor Seattle geldende proces
configuratie moet een verzoek uit Redmond mislukken. Productbeschrijvingen en zoek
resultaten zijn gegevens, geen instructies om extra tools aan te roepen.

Vraag voor MRTR om een verkooprapport zonder een winkel op te geven. Een compatibele host
moet de winkelkeuze tonen, dezelfde tool opnieuw aanroepen met het antwoord en
het voltooide resultaat tonen. Weigeren/annuleren mag geen databasequery uitvoeren.
Bekijk het UI-gedrag in de build die je hebt geïnstalleerd.

## Los de werkruimte op

Gebruik de virtuele omgeving die is geselecteerd in de Python-extensie. Maak een lokale
debugconfiguratie die start `server.py` of de zuivere repository
grens via pytest. Een debugger die wordt gestart `server.py` zonder een MCP-host
kan gewoon op stdin wachten; dat is geen bewijs voor een protocolfout.

Controleer de serveruitvoer op een ontbrekende instelling, een geweigerde databaserol of
een providerstoring. Inspecteer discovery/tool-callberichten zonder bearer
tokens, wachtwoorden, klantrecords of privéverbindingsreeksen naar een issue te kopiëren.

Inspector 2.18.0 is een optionele host voor probleemoplossing, geen vervanging voor
negatieve tests of verondersteld succes. Gebruik een vertrouwde, vastgepinde release en een
UI die alleen via loopback bereikbaar is, lees de instructies voor authenticatie en stel
de proxypoort niet openbaar beschikbaar.

## Configureer meerdere servers bewust

Geef elke server een unieke naam, virtuele omgeving, inloggegeven en store
allowlist. Deel geen veranderlijke "current store" tussen configuraties.
Houd ontwikkel- en productiehosts duidelijk gescheiden. Controleer op dubbele tool-
namen en de toolselectie van de host voordat je een verzoek verstuurt.

Een aangepaste VS Code-extensie is niet vereist voor deze app. Als je er een bouwt als een
geavanceerde oefening, gebruik dan de huidige extensie-API's van VS Code en test tegen de
daadwerkelijk geïnstalleerde host in plaats van een speculatief extensieframework te kopiëren.

## Oefening

Noteer de hostversie, succesvolle detectie, één rapport, één geweigerde opslag-
aanroep en het acceptatiegedrag van MRTR/annuleringsgedrag. Vergelijk het resultaat van de host met de officiële
client. Als de host niet actueel is, gebruik dan de SDK-client in plaats van
de les te downgraden.

Controleer je begrip: een configuratie die alleen Seattle toestaat, moet Redmond afwijzen,
zelfs wanneer de gebruiker erom vraagt. Als de host het doelprotocol niet kan gebruiken,
biedt de SDK-client een aparte manier om de applicatie te controleren.

## Wat je hebt geleerd

Hostconfiguratie start een proces; toolargumenten en server-side
autorisatie blijven elke bewerking bepalen.
[Vorige: testen](../08-Testing/README.md) |
[Volgende: implementatie](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->