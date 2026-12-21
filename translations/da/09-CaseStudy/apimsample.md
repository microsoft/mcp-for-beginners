# Casestudie: Eksponér REST API i API Management som en MCP-server

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Tid:** 20–40 minutter, eksklusive kontokonfiguration og
klargøring af cloudressourcer. Gennemfør [dokumentationscasen](./docs-mcp/README.md)
og gennemgå [sikkerheden](../02-Security/README.md) først. Den gratis øvelse
nedenfor kræver kun eksempelscenariet; den valgfrie portalvejledning
kræver et Azure-abonnement, en API Management-instans, et importeret REST
API, VS Code og adgang til Copilot. Azure-ressourcer kan medføre omkostninger.

Et API-slutpunkt er en adresse til en handling. En gateway står foran et
API og anvender konfigurerede regler på anmodninger. Et JSON-webtoken (JWT) kan indeholde
claims, der bruges til autorisation; en hastighedsgrænse begrænser antallet af anmodninger inden for et tidsrum.

## Læringsmål

- Forklar, hvordan en API-handling bliver til et MCP-værktøj via en gateway.
- Vælg en skrivebeskyttet handling, og identificer dens adgangs- og hastighedsbegrænsningsbehov.

Azure API Management placerer en gateway foran API'er. Afhængigt af din
konfiguration kan den kontrollere legitimationsoplysninger, begrænse antallet af anmodninger og dirigere
anmodninger til backend-slutpunkter. Den tilbyder også
[AI-gatewayfunktioner](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Hvorfor MCP + Azure API Management?

Et MCP-værktøj kan bruge en eksisterende API-handling. API Management eksponerer udvalgte
handlinger via en MCP-server, mens de gatewaypolitikker, du konfigurerer, anvendes.

## Oversigt

Dette casestudie undersøger, hvordan udvalgte API-handlinger eksponeres som MCP-værktøjer.

Den valgfrie portalprocedure følger
[vejledningen til API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Understøttelse af målrevisionen i din installation skal testes separat.
Brug en streng moderne SDK-klient til at bekræfte understøttelse af MCP 2026-07-28 for Streamable HTTP-slutpunktet,
til at
sende `server/discover`, inspicere `supportedVersions`og afprøve
`tools/list` samt et skrivebeskyttet `tools/call`. Den
[dokumentationsklient](./docs-mcp/solution/python/README.md) demonstrerer, at
opdagelsesgrænse; en APIM-installation kræver også sin egen godkendelseskonfiguration.

## Nøglefunktioner

- Vælg, hvilke handlinger der eksponeres som værktøjer.
- Konfigurer politikker, f.eks. en hastighedsgrænse, for disse handlinger.

## Øv dig uden at installere

Forestil dig et API med `GET /orders/{id}` og `DELETE /orders/{id}`. Vælg den
skrivebeskyttede `GET` handling som dit første værktøj. Skriv det påkrævede ordre-id ned,
den nødvendige tilladelse for den kaldende part, og hvad der skal ske, hvis ordren
mangler. En hastighedsgrænse beskytter kapaciteten, men giver ikke adgangstilladelse; eksponér ikke
slettehandlingen uden et udtrykkeligt forretningsbehov og en godkendelse.

## Valgfrit: Importér et API

Hvis din API Management-instans ikke indeholder et API, skal du følge
[Importér og publicér et backend-API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Valgfrit: Eksponér et API som en MCP-server

Følg disse trin for at eksponere API-slutpunkterne:

1. Gå til Azure Portal og følgende adresse <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Gå til din API Management-instans.

1. Vælg API'er > MCP-servere > + Opret ny MCP-server.

1. Vælg et REST API, der skal eksponeres som en MCP-server, under API.

1. Vælg en eller flere API-handlinger, der skal eksponeres som værktøjer. Du kan vælge alle handlinger eller kun bestemte handlinger.

    ![Vælg metoder, der skal eksponeres](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Vælg **Opret**.

1. Gå til menupunktet **API'er** og **MCP-servere**, så bør du se følgende:

    ![Se MCP-serveren i hovedruden](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP-serveren oprettes, og API-handlingerne eksponeres som værktøjer. MCP-serveren vises i ruden MCP-servere. Kolonnen URL viser MCP-serverens slutpunkt, som du kan kalde til test eller fra et klientprogram.

## Valgfrit: Konfigurer politikker

Politikker er XML-regler, der anvendes på anmodninger. Følgende eksempel begrænser kald
efter klientens IP-adresse. En hastighedsgrænse erstatter ikke godkendelse eller autorisation.

Sådan konfigurerer du en politik til at begrænse hastigheden for din MCP-server:

1. Vælg **MCP-servere**.

1. Vælg den MCP-server, du oprettede.

1. Vælg **Politikker**.

1. Tilføj eller rediger de politikker, du vil anvende på MCP-serverens værktøjer, i politikeditoren. Politikkerne defineres i XML-format. Du kan f.eks. tilføje en politik, der begrænser kald til MCP-serverens værktøjer (i dette eksempel 5 kald pr. 30 sekunder pr. klient-IP-adresse). Her er XML, der begrænser hastigheden:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Her er et billede af politikeditoren:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Prøv det

Lad os sikre os, at vores MCP-server fungerer som tilsigtet.

> [!NOTE]
> Azure API Management eksponerer i øjeblikket denne server via Streamable
> HTTP- `/mcp` slutpunktet. Den ældre HTTP+SSE- `/sse` transport er udfaset og
> bør kun bruges med ældre klienter.

VS Code med GitHub Copilot er værtsprogrammet; det opretter en MCP-klient
for hver konfigureret server. Brug **MCP: Add Server** til den indbyggede konfiguration, og gem
serveren i **Copilot Global** eller, hvis muligheden vises, i en arbejdsområderod. `.mcp.json`.
Disse indbyggede placeringer bruger `mcpServers` skemaet:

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

Brug ikke `.vscode/mcp.json` til en ny Copilot-konfiguration. Denne editoradministrerede fil
bruger `servers` skemaet for det udfasede Local-harness. Se
[VS Codes vejledning til MCP-konfiguration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
for aktuelle placeringer og oplysninger om kompatibilitet.

Hvis dit APIM-produkt kræver en abonnementsnøgle, skal du konfigurere
**Ocp-Apim-Subscription-Key**. Denne APIM-specifikke adgangsmekanisme er ikke et
OAuth-bearertoken. Angiv nøglen uden et `Bearer` præfiks, og gem den ikke
i en delt konfigurationsfil. Den indbyggede konfiguration kan referere til en
miljøvariabel:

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

Angiv `APIM_KEY` i det miljø, der er tilgængeligt for Copilot-værten. For en
OAuth-beskyttet MCP-installation skal du følge
[APIM's sikkerhedsvejledning for MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
og den [aktuelle MCP-autorisation-specifikation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
en abonnementsnøgle kan ikke erstatte brugerautorisation.

De linkede APIM-skærmbilleder viser en ældre editoradministreret konfiguration og matcher muligvis ikke
den aktuelle Copilot-brugergrænseflade. Trinnene for VS Code-brugergrænsefladen og det eksterne slutpunkt er ikke
blevet testet i denne lektion.

### Brug Agent-tilstand

Når du har tilføjet serveren via en indbygget Copilot-placering, skal du åbne Agent-tilstand
og kontrollere, om dens værktøjer vises. Den aktuelle brugergrænseflade kan afvige fra de
linkede skærmbilleder, som viser en ældre konfigurationsprocedure.

Der bør være et værktøjsikon som vist her, hvor serverens eksponerede værktøjer vises:

![Værktøjer fra serveren](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klik på værktøjsikonet, så bør du se en liste over værktøjer som denne:

    ![Værktøjer](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Skriv en prompt i chatten for at aktivere værktøjet. Hvis du f.eks. har valgt et værktøj, der henter oplysninger om en ordre, kan du spørge agenten om en ordre. Her er et eksempel på en prompt:

    ```text
    get information from order 2
    ```

    Nu vises et værktøjsikon, hvor du bliver bedt om at fortsætte med at kalde et værktøj. Vælg at fortsætte med at køre værktøjet; derefter bør du se et resultat som dette:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrollér og fejlfind

For et skrivebeskyttet ordreværktøj kan du forvente et svar for en ordre, som den kaldende part har
tilladelse til at læse, eller en eksplicit fejl, hvis den ikke findes. Det præcise svar
afhænger af backend-systemet; eksempelordre-id'et findes ikke nødvendigvis.
Hvis serveren ikke vises i VS Code, skal du kontrollere URL'en og konfigurationen i forhold til
[VS Codes vejledning til MCP-konfiguration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Kontrollér APIM-abonnementet og autorisationspolitikken, hvis en anmodning afvises;
indsæt aldrig nøgler i filer, der versionsstyres. Hvis opdagelsen mislykkes, skal du kontrollere
den installerede gateways understøttede protokolversion i stedet for at antage, at et HTTP-
slutpunkt er aktuelt.

## Opsummering

Gatewayen eksponerer udvalgte API-handlinger som værktøjer og anvender konfigurerede
politikker. Valg, autorisation og hastighedsbegrænsning er separate beslutninger.
Fjern eventuelle ressourcer, der er oprettet til denne øvelse, når de ikke længere er nødvendige, i overensstemmelse med
organisationens politikker for oprydning og opbevaring.


## Referencer

Her kan du lære mere:

- [Selvstudium om Azure API Management og MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-eksempel: Beskyt eksterne MCP-servere med Azure API Management (eksperimentel)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorium om MCP-klientautorisation](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Brug Azure API Management-udvidelsen til VS Code til at importere og administrere API'er](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrér og find eksterne MCP-servere i Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI-gateway](https://github.com/Azure-Samples/AI-Gateway) Fantastisk repo, der viser mange AI-funktioner med Azure API Management
- [Workshops om AI-gateway](https://azure-samples.github.io/AI-Gateway/)  Indeholder workshops med Azure Portal, som er en god måde at begynde at evaluere AI-funktioner på.

## Hvad er det næste?

- Forrige valgfrie casestudie: [Azure DevOps og YouTube](./UpdateADOItemsFromYT.md)
- Næste valgfrie casestudie: [Social publicering](./publora-social-publishing.md)
- Tilbage til: [Oversigt over casestudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->