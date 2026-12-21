# Fallstudie: Exponera ett REST-API i API Management som en MCP-server

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medelsvår. **Tid:** 20–40 minuter, exklusive kontoinställning och
molnprovisionering. Slutför [dokumentationsfallet](./docs-mcp/README.md)
och läs igenom [säkerheten](../02-Security/README.md) först. Övningen utan kostnad
nedan kräver endast exempelscenariot; den valfria portalgenomgången
kräver en Azure-prenumeration, en API Management-instans, ett importerat REST-
API, VS Code och Copilot-åtkomst. Azure-resurser kan medföra kostnader.

En API-slutpunkt är en adress till en operation. En gateway står framför ett
API och tillämpar konfigurerade regler på begäranden. En JSON Web Token (JWT) kan innehålla
anspråk som används för auktorisering; en hastighetsbegränsning begränsar antalet begäranden under en tidsperiod.

## Lärandemål

- Förklara hur en API-operation blir ett MCP-verktyg via en gateway.
- Välja en skrivskyddad operation och identifiera dess åtkomst- och hastighetsbegränsningsbehov.

Azure API Management placerar en gateway framför API:er. Beroende på din
konfiguration kan den kontrollera autentiseringsuppgifter, begränsa begärandefrekvensen och dirigera
begäranden till backend-slutpunkter. Den erbjuder även
[funktioner för AI-gateway](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Varför MCP + Azure API Management?

Ett MCP-verktyg kan använda en befintlig API-operation. API Management exponerar utvalda
operationer via en MCP-server samtidigt som de gateway-principer du konfigurerar tillämpas.

## Översikt

I det här fallet undersöks hur utvalda API-operationer exponeras som MCP-verktyg.

Det valfria portalflödet följer
[instruktionerna för API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Stödet i din distribution för målrevisionen måste testas separat.
För att verifiera stöd för MCP 2026-07-28 för Streamable HTTP-slutpunkten
använder du en strikt modern SDK-klient
för att skicka `server/discover`, inspektera `supportedVersions`och testa
`tools/list` samt en skrivskyddad `tools/call`. Den
[dokumentationsklienten](./docs-mcp/solution/python/README.md) visar den
upptäcktsgränsen; en APIM-distribution behöver även en egen autentiseringskonfiguration.

## Viktiga funktioner

- Välja vilka operationer som exponeras som verktyg.
- Konfigurera principer, till exempel en hastighetsbegränsning, för dessa operationer.

## Öva utan att distribuera

Föreställ dig ett API med `GET /orders/{id}` och `DELETE /orders/{id}`. Välj den
skrivskyddade `GET` operationen för ett första verktyg. Skriv ner dess obligatoriska order-ID,
vilken behörighet anroparen behöver och vad som ska hända när ordern
saknas. En hastighetsbegränsning skyddar kapaciteten men ger inte åtkomstbehörighet; exponera inte
borttagningsoperationen utan ett uttryckligt affärsbehov och godkännande.

## Valfritt: Importera ett API

Om din API Management-instans inte innehåller ett API följer du
[Importera och publicera ett backend-API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Valfritt: Exponera ett API som en MCP-server

Följ dessa steg för att exponera API-slutpunkterna:

1. Gå till Azure Portal och följande adress <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Gå till din API Management-instans.

1. Välj API:er > MCP-servrar > + Skapa ny MCP-server.

1. Under API väljer du ett REST-API att exponera som en MCP-server.

1. Välj en eller flera API-operationer att exponera som verktyg. Du kan välja alla operationer eller endast vissa.

    ![Välj metoder att exponera](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Välj **Skapa**.

1. Gå till menyalternativet **API:er** och **MCP-servrar**, så bör du se följande:

    ![Visa MCP-servern i huvudfönstret](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP-servern skapas och API-operationerna exponeras som verktyg. MCP-servern visas i fönstret MCP-servrar. Kolumnen URL visar MCP-serverns slutpunkt, som du kan anropa för testning eller från ett klientprogram.

## Valfritt: Konfigurera principer

Principer är XML-regler som tillämpas på begäranden. Följande exempel begränsar anrop
baserat på klientens IP-adress. En hastighetsbegränsning ersätter inte autentisering eller auktorisering.

Så här kan du konfigurera en princip för att begränsa anropsfrekvensen för MCP-servern:

1. I portalen väljer du under API:er **MCP-servrar**.

1. Välj den MCP-server du skapade.

1. Välj under MCP i den vänstra menyn **Principer**.

1. Lägg till eller redigera de principer du vill tillämpa på MCP-serverns verktyg i principredigeraren. Principerna definieras i XML-format. Du kan till exempel lägga till en princip för att begränsa anrop till MCP-serverns verktyg (i det här exemplet 5 anrop per 30 sekunder och klient-IP-adress). Här är XML-kod som begränsar anropsfrekvensen:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Här är en bild av principredigeraren:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Prova själv

Låt oss kontrollera att MCP-servern fungerar som avsett.

> [!NOTE]
> Azure API Management exponerar för närvarande den här servern via Streamable
> HTTP `/mcp` slutpunkten. Den äldre transporten HTTP+SSE `/sse` är föråldrad och
> bör endast användas med äldre klienter.

VS Code med GitHub Copilot är värdprogrammet; det skapar en MCP-klient
för varje konfigurerad server. För inbyggd konfiguration använder du **MCP: Lägg till server** och sparar
servern i **Copilot Global** eller, om alternativet visas, i roten av arbetsytan `.mcp.json`.
Dessa inbyggda mål använder `mcpServers` schemat:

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

Använd inte `.vscode/mcp.json` för en ny Copilot-konfiguration. Den filen hanteras av redigeraren och
använder `servers` schemat för den föråldrade lokala miljön. Se
[VS Codes konfigurationsguide för MCP](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
för aktuella mål och kompatibilitetsinformation.

Om din APIM-produkt kräver en prenumerationsnyckel konfigurerar du
**Ocp-Apim-Subscription-Key**. Den här APIM-specifika åtkomstmekanismen är inte en
OAuth-bärartoken. Ange nyckeln utan ett `Bearer` prefix och lagra den inte
i en delad konfigurationsfil. Den inbyggda konfigurationen kan hänvisa till en
miljövariabel:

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

Ange `APIM_KEY` i den miljö som Copilot-värden har tillgång till. Följ
för en MCP-distribution som skyddas med OAuth
[APIM:s säkerhetsvägledning för MCP](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
och [den aktuella MCP-auktoriseringsspecifikationen](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
en prenumerationsnyckel ersätter inte användarauktorisering.

De länkade APIM-skärmbilderna visar en tidigare konfiguration som hanterades av redigeraren och kanske inte
stämmer med det aktuella Copilot-gränssnittet. Användargränssnittsstegen i VS Code och fjärrslutpunkten har inte
testats i den här lektionen.

### Använd Agent-läget

När du har lagt till servern via ett inbyggt Copilot-mål öppnar du Agent-läget
och kontrollerar om dess verktyg visas. Det aktuella gränssnittet kan skilja sig från de
länkade skärmbilderna, som visar ett tidigare konfigurationsflöde.

Det bör finnas en verktygsikon som den här, där serverns exponerade verktyg visas:

![Verktyg från servern](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klicka på verktygsikonen så bör du se en lista med verktyg som den här:

    ![Verktyg](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Skriv en fråga i chatten för att anropa verktyget. Om du till exempel har valt ett verktyg för att hämta information om en order kan du fråga agenten om en order. Här är ett exempel på en fråga:

    ```text
    get information from order 2
    ```

    Nu visas en verktygsikon som ber dig bekräfta att verktyget ska anropas. Välj att fortsätta köra verktyget; då bör du se ett resultat som det här:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kontrollera och felsök

För ett skrivskyddat orderverktyg förväntas ett svar för en order som anroparen har
behörighet att läsa, eller ett uttryckligt fel om den inte finns. Det exakta svaret
beror på backend-systemet; det är inte säkert att exempelorderns ID finns.
Om servern inte visas i VS Code kontrollerar du URL:en och konfigurationen mot
[VS Codes konfigurationsguide för MCP](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Kontrollera APIM-prenumerationen och auktoriseringsprincipen om en begäran avvisas;
klistra aldrig in nycklar i filer som versionshanteras. Om upptäckten misslyckas kontrollerar du
vilken protokollversion den distribuerade gatewayen stöder i stället för att anta att en HTTP-
slutpunkt är aktuell.

## Sammanfattning

Gatewayen exponerar utvalda API-operationer som verktyg och tillämpar konfigurerade
principer. Val, auktorisering och hastighetsbegränsning är separata beslut.
Ta bort eventuella resurser som skapats för övningen när de inte längre behövs, i enlighet med
organisationens principer för rensning och lagring.


## Referenser

Så här kan du läsa mer:

- [Självstudiekurs om Azure API Management och MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Python-exempel: Skydda fjärr-MCP-servrar med Azure API Management (experimentell)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboration om MCP-klientauktorisering](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Använd Azure API Management-tillägget för VS Code för att importera och hantera API:er](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrera och upptäck fjärr-MCP-servrar i Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [AI-gateway](https://github.com/Azure-Samples/AI-Gateway) Utmärkt repo som visar många AI-funktioner med Azure API Management
- [Workshoppar om AI-gateway](https://azure-samples.github.io/AI-Gateway/)  Innehåller workshoppar med Azure Portal, ett utmärkt sätt att börja utvärdera AI-funktioner.

## Vad händer härnäst

- Föregående valfria fall: [Azure DevOps och YouTube](./UpdateADOItemsFromYT.md)
- Nästa valfria fall: [Social publicering](./publora-social-publishing.md)
- Tillbaka till: [Översikt över fallstudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->