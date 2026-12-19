# Casestudy: REST API in API Management beschikbaar maken als MCP-server

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Duur:** 20–40 minuten, exclusief accountconfiguratie en
cloudinrichting. Voltooi eerst de [documentatiecasus](./docs-mcp/README.md)
en bekijk eerst de [beveiliging](../02-Security/README.md) . Voor de gratis oefening
hieronder is alleen het voorbeeldscenario nodig; voor de optionele portaldoorloop
is een Azure-abonnement, een API Management-exemplaar, een geïmporteerde REST
API, VS Code en Copilot-toegang nodig. Aan Azure-resources kunnen kosten verbonden zijn.

Een API-eindpunt is een adres voor een bewerking. Een gateway staat vóór een
API en past geconfigureerde regels toe op aanvragen. Een JSON-webtoken (JWT) kan
claims bevatten die voor autorisatie worden gebruikt; een snelheidslimiet begrenst het aantal aanvragen binnen een tijdsvenster.

## Leerdoelen

- Uitleggen hoe een API-bewerking via een gateway een MCP-tool wordt.
- Een alleen-lezenbewerking selecteren en de benodigde toegangs- en snelheidslimieten bepalen.

Azure API Management plaatst een gateway vóór API's. Afhankelijk van je
configuratie kan deze referenties controleren, aanvraagfrequenties beperken en
aanvragen naar back-endeindpunten routeren. Het biedt ook
[AI-gatewaymogelijkheden](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Waarom MCP + Azure API Management?

Een MCP-tool kan een bestaande API-bewerking gebruiken. API Management stelt geselecteerde
bewerkingen beschikbaar via een MCP-server en past daarbij de gatewaybeleidsregels toe die je configureert.

## Overzicht

In deze casus onderzoeken we hoe geselecteerde API-bewerkingen als MCP-tools beschikbaar kunnen worden gemaakt.

De optionele portaalworkflow volgt de
[instructies voor API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
De ondersteuning van je implementatie voor de doelrevisie moet afzonderlijk worden getest.
Gebruik een
strikte moderne SDK-client
om te verzenden `server/discover`, te inspecteren `supportedVersions`en te testen
`tools/list` en een alleen-lezen `tools/call`. De
[documentatieclient](./docs-mcp/solution/python/README.md) toont die
ontdekkingsgrens; voor een APIM-implementatie is ook een eigen configuratie voor verificatie nodig.

## Belangrijkste functies

- Selecteren welke bewerkingen als tools beschikbaar worden gemaakt.
- Beleidsregels configureren, zoals een snelheidslimiet, voor die bewerkingen.

## Oefenen zonder implementatie

Stel je een API voor met `GET /orders/{id}` en `DELETE /orders/{id}`. Kies de
alleen-lezen `GET` bewerking als eerste tool. Noteer het vereiste order-ID,
de vereiste machtiging van de aanroeper en wat er moet gebeuren als de bestelling
ontbreekt. Een snelheidslimiet beschermt de capaciteit, maar verleent geen toegang; stel de verwijderbewerking niet beschikbaar zonder expliciete zakelijke noodzaak en goedkeuring.
Verwijderbewerking

## Optioneel: een API importeren

Als je API Management-exemplaar geen API bevat, volg je
[Een back-end-API importeren en publiceren](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Optioneel: een API beschikbaar maken als MCP-server

Voer de volgende stappen uit om de API-eindpunten beschikbaar te maken:

1. Ga naar de Azure-portal en het volgende adres <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Ga naar je API Management-exemplaar.

1. Selecteer API's in het linkermenu > MCP-servers > + Nieuwe MCP-server maken.

1. Selecteer onder API een REST API die je als MCP-server beschikbaar wilt maken.

1. Selecteer een of meer API-bewerkingen die je als tools beschikbaar wilt maken. Je kunt alle bewerkingen selecteren of alleen specifieke bewerkingen.

    ![Selecteer de methoden die je beschikbaar wilt maken](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Selecteer **Maken**.

1. Ga naar de menuoptie **API's** en **MCP-servers**, Daar zou het volgende moeten worden weergegeven:

    ![De MCP-server in het hoofdvenster weergeven](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    De MCP-server is gemaakt en de API-bewerkingen zijn als tools beschikbaar gemaakt. De MCP-server staat in het deelvenster MCP-servers. In de kolom URL staat het eindpunt van de MCP-server, dat je kunt aanroepen om te testen of vanuit een clienttoepassing.

## Optioneel: beleidsregels configureren

Beleidsregels zijn XML-regels die op aanvragen worden toegepast. In het volgende voorbeeld worden aanroepen
op basis van het IP-adres van de client beperkt. Een snelheidslimiet vervangt verificatie of autorisatie niet.

Zo stel je een beleidsregel in om het aantal aanvragen voor je MCP-server te beperken:

1. Selecteer in de portal onder API's **MCP-servers**.

1. Selecteer de MCP-server die je hebt gemaakt.

1. Selecteer in het linkermenu onder MCP **Beleidsregels**.

1. Voeg in de beleidseditor de beleidsregels toe die je op de tools van de MCP-server wilt toepassen, of bewerk ze. De beleidsregels zijn gedefinieerd in XML-indeling. Je kunt bijvoorbeeld een beleidsregel toevoegen om het aantal aanroepen van de tools van de MCP-server te beperken (in dit voorbeeld: 5 aanroepen per 30 seconden per IP-adres van de client). Hieronder staat XML waarmee het aantal aanroepen wordt beperkt:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Hier zie je een afbeelding van de beleidseditor:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Probeer het uit

Laten we controleren of onze MCP-server naar verwachting werkt.

> [!NOTE]
> Azure API Management stelt deze server momenteel beschikbaar via het Streamable
> HTTP `/mcp` eindpunt. Het oudere HTTP+SSE- `/sse` transport is verouderd en
> moet alleen met oudere clients worden gebruikt.

VS Code met GitHub Copilot is de hosttoepassing; deze maakt een MCP-client
voor elke geconfigureerde server. Gebruik voor de ingebouwde configuratie **MCP: Server toevoegen** en sla
de server op in **Copilot Global** of, indien beschikbaar, in een hoofdmap van een werkruimte. `.mcp.json`.
Deze ingebouwde bestemmingen gebruiken het `mcpServers` schema:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Gebruik `.vscode/mcp.json` niet voor een nieuwe Copilot-configuratie. Dat door de editor beheerde bestand
gebruikt het `servers` schema voor de verouderde lokale harness. Zie
[de MCP-configuratiehandleiding van VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor actuele bestemmingen en compatibiliteitsinformatie.

Als je APIM-product een abonnementssleutel vereist, configureer je
**Ocp-Apim-Subscription-Key**. Dit toegangsmiddel dat specifiek is voor APIM is geen
OAuth-bearertoken. Geef de sleutel op zonder een `Bearer` voorvoegsel en sla
deze niet op in een gedeeld configuratiebestand. In de ingebouwde configuratie kan naar een
omgevingsvariabele worden verwezen:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Stel `APIM_KEY` in de omgeving die beschikbaar is voor de Copilot-host. Volg voor een
met OAuth beveiligde MCP-implementatie de
[beveiligingsrichtlijnen voor MCP van APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
en de [actuele MCP-autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
een abonnementssleutel is geen vervanging voor gebruikersautorisatie.

De gekoppelde APIM-schermafbeeldingen tonen een eerdere, door de editor beheerde configuratie en komen mogelijk niet
overeen met de huidige Copilot-gebruikersinterface. De UI-stappen voor VS Code en het externe eindpunt zijn
in deze les niet getest.

### Agentmodus gebruiken

Open na het toevoegen van de server via een ingebouwde Copilot-bestemming de Agentmodus
en controleer of de tools worden vermeld. De huidige gebruikersinterface kan afwijken van de
gekoppelde schermafbeeldingen, die een eerdere configuratiestroom tonen.

Er zou een pictogram Tools moeten staan, zoals hieronder, met daarin de tools die beschikbaar zijn gemaakt via je server:

![Tools van de server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klik op het pictogram Tools; je zou dan een lijst met tools moeten zien, zoals hieronder:

    ![Tools](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Voer in de chat een prompt in om de tool aan te roepen. Als je bijvoorbeeld een tool hebt geselecteerd om informatie over een bestelling op te halen, kun je de agent naar een bestelling vragen. Hier is een voorbeeldprompt:

    ```text
    get information from order 2
    ```

    Je ziet nu een toolpictogram met de vraag of je een tool wilt aanroepen. Selecteer dit om de tool uit te voeren; vervolgens zou je ongeveer de volgende uitvoer moeten zien:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Controleren en problemen oplossen

Voor een alleen-lezenbestellingstool wordt een antwoord verwacht voor een bestelling die de aanroeper mag lezen,
of een expliciete foutmelding als deze niet bestaat. Het exacte antwoord
hangt af van de back-end; het voorbeeldorder-ID hoeft niet te bestaan.
Als de server niet wordt vermeld in VS Code, controleer dan de URL en configuratie aan de hand van
[de MCP-configuratiehandleiding van VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. Controleer bij een geweigerde aanvraag het APIM-abonnement en het autorisatiebeleid;
plak sleutels nooit in bestanden die onder versiebeheer staan. Als het ontdekken mislukt, controleer dan de
ondersteunde protocolversie van de geïmplementeerde gateway in plaats van ervan uit te gaan dat een HTTP-
eindpunt actueel is.

## Samenvatting

De gateway stelt geselecteerde API-bewerkingen beschikbaar als tools en past geconfigureerde
beleidsregels toe. Selectie, autorisatie en snelheidsbeperking zijn afzonderlijke beslissingen.
Verwijder resources die voor deze oefening zijn gemaakt zodra je ze niet meer nodig hebt, volgens
het opschonings- en bewaarbeleid van je organisatie.


## Verwijzingen

Hier vind je meer informatie:

- [Zelfstudie over Azure API Management en MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-voorbeeld: externe MCP-servers beveiligen met Azure API Management (experimenteel)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Practicum voor MCP-clientautorisatie](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [De Azure API Management-extensie voor VS Code gebruiken om API's te importeren en te beheren](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Externe MCP-servers registreren en ontdekken in Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI-gateway](https://github.com/Azure-Samples/AI-Gateway) Een uitstekende opslagplaats met veel AI-mogelijkheden van Azure API Management
- [AI-gatewayworkshops](https://azure-samples.github.io/AI-Gateway/)  Bevat workshops met de Azure-portal, een uitstekende manier om AI-mogelijkheden te gaan evalueren.

## Volgende stappen

- Vorige optionele casus: [Azure DevOps en YouTube](./UpdateADOItemsFromYT.md)
- Volgende optionele casus: [Sociaal publiceren](./publora-social-publishing.md)
- Terug naar: [Overzicht van casestudy's](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->