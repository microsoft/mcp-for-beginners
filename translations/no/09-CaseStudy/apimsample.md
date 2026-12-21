# Kasusstudie: Eksponer REST API i API Management som en MCP-server

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tid:** 20–40 minutter, utenom konfigurering av konto og
klargjøring av skytjenester. Fullfør [dokumentasjonskasuset](./docs-mcp/README.md)
og gå gjennom [sikkerheten](../02-Security/README.md) først. Den kostnadsfrie øvelsen
nedenfor krever bare eksempelscenarioet; den valgfrie portalveiledningen
krever et Azure-abonnement, en API Management-instans, et importert REST
API, VS Code og tilgang til Copilot. Azure-ressurser kan medføre kostnader.

Et API-endepunkt er en adresse for en operasjon. En gateway står foran et
API og bruker konfigurerte regler på forespørsler. Et JSON Web-token (JWT) kan inneholde
krav som brukes til autorisasjon; en hastighetsbegrensning setter et tak på antall forespørsler innenfor et tidsrom.

## Læringsmål

- Forklar hvordan en API-operasjon blir et MCP-verktøy gjennom en gateway.
- Velg en skrivebeskyttet operasjon, og identifiser tilgangs- og hastighetsbegrensningsbehovene.

Azure API Management plasserer en gateway foran API-er. Avhengig av
konfigurasjonen kan den kontrollere legitimasjon, begrense forespørselsfrekvenser og rute
forespørsler til backend-endepunkter. Den tilbyr også
[funksjoner for AI-gateway](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Hvorfor MCP + Azure API Management?

Et MCP-verktøy kan bruke en eksisterende API-operasjon. API Management eksponerer utvalgte
operasjoner gjennom en MCP-server, samtidig som gateway-policyene du konfigurerer, brukes.

## Oversikt

Dette kasuset utforsker hvordan utvalgte API-operasjoner kan eksponeres som MCP-verktøy.

Den valgfrie portalprosessen følger
[instruksjonene for API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Støtte for målversjonen i distribusjonen din må testes separat.
For å kontrollere støtte for MCP 2026-07-28 for Streamable HTTP-endepunktet,
bruk en streng, moderne SDK-klient
til å sende `server/discover`, inspisere `supportedVersions`og teste
`tools/list` samt en skrivebeskyttet `tools/call`. Den
[dokumentasjonsklienten](./docs-mcp/solution/python/README.md) viser
oppdagelsesgrensen; en APIM-distribusjon trenger også sitt eget autentiseringsoppsett.

## Nøkkelfunksjoner

- Velg hvilke operasjoner som eksponeres som verktøy.
- Konfigurer policyer, for eksempel en hastighetsbegrensning, for disse operasjonene.

## Øv uten å distribuere

Se for deg et API med `GET /orders/{id}` og `DELETE /orders/{id}`. Velg den
skrivebeskyttede `GET` operasjonen for et første verktøy. Skriv ned den nødvendige ordre-ID-en,
hvilken tillatelse den som ringer, må ha, og hva som skal skje når ordren
mangler. En hastighetsbegrensning beskytter kapasiteten, men gir ikke tilgang; ikke
eksponer sletteoperasjonen uten et tydelig forretningsbehov og godkjenning.

## Valgfritt: Importer et API

Hvis API Management-instansen din ikke inneholder et API, følger du
[Importer og publiser et backend-API](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Valgfritt: Eksponer et API som en MCP-server

Følg disse trinnene for å eksponere API-endepunktene:

1. Gå til Azure Portal og følgende adresse <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Gå til API Management-instansen din.

1. Velg API-er > MCP-servere > + Opprett ny MCP-server.

1. Velg et REST API som skal eksponeres som en MCP-server, under API.

1. Velg én eller flere API-operasjoner som skal eksponeres som verktøy. Du kan velge alle operasjonene eller bare enkelte.

    ![Velg metodene som skal eksponeres](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Velg **Opprett**.

1. Gå til menyalternativet **API-er** og **MCP-servere**, da skal du se følgende:

    ![Se MCP-serveren i hovedruten](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    MCP-serveren er opprettet, og API-operasjonene er eksponert som verktøy. MCP-serveren vises i ruten MCP-servere. URL-kolonnen viser endepunktet til MCP-serveren, som du kan kalle for testing eller i et klientprogram.

## Valgfritt: Konfigurer policyer

Policyer er XML-regler som brukes på forespørsler. Eksemplet nedenfor begrenser kall
etter klientens IP-adresse. En hastighetsbegrensning erstatter ikke autentisering eller autorisasjon.

Slik konfigurerer du en hastighetsbegrensning for MCP-serveren:

1. Velg **MCP-servere**.

1. i portalen, under API-er.

1. Velg MCP-serveren du opprettet. **Velg**.

1. Policyer (I policyredigereren kan du legge til eller redigere policyene du vil bruke på verktøyene til MCP-serveren. Policyene defineres i XML-format. Du kan for eksempel legge til en policy som begrenser antall kall til verktøyene på MCP-serveren)(i dette eksemplet 5 kall per 30 sekunder per klient-IP-adresse)

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    . Her er XML-kode som setter en hastighetsbegrensning:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Her er et bilde av policyredigereren:

Prøv det

> [!NOTE]
> La oss kontrollere at MCP-serveren fungerer som tiltenkt.
> Azure API Management eksponerer for øyeblikket denne serveren via Streamable `/mcp` HTTP `/sse` endepunktet. Den eldre HTTP+SSE-
> transporten er avviklet og

bør bare brukes med eldre klienter.
VS Code med GitHub Copilot er vertsprogrammet; det oppretter en MCP-klient **for hver konfigurerte server. Bruk** MCP: Add Server
for et innebygd oppsett, og lagre **serveren i** Copilot Global `.mcp.json`.
eller, hvis det tilbys, i en arbeidsområderot. `mcpServers` Disse innebygde plasseringene bruker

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

skjemaet: `.vscode/mcp.json` Ikke bruk
til et nytt Copilot-oppsett. Denne redigererstyrte filen `servers` bruker
[skjemaet for det avviklede Local-harness-oppsettet. Se](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
VS Codes MCP-konfigurasjonsveiledning

for gjeldende plasseringer og informasjon om kompatibilitet.
**Hvis APIM-produktet ditt krever en abonnementsnøkkel, konfigurerer du**. Ocp-Apim-Subscription-Key
Denne tilgangsmekanismen som er spesifikk for APIM, er ikke et `Bearer` OAuth-bærertoken. Oppgi nøkkelen uten et
prefiks, og ikke lagre
den i en delt konfigurasjonsfil. Den innebygde konfigurasjonen kan vise til en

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

miljøvariabel: `APIM_KEY` Angi
i miljøet som er tilgjengelig for Copilot-verten. For en
[OAuth-beskyttet MCP-distribusjon følger du](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
APIMs sikkerhetsveiledning for MCP [og den](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
gjeldende MCP-autorisasjonsspesifikasjonen

; en abonnementsnøkkel erstatter ikke brukerautorisasjon.
De tilknyttede APIM-skjermbildene viser et eldre, redigererstyrt oppsett og stemmer kanskje ikke
med det gjeldende Copilot-grensesnittet. Trinnene i VS Code-grensesnittet og det eksterne endepunktet er ikke

### testet i denne leksjonen.

Bruk Agent-modus
Når du har lagt til serveren via en innebygd Copilot-plassering, åpner du Agent-modus
og kontrollerer om verktøyene vises. Det gjeldende grensesnittet kan være annerledes enn

de tilknyttede skjermbildene, som viser en eldre oppsettsprosess.

![Det skal være et verktøyikon som dette, der verktøyene som eksponeres fra serveren, vises:](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Verktøy fra serveren

    ![Klikk på verktøyikonet, så skal du se en liste over verktøy som dette:](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Verktøy

    ```text
    get information from order 2
    ```

    Skriv en melding i chatten for å kalle verktøyet. Hvis du for eksempel valgte et verktøy for å hente informasjon om en ordre, kan du spørre agenten om en ordre. Her er et eksempel på en melding:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Du får nå opp et verktøyikon som ber deg om å fortsette med å kalle et verktøy. Velg for å fortsette å kjøre verktøyet; da skal du se et resultat som dette:

Kontroller og feilsøk
For et skrivebeskyttet ordreverktøy kan du forvente et svar for en ordre som den som ringer, har
autorisasjon til å lese, eller en tydelig feil hvis ordren ikke finnes. Det nøyaktige svaret
avhenger av backend-systemet; det er ikke sikkert at eksempelordre-ID-en finnes.
[Hvis serveren ikke vises i VS Code, kontrollerer du URL-en og konfigurasjonen opp mot](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
VS Codes MCP-konfigurasjonsveiledning
Ved avviste forespørsler kontrollerer du APIM-abonnementet og autorisasjonspolicyen;
lim aldri inn nøkler i filer som er underlagt kildekodeversjonskontroll. Hvis oppdagelsen mislykkes, kontrollerer du
hvilken protokollversjon den distribuerte gatewayen støtter, i stedet for å anta at et HTTP

## endepunkt er oppdatert.

Sammendrag
Gatewayen eksponerer utvalgte API-operasjoner som verktøy og bruker konfigurerte
policyer. Valg, autorisasjon og hastighetsbegrensning er separate beslutninger.
Fjern eventuelle ressurser som er opprettet for denne øvelsen, når de ikke lenger trengs, i tråd med


## organisasjonens policyer for opprydding og oppbevaring.

Referanser

- [Slik kan du lære mer:](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Opplæring i Azure API Management og MCP (Python-eksempel: Sikre eksterne MCP-servere med Azure API Management)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [eksperimentell](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Lab for MCP-klientautorisasjon](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Bruk Azure API Management-utvidelsen for VS Code til å importere og administrere API-er](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Registrer og oppdag eksterne MCP-servere i Azure API Center](https://github.com/Azure-Samples/AI-Gateway) AI-gateway
- [Flott repo som viser mange AI-funksjoner med Azure API Management](https://azure-samples.github.io/AI-Gateway/)  Workshops om AI-gateway

## Inneholder workshops med Azure Portal, som er en flott måte å begynne å evaluere AI-funksjoner på.

- Hva skjer videre [Forrige valgfrie kasus:](./UpdateADOItemsFromYT.md)
- Azure DevOps og YouTube [Neste valgfrie kasus:](./publora-social-publishing.md)
- Sosial publisering [Tilbake til: Oversikt over kasusstudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->