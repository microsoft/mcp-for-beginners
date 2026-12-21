# Microsoft Entra ID- en MCP-autorisatie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
De lokale Python-oefeningen gebruiken Python **3.13.17**, `mcp` **2.3.0**, en
`azure-identity` **1.27.0**. Het beveiligde
[Java-voorbeeld](../mcp-oauth2-demo/README.md) gebruikt Java **25.0.5.1+2**,
Spring AI **2.1.0**, en MCP Java SDK **2.2.0**.

**Fase 3 · Gemiddeld · Geschatte duur: 60–120 minuten**, exclusief installatie,
downloads en cloudinrichting. Voltooi eerst [Beveiliging van module 02](../../02-Security/README.md),
[Eenvoudige authenticatie](../../03-GettingStarted/11-simple-auth/README.md),
en de [lokale OAuth-les](../mcp-oauth2-demo/README.md).

Microsoft Entra ID is een identiteitsprovider. Deze geeft tokens uit die een afzonderlijk
geconfigureerde MCP-server kan valideren; alleen een toepassing registreren
beveiligt geen eindpunt.

In de onderstaande stroom worden deze termen gebruikt:

| Term | Betekenis |
| --- | --- |
| Uitgever | De autorisatieserver die een token heeft uitgegeven |
| Doelgroep | De resource waarvoor het token bedoeld is |
| Scope of rol | Een aangevraagde of toegekende machtiging voor een bewerking |
| JWT | Een JSON Web Token met ondertekende claims, zoals de uitgever en doelgroep |
| OIDC | OpenID Connect, een identiteitslaag op basis van OAuth |
| SSRF | Server-side request forgery: een server ertoe brengen een onbedoelde bestemming op te halen |
| PKCE | Proof Key for Code Exchange, waarmee een autorisatiecode wordt gekoppeld aan de client die deze heeft aangevraagd |
| CIMD | Client ID Metadata Documents, een manier om clientregistratiegegevens te publiceren |
| DCR | Dynamic Client Registration, een registratiemechanisme dat in de huidige MCP-specificatie is verouderd |

## Leerdoelen

- Maak onderscheid tussen openbare en vertrouwelijke OAuth-clients en MCP-servers.
- Plan Entra-registraties voor een externe MCP-resource.
- Valideer bij elke bewerking de doelgroep, uitgever, scopes en toepassingsrollen.
- Houd MCP-autorisatie gescheiden van downstream Foundry-referenties.
- Test lokale autorisatiegrenzen voordat je een implementatie uitvoert die afhankelijk is van referenties.

## Rollen en stroom

De MCP-server is een beveiligde resource. De MCP-client verkrijgt een toegangstoken
voor die resource. Entra ID is de externe identiteits- en
autorisatieprovider; het model is geen van deze onderdelen.

Een desktop- of browsertoepassing is doorgaans een **openbare client**, ongeacht of de
MCP-server lokaal of op afstand is. De toepassing kan een clientgeheim niet veilig opslaan.
Een daemon met beveiligde referenties is een **vertrouwelijke client**. De locatie van de server
bepaalt op zichzelf niet het type client.

Voor een interactieve HTTP-client:

1. Lees de 401-uitdaging van de server en de Protected Resource Metadata uit RFC 9728.
2. Ontdek de geselecteerde autorisatieserver via gevalideerde OAuth/OIDC-metagegevens.
3. Gebruik een vooraf geregistreerde client of CIMD als de provider dit ondersteunt.
4. Vraag de autorisatiecodestroom met PKCE S256 aan, met state-bescherming en de
   RFC 8707 `resource` resource-indicator voor deze MCP-resource.
5. Vergelijk vóór het inwisselen van de code elke aanwezige autorisatieantwoordwaarde
   `iss` exact met de vastgelegde uitgever. Als metagegevens ondersteuning voor de uitgever
   aankondigen, wijs dan ook een ontbrekende `iss` af.
6. Neem dezelfde resource-indicator op in het tokenverzoek.
7. Verstuur het aan de doelgroep gebonden toegangstoken bij elk MCP HTTP-verzoek.

Normaliseer de uitgever in een autorisatieantwoord niet voordat je deze vergelijkt.
Bewaar referenties bij de autorisatieserver die ze heeft uitgegeven, niet alleen onder de
weergavenaam van de server. DCR is verouderd; als je dit voor compatibiliteit blijft ondersteunen,
gebruik dan de juiste `application_type` registratie die aan de uitgever is gebonden.

Entra-toepassingsregistraties en ondersteunde tokenparameters zijn afhankelijk van je
tenant en de gekozen stroom. Valideer de integratie aan de hand van de actuele
Entra- en MCP-richtlijnen; beweer niet dat een protocol wordt nageleefd enkel omdat een
generiek OAuth-bearertoken werkt.

## Configureer een externe resource bewust

Registreer een resourcetoepassing en stel beperkt toegankelijke gedelegeerde
machtigingen en/of toepassingsrollen beschikbaar. Registreer de client afzonderlijk met het
juiste type openbare/of vertrouwelijke client en exacte omleidings-URI's. Gebruik een
vertrouwde uitgever die specifiek is voor de tenant, tenzij je expliciet een beleid voor vertrouwen in meerdere tenants hebt geïmplementeerd en
getest.

De resourceserver moet de JWT-handtekening valideren met de vertrouwde sleutels van de uitgever, evenals de
uitgever, verwachte doelgroep, tijdclaims en de scopes of rollen
die voor elke tool vereist zijn. Elk token van een vertrouwde tenant accepteren is
niet voldoende. Cache sleutels veilig en ondersteun sleutelrotatie; schakel handtekening-
of geldigheidsduurvalidatie niet uit als het ophalen van metagegevens mislukt.

Publiceer correcte metagegevens voor beveiligde resources en een bruikbare uitdaging via
je MCP-toepassing of gateway. Alleen een Entra-toepassingsregistratie
publiceert geen metagegevens volgens RFC 9728 voor je MCP-eindpunt.

## Transport- en toepassingsmaatregelen

Serveer externe eindpunten via HTTPS. Laat lokale HTTP luisteren op `127.0.0.1` en
valideer Host en Origin aan de hand van expliciete allowlists om DNS
rebinding tegen te gaan. Behandel het ophalen van OAuth-/CIMD-metagegevens als een SSRF-grens, inclusief controles op
omleidingen en het opnieuw oplossen van DNS.

Geef een inkomend Foundry- of Graph-token niet ongewijzigd door aan MCP, en geef een MCP-token ook niet
ongewijzigd door aan een downstream-resource. Verkrijg afzonderlijke, geautoriseerde downstream-
referenties. Als je optreedt als OAuth-proxy, dwing dan gebruikersconsent per client af
voordat de upstream-stroom begint; een bestaande upstream-consentcookie is niet voldoende.

MCP is stateless: clientmetagegevens vormen geen identiteit. Wanneer een toepassing
status tussen verzoeken opslaat, koppel dan toegang aan de gevalideerde aanroeper en controleer de
autorisatie opnieuw bij elk gebruik. De beveiligingschecklist van fase 5 [beveiligingschecklist](../mcp-security/README.md)
behandelt handles en verzoeken met meerdere rondes uitgebreider.

## Oefen met de autorisatiegrens

Gebruik de [MCP-begroeting met OAuth-beveiliging](../mcp-oauth2-demo/README.md) om metagegevens,
resourcegebonden tokens, handhaving van uitgever-/en doelgroepcontrole en moderne toolaanroepen te leren kennen.
De autorisatieserver in dit proces is een lokale fixture voor machine-naar-machineverkeer,
**geen Entra ID**, en biedt geen ondersteuning voor browser-PKCE of CIMD.

De [Foundry-bridge](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
gebruikt `DefaultAzureCredential` voor de afzonderlijke cloudverbinding en een
officiële moderne MCP-client voor een lokaal subprocess. De tests mocken Foundry
en testen de grenzen voor goedkeuring en opschoning zonder referenties.

De lokale oefening omvat geen live Entra-aanmelding, tenantconsent, ontdekking van externe
autorisatieservers of Azure-implementatie. Hiervoor zijn een
geconfigureerde tenant en resources nodig. Voer deze tests uit voordat je een
implementatie beschrijft als beveiligd door Entra ID.

## Oefening

Documenteer de beoogde uitgever, de URI van de MCP-resource, de/doelgroep, gedelegeerde scopes of
toepassingsrollen, omleidings-URI en het clienttype. Test een onjuiste uitgever, een onjuiste
doelgroep, een verlopen token, een ontbrekende scope, gewijzigde metagegevens en geweigerde consent.
Plak nooit echte tokens in broncode, notebooks, testfixtures of issuebeschrijvingen.

Raadpleeg voor een lokale controle de `mvn clean verify` opdracht
van het OAuth-voorbeeld. De tests moeten eindigen met `BUILD SUCCESS` en resourcegebonden
autorisatie zonder Entra-tenant aantonen. Als een lokale controle mislukt, gebruik dan de Maven-
foutmelding en de stappen voor probleemoplossing in de OAuth-les voordat je verdergaat.

## Controleer je begrip

Geeft een geldig token van je tenant automatisch toegang tot elke MCP-tool?
Nee. De server moet ook de beoogde doelgroep valideren en de scopes
of rollen controleren die voor elke bewerking vereist zijn. De lokale oefening verifieert geen
live Entra-implementatie.

## Verwijzingen

- [MCP-autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Best practices voor MCP-beveiliging](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft Identity Platform](https://learn.microsoft.com/entra/identity-platform/)
- [Entra-authenticatie in Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Wat volgt

**Vorige:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Volgende:** [MCP-implementaties testen](../../03-GettingStarted/08-testing/README.md),
en daarna implementeren.
Bekijk opnieuw [Foundry-agentintegratie](../mcp-foundry-agent-integration/README.md)
in fase 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->