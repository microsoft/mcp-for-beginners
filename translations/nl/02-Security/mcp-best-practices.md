# Korte referentie voor MCP-beveiliging

Deze les richt zich op [MCP-specificatie 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referentie op gemiddeld niveau. **Geschatte tijd:** 30 minuten, exclusief
installatie.

**Vereisten:** Voltooi de [beveiligingsles](./README.md) eerst. Een
token- **doelgroep** identificeert de service waarvoor deze bedoeld is; de **scope**
geeft een toegestane bewerking aan. Zie de [geavanceerde termen](./README.md#terms-for-the-advanced-references)
voor OAuth- en verzoekterminologie.

## Leerdoelen

Na het lezen van deze referentie kunt u:

- Identificeer controles voor authenticatie, autorisatie en invoerverwerking voor een tool.
- Leg uit waarom een statusreferentie of inhoudsfilter geen toestemming verleent.

## Hoe u deze naslag kunt gebruiken

Richt je bij een eerste beoordeling op de verplichte beveiligingsmaatregelen, invoervalidatie,
authenticatie en de applicatiestatus. De overige secties bevatten optionele
ideeën voor complexere implementaties, geen lijst met producten die je moet installeren.
Als een tool bijvoorbeeld een bestand leest, controleer dan of de aanroeper dat bestand mag lezen
en of het opgeloste pad binnen de toegestane map blijft.

**Controle:** Is een onvoorspelbare bestandsreferentie voldoende om het lezen te autoriseren?
Nee. Controleer bij elk verzoek wie de aanroeper is en of die toegang heeft tot dat specifieke bestand.
Gebruik de [naslaggids voor toegangscontroles](./mcp-security-controls.md) voor een grondigere beoordeling.

Deze uitgebreide gids beschrijft essentiële beveiligingsrichtlijnen voor
het implementeren van Model Context Protocol (MCP)-systemen gebaseerd op
**MCP-specificatie 2026-07-28** en huidige industrienormen. Deze
richtlijnen behandelen zowel traditionele beveiligingsvraagstukken als AI-specifieke bedreigingen
die uniek zijn voor MCP-implementaties.

Gebruik de [MCP `2026-07-28` specificatie](https://modelcontextprotocol.io/specification/2026-07-28/),
[autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
en [officiële beveiligingsrichtlijnen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
als bron voor protocolvereisten.

## Huidig aanvraagmodel

Stuur de gereserveerde protocolversie, clientidentiteit en mogelijkheden mee in
`_meta` bij elk verzoek. HTTP vereist ook `MCP-Protocol-Version`,
`Mcp-Method`, en `Mcp-Name` voor benoemde bewerkingen. Gebruik `server/discover`;
er is geen handshake of protocolsessie. Valideer Host en Origin voordat u
de aanvraag doorstuurt. Gebruik `resultType` en private cachehints voor gegevens die afhankelijk zijn van de aanroeper.

Gebruik MRTR voor aanvullende invoer, autoriseer elke nieuwe poging opnieuw en koppel beschermde
`requestState` aan de principal, bewerking en vervaldatum. Behandel de uitvoer van tools en
de tekst van resources als niet-vertrouwde gegevens. Gebruik expliciete argumenten en principalgebonden
handles, niet een verbinding, voor de applicatiestatus. Zie de
[volledige checklist voor het aanvraagmodel](./README.md#secure-the-current-request-model)
en [autorisatievoorbeeld](./samples/cimd-dcr-auth/README.md).

## Kritische Beveiligingseisen

### Verplichte Beveiligingscontroles (MOET-eisen)

1. **Tokenvalidatie**: MCP-servers **MOGEN ... NIET** tokens accepteren die niet expliciet voor de MCP-server zelf zijn uitgegeven
2. **Autorisatieverificatie**: MCP-servers die autorisatie implementeren **MOETEN** ALLE binnenkomende verzoeken verifiëren
3. **Toestemming van de gebruiker**: MCP-proxyservers die statische client-ID's van derden gebruiken **MOETEN** expliciete toestemming verkrijgen voor elke MCP-client voordat ze een autorisatieproces doorsturen
4. **Beveiliging van statushandles**: MCP-servers **MOGEN ... NIET** het bezit van een
	statushandle van de toepassing als authenticatie beschouwen en **MOETEN** elk
	verzoek autoriseren dat er een gebruikt

## Kernbeveiligingspraktijken

### 1. Invoervalidatie & Sanitisatie
- **Invoervalidatie**: Valideer toolargumenten aan de hand van schema's en bedrijfsregels. Behandel opgehaalde inhoud als niet-vertrouwd; validatie alleen kan niet elke promptinjectie voorkomen.
- **Afdwingen van parameterschema's**: Implementeer strikte JSON-schemavalidatie voor alle toolparameters en API-invoer
- **Inhoudsfiltering**: Gebruik waar passend detectietools zoals Microsoft Prompt Shields en Azure Content Safety; een geslaagde controle garandeert niet dat de inhoud veilig is
- **Uitvoersanering**: Valideer en saniteer alle modeluitvoer voordat je die aan gebruikers of downstreamsystemen presenteert

### 2. Authenticatie & Autorisatie Uitmuntendheid  
- **Externe identiteitsproviders**: Delegeer authenticatie aan gevestigde identiteitsproviders (Microsoft Entra ID, OAuth 2.1-providers) in plaats van aangepaste authenticatie te implementeren
- **Clientregistratie**: Geef de voorkeur aan Client ID Metadata Documents of voorafgaande registratie; gebruik verouderde Dynamic Client Registration alleen voor compatibiliteit
- **OAuth-ontdekking**: Publiceer RFC 9728-resource metadata en een
  `resource_metadata` uitdaging. Neem RFC 8707 `resource` op in zowel
  autorisatie- en tokenverzoeken
- **PKCE en responsvalidatie**: Gebruik S256. Valideer een aanwezige RFC 9207 `iss`
  door deze vóór de tokenuitwisseling exact te vergelijken, zelfs zonder aankondiging;
  Wijs een ontbrekende `iss` af als ondersteuning was aangekondigd
- **Issuergebonden credentials**: Koppel registraties en tokens aan de issuer;
  registreer opnieuw wanneer u van autorisatieserver wisselt
- **Metadata ophalen**: Pas CIMD-identiteits/omleidingsvalidatie en SSRF-
  controles toe voor opgeloste adressen, omleidingen, DNS-wijzigingen, groottes en time-outs
- **Fijnmazige machtigingen**: Implementeer granulaire, toolspecifieke machtigingen volgens het principe van minimale bevoegdheden
- **Tokenlevenscyclusbeheer**: Gebruik kortlevende toegangstokens met veilige rotatie en correcte audience-validatie
- **Meervoudige verificatie**: Vereis MFA voor menselijke administratieve toegang; gebruik geschikte niet-interactieve inloggegevens voor serviceworkloads

### 3. Veilige Communicatieprotocollen
- **Transportlaagbeveiliging**: Gebruik HTTPS met juiste certificaatvalidatie
	voor externe HTTP MCP-communicatie; gebruik procesisolatie en
	omgevingsreferenties voor lokale stdio-servers
- **End-to-end encryptie**: Implementeer extra versleutellagen voor hoogst gevoelige data tijdens overdracht en in rust
- **Certificaatbeheer**: Onderhoud degelijk certificaatlevenscyclusbeheer met geautomatiseerde verlengingsprocessen
- **Protocolversie-handhaving**: Gebruik MCP `2026-07-28`, neem de vereiste
	versiemetadata op in elk verzoek, en verwerp niet-ondersteunde versies

### 4. Geavanceerde Rate Limiting & Bescherming van Middelen
- **Meerdere lagen rate limiting**: Implementeer rate limiting per gebruiker, referentie,
  operatie, tool, en resource om misbruik te voorkomen
- **Adaptieve rate limiting**: Gebruik op machine learning gebaseerde rate limiting die zich aanpast aan gebruikspatronen en dreigingsindicatoren
- **Resource quota beheer**: Stel passende limieten in voor computationele middelen, geheugengebruik en uitvoeringstijd
- **DDoS-bescherming**: Zet uitgebreide DDoS-beschermings- en verkeersanalysetools in

### 5. Uitgebreide Logging & Monitoring
- **Gestructureerde auditlogging**: Implementeer gedetailleerde, doorzoekbare logs voor alle MCP-operaties, tool-uitvoeringen en beveiligingsgebeurtenissen
- **Realtime beveiligingsmonitoring**: Zet SIEM-systemen in met AI-gestuurde anomaliedetectie voor MCP workloads
- **Privacy-conforme logging**: Log beveiligingsgebeurtenissen met respect voor data privacy eisen en regelgeving
- **Integratie incidentrespons**: Koppel logging-systemen aan geautomatiseerde incidentresponsprocessen

### 6. Verbeterde Veilig Opslagpraktijken
- **Hardware Security Modules**: Gebruik HSM-ondersteunde sleutellagring (Azure Key Vault, AWS CloudHSM) voor kritieke cryptografische operaties
- **Encryptiesleutelbeheer**: Implementeer correcte sleutelrotatie, segregatie en toegangscontrole voor encryptiesleutels
- **Geheimbeheer**: Bewaar alle API-sleutels, tokens en referenties in speciale geheime beheersystemen
- **Data-classificatie**: Classificeer data op basis van gevoeligheidsniveau en pas passende beschermingsmaatregelen toe

### 7. Geavanceerd Tokenbeheer
- **Token passthrough-verbod**: Verbied expliciet token passthrough-patronen die beveiligingscontroles omzeilen
- **Audience-validatie**: Verifieer altijd dat token-audience claims overeenkomen met de bedoelde MCP-serveridentiteit
- **Op claims gebaseerde autorisatie**: Implementeer fijnmazige autorisatie op basis van token claims en gebruikersattributen
- **Token binding**: Valideer dat tokens gericht zijn op de bedoelde MCP-resource en
	bind application state handles server-side aan de geauthenticeerde hoofdgebruiker

### 8. Veilige Application State

- **Cryptografische state handles**: Genereer ondoorzichtige, niet-deterministische handles
	voor state die over meerdere verzoeken wordt gebruikt
- **Gebruiker-specifieke binding**: Bind elke handle server-side aan de geauthenticeerde
	hoofdgebruiker; vertrouw niet op een door de client opgegeven gebruikers-ID
- **Levenscycluscontroles**: Laat handles verlopen en intrekken, en definieer hoe aanroepers
	kunnen herstellen van verouderde state
- **Autorisatie per verzoek**: Controleer autorisatie opnieuw telkens wanneer een handle
	wordt gepresenteerd; een handle is een naam, geen referentie

### 9. AI-specifieke Beveiligingscontroles
- **Verdediging tegen promptinjectie**: Zet Microsoft Prompt Shields in met spotlighting, afbakeningen en datamerkerstechnieken
- **Preventie van toolvergiftiging**: Valideer toolmetadata, monitor op dynamische wijzigingen en verifieer toolintegriteit
- **Validatie van modeloutput**: Scan modeloutputs op mogelijke datalekken, schadelijke inhoud of schendingen van beveiligingsbeleid
- **Bescherming van contextvensters**: Implementeer controles om contextvenstervergiftiging en manipulatie-aanvallen te voorkomen

### 10. Beveiliging van Tooluitvoering
- **Sandboxing van uitvoeringen**: Voer tools uit in gecontaineriseerde, geïsoleerde omgevingen met resourcebeperkingen
- **Bestandssysteemisolatie**: Canonicaliseer paden en los symbolische koppelingen op voordat u
  de toegestane map afdwingt; een padparameter of resource-URI is geen autorisatie
- **Scheiding van bevoegdheden**: Voer tools uit met de minimaal vereiste bevoegdheden en aparte serviceaccounts
- **Netwerkisolatie**: Implementeer netwerksegmentatie voor omgevingen waarin tools worden uitgevoerd
- **Bewaking van uitvoeringen**: Houd de uitvoering van tools in de gaten op afwijkend gedrag, resourcegebruik en beveiligingsschendingen

### 11. Continue Beveiligingsvalidatie
- **Geautomatiseerd beveiligingstesten**: Integreer beveiligingstests in CI/CD-pijplijnen met tools zoals GitHub Advanced Security
- **Kwetsbaarheidsbeheer**: Scan regelmatig alle afhankelijkheden, inclusief AI-modellen en externe services
- **Penetratietesten**: Voer regelmatige beveiligingsevaluaties uit die specifiek gericht zijn op MCP-implementaties
- **Beveiligingscodebeoordelingen**: Implementeer verplichte beveiligingsreviews voor alle MCP-gerelateerde codewijzigingen

### 12. Supply Chain Beveiliging voor AI
- **Componentverificatie**: Verifieer herkomst, integriteit en beveiliging van alle AI-componenten (modellen, embeddings, API's)
- **Afhankelijkheidsbeheer**: Houd actuele inventarissen bij van alle software- en AI-afhankelijkheden met kwetsbaarheidstracking
- **Vertrouwde repositories**: Gebruik geverifieerde, vertrouwde bronnen voor alle AI-modellen, bibliotheken en tools
- **Supply chain monitoring**: Monitor continu op compromitteringen bij AI-serviceproviders en modelrepositories

## Geavanceerde Beveiligingspatronen

### Oude notities

[Roots, Sampling, Logging en DCR zijn verouderd, niet verwijderd](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Geef de voorkeur aan expliciete argumenten, directe LLM-provider-API's, stderr/OpenTelemetry,
en CIMD of voorafgaande registratie. Behouden protocollogging gebruikt per aanvraag
`_meta["io.modelcontextprotocol/logLevel"]`, niet `logging/setLevel`.

### Zero Trust Architectuur voor MCP
- **Nooit vertrouwen, altijd verifiëren**: Implementeer continue verificatie voor alle MCP-deelnemers
- **Microsegmentatie**: Isoleer MCP-componenten met gedetailleerde netwerk- en identiteitscontroles
- **Conditionele toegang**: Implementeer risicogebaseerde toegangscontroles die zich aanpassen aan context en gedrag
- **Continue risicobeoordeling**: Evalueer dynamisch de beveiligingspositie op basis van actuele dreigingsindicatoren

### Privacyvriendelijke AI-implementatie
- **Dataminimalisatie**: Stel alleen de minimaal noodzakelijke data bloot voor elke MCP-operatie
- **Differentiële privacy**: Implementeer privacy-beschermende technieken voor verwerking van gevoelige data
- **Homomorfe encryptie**: Gebruik geavanceerde versleutelingsmethoden voor beveiligde berekeningen op versleutelde data
- **Federated learning**: Implementeer gedistribueerde leerbenaderingen die datalocaliteit en privacy behouden

### Incidentrespons voor AI-systemen
- **AI-specifieke incidentprocedures**: Ontwikkel incidentresponsprocedures op maat van AI- en MCP-specifieke bedreigingen
- **Geautomatiseerde respons**: Implementeer automatische beperking en herstel voor veelvoorkomende AI-beveiligingsincidenten  
- **Forensische mogelijkheden**: Zorg voor forensische gereedheid voor AI-systeemcompromitteringen en datalekken
- **Herstelprocedures**: Stel procedures op voor herstel van AI-modelvergiftiging, promptinjectie-aanvallen en servicecompromitteringen

## Implementatiemiddelen & Normen

### 🏔️ Praktische Beveiligingstraining
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Uitgebreide praktische workshop voor het beveiligen van MCP-servers in Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referentiearchitectuur en implementatierichtlijnen voor OWASP MCP Top 10

### Officiële MCP-documentatie
- [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Huidige MCP-protocolspecificatie
- [MCP Beveiligingsrichtlijnen](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Officiële beveiligingsrichtlijnen
- [MCP Autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP-autorisatiepatronen
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transportvereisten

### Microsoft Beveiligingsoplossingen
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Geavanceerde bescherming tegen promptinjectie
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Uitgebreide AI-inhoudsfiltering
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Enterprise identiteits- en toegangsbeheer
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Veilige geheime opslag en referentiebeheer
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Supply chain en codebeveiligingsscans

### Beveiligingsnormen & Frameworks
- [OAuth 2.1 Beveiligingsrichtlijnen](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Recente OAuth-beveiligingsrichtlijnen
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Risico's van webapplicatiebeveiliging
- [OWASP Top 10 voor LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-specifieke beveiligingsrisico's
- [NIST AI Risicobeheer Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Uitgebreid AI risicobeheer
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Managementsystemen voor informatiebeveiliging

### Implementatierichtlijnen & Tutorials
- [Azure API Management als MCP-authenticatiegateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Patronen voor bedrijfsverificatie
- [Microsoft Entra ID met MCP-servers](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integratie van identiteitsproviders
- [Implementatie van veilige tokenopslag](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Best practices voor tokenbeheer
- [Vertrouwelijke AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Bescherm gegevens en modellen tijdens gebruik met confidential computing

### Geavanceerde beveiligingsbronnen
- [Microsoft-levenscyclus voor beveiligde ontwikkeling](https://www.microsoft.com/sdl) - Beveiligde ontwikkelpraktijken
- [Richtlijnen voor AI-red-teaming](https://learn.microsoft.com/security/ai-red-team/) - AI-specifieke beveiligingstests
- [Dreigingsmodellering voor AI-systemen](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Methodologie voor AI-dreigingsmodellering
- [Privacy-engineering voor AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - AI-technieken die de privacy beschermen

### Compliance & Governance
- [AVG-naleving voor AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Privacy-naleving in AI-systemen
- [Governancekader voor AI](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Verantwoorde implementatie van AI
- [SOC 2 voor AI-diensten](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Beveiligingsmaatregelen voor aanbieders van AI-diensten
- [HIPAA-naleving voor AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Vereisten voor naleving in AI voor de gezondheidszorg

### DevSecOps & Automatisering
- [DevSecOps-pipeline voor AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Beveiligde ontwikkelpijplijnen voor AI
- [Geautomatiseerde beveiligingstests](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Continue beveiligingsvalidatie
- [Beveiliging van Infrastructure as Code](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Veilige infrastructuurimplementatie
- [Containerbeveiliging voor AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Beveiliging van AI-workloadcontainerisatie

### Monitoring & Incidentrespons  
- [Azure Monitor voor AI-workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Uitgebreide bewakingsoplossingen
- [Respons op AI-beveiligingsincidenten](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedures voor AI-specifieke incidenten
- [SIEM voor AI-systemen](https://learn.microsoft.com/azure/sentinel/overview) - Beveiligingsinformatie- en gebeurtenisbeheer
- [Bedreigingsinformatie van Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integreer feeds met bedreigingsinformatie in de beveiligingsbewaking

## 🔄 Continu Verbeteren

### Blijf Op De Hoogte van Ontwikkelende Standaarden
- **MCP Specificatie-updates**: Volg officiële MCP specificatiewijzigingen en beveiligingsadviezen
- **Dreigingsinformatie**: Abonneer op AI-beveiligingsdreigingsfeeds en kwetsbaarheidsdatabanken  
- **Gemeenschapsbetrokkenheid**: Neem deel aan MCP beveiligingscommunity-discussies en werkgroepen
- **Regelmatige Beoordeling**: Voer elk kwartaal een beoordeling van de beveiligingspositie uit en werk praktijken bij

### Bijdragen aan MCP Beveiliging
- **Beveiligingsonderzoek**: Draag bij aan MCP beveiligingsonderzoek en programma's voor het melden van kwetsbaarheden
- **Delen van Best Practices**: Deel beveiligingsimplementaties en geleerde lessen met de community
- **Ontwikkeling van Standaarden**: Neem deel aan de ontwikkeling van MCP-specificaties en het creëren van beveiligingsstandaarden
- **Ontwikkeling van Tools**: Ontwikkel en deel beveiligingstools en -bibliotheken voor het MCP-ecosysteem

---

*Dit document weerspiegelt MCP beveiligingsbest practices per 9 september 2026,
gebaseerd op MCP Specificatie `2026-07-28`. Beveiligingspraktijken moeten regelmatig
worden herzien naarmate het protocol en het dreigingslandschap evolueren.*

## Belangrijkste punt

Autoriseer elke bewerking afzonderlijk, behandel externe inhoud als niet-vertrouwd,
en bescherm de status zonder te vertrouwen op het bezit van een handle.

## Wat Nu?

- Vorige: [Beveiligingsles](./README.md)
- Volgende (optioneel): [Aanbevolen beveiligingspraktijken voor MCP](./mcp-security-best-practices.md)
- Terug naar: [Overzicht van de beveiligingsmodule](./README.md)
- Vervolg de hoofdroute: [Eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->