# Beveiligingsrichtlijnen voor MCP

Deze les richt zich op [MCP-specificatie 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Referentie voor gemiddeld tot gevorderd niveau. **Geschatte tijd:** 30 minuten,
exclusief installatie.

**Vereisten:** Voltooi eerst de [beveiligingsles](./README.md) eerst. Een
**JWT** is een tokenindeling die claims bevat; de doelgroep ervan geeft aan voor welke
service het token bedoeld is en het bereik geeft aan welke bewerkingen zijn toegestaan. De
[geavanceerde termen](./README.md#terms-for-the-advanced-references) lichten MRTR,
PKCE en clientregistratie toe.

## Leerdoelen

Na het lezen van deze referentie kunt u:

- Tokenvalidatie, eigenaarschap van de status en controles van toolinhoud van elkaar onderscheiden.
- Bepalen welke onderdelen van de beveiligingschecklist van toepassing zijn op een serverbeoordeling.

## Een beoordelingspad kiezen

Begin met tok beveiliging, status-handles, AI-specifieke bedreigingen en machtigingen
(secties 1–4). Secties 5–12 behandelen optionele operationele en bedrijfsbrede
praktijken. Bepaal voor elke beheersmaatregel welk onderdeel deze afdwingt en welk
bewijs u zou onderzoeken; een checklist alleen beveiligt geen server.

**Controle:** Als een aanroeper een geldig token voor een andere server aanbiedt, moet
deze server het dan accepteren? Nee. Een token moet voor deze server zijn uitgegeven en aan de
autorisatievereisten voldoen, waaronder eventuele vereiste scopes.

> **Belangrijk:** Dit document is gebaseerd op
> [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> en de officiële
> [Beveiligingsrichtlijnen voor MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Volg de [autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en de [huidige checklist voor het aanvraagmodel](./README.md#secure-the-current-request-model).
Gebruik het [uitvoerbare autorisatievoorbeeld](./samples/cimd-dcr-auth/README.md) om
JWT-validatie per aanvraag en bewerkingsspecifieke scopes te oefenen.

## Huidige protocolgrenzen

MCP `2026-07-28` is staatloos: er zijn geen `initialize`protocolsessieheaders of
zelfstandige GET-stream. Ontdek mogelijkheden met `server/discover` en verzend
de gereserveerde `_meta` velden bij elke aanvraag. Spiegel bij HTTP de versie,
methode en benoemde bewerking in `MCP-Protocol-Version`, `Mcp-Method`, en
`Mcp-Name`. Valideer `Host` en een aanwezige `Origin`.

Resultaten bevatten `resultType`; houd cache-aanwijzingen die afhankelijk zijn van de aanroeper privé en
autoriseer gecachete leesbewerkingen opnieuw. Aanvullende invoer gebruikt MRTR, geen onafhankelijke
door de server geïnitieerde aanvragen. Koppel integriteitsbeschermde `requestState` aan de
aanroeper, oorspronkelijke bewerking en vervaltijd; autoriseer nieuwe pogingen opnieuw en dwing
eenmalig gebruik af wanneer dat vereist is.

## 🏔️ Praktijkgerichte beveiligingstraining

Voor praktische implementatie-ervaring bevelen we de **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** aan — een uitgebreide, begeleide expeditie om MCP-servers in Azure te beveiligen. De workshop behandelt alle risico's van de OWASP MCP Top 10 volgens de methode 'kwetsbaar → misbruiken → oplossen → valideren'.

Alle praktijken in dit document sluiten aan op de **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** voor implementatierichtlijnen die specifiek zijn voor Azure.

## Essentiële beveiligingspraktijken voor MCP-implementaties

Het Model Context Protocol brengt unieke beveiligingsuitdagingen met zich mee die verder gaan
dan traditionele softwarebeveiliging. Deze praktijken behandelen fundamentele
vereisten en MCP-specifieke bedreigingen, waaronder promptinjectie, tool
vergiftiging, kaping van status-handles, het probleem van de verwarde tussenpersoon en kwetsbaarheden voor
het doorgeven van tokens.

### **VERPLICHTE beveiligingsvereisten** 

**Kritieke vereisten uit de MCP-specificatie:**

> **MAG NIET**: MCP-servers **MOGEN NIET** tokens accepteren die niet expliciet voor de MCP-server zijn uitgegeven
> 
> **MOETEN**: MCP-servers die autorisatie implementeren **MOETEN** ALLE inkomende aanvragen verifiëren
>  
> **MAG NIET**: MCP-servers **MOGEN NIET** het bezit van een status-handle beschouwen als authenticatie
>
> **MOETEN**: MCP-proxyservers die een statische client-ID van een derde partij gebruiken **MOETEN**
> toestemming verkrijgen voor elke MCP-client voordat autorisatie wordt doorgestuurd

---

## 1. **Tok beveiliging en authenticatie**

**Authenticatie- en autorisatiebeheersmaatregelen:**
   - **Grondige beoordeling van autorisatie**: Voer uitgebreide controles uit van de autorisatielogica van MCP-servers om te waarborgen dat alleen beoogde gebruikers en clients toegang hebben tot bronnen
   - **Integratie met externe identiteitsproviders**: Gebruik gevestigde identiteitsproviders zoals Microsoft Entra ID in plaats van aangepaste authenticatie te implementeren
   - **Validatie van token-doelgroep**: Controleer altijd of tokens expliciet voor uw MCP-server zijn uitgegeven; accepteer nooit upstream-tokens
   - **Correcte levenscyclus van tokens**: Implementeer veilige tokenrotatie en vervalbeleid en voorkom herhaling van tokens
   - **Ontdekking van resources**: Publiceer RFC 9728-metadata en een `resource_metadata`
     uitdaging; neem RFC 8707 op `resource` in autorisatie- en tokenaanvragen
   - **Koppeling aan uitgever**: Sla registraties en tokens op met de uitgever als sleutel en
     registreer opnieuw bij een nieuw geselecteerde autorisatieserver

**Veilige opslag van tokens:**
   - Gebruik Azure Key Vault of vergelijkbare veilige opslag voor referenties voor alle geheimen
   - Versleutel tokens zowel in rust als tijdens verzending
   - Roteer referenties regelmatig en controleer op ongeautoriseerde toegang

## 2. **Beveiliging van status-handles en transport**

**Veilige praktijken voor toepassingsstatus:**

- **Ondoorzichtige status-handles**: Gebruik veilige, niet-deterministische handles voor
   toepassingsstatus die meerdere aanvragen omvat
- **Gebruikersspecifieke koppeling**: Koppel handles aan de serverzijde aan de geauthenticeerde
   principal en wijs hergebruik door andere gebruikers af
- **Levenscyclusbeheer**: Laat handles verlopen en trek ze in om de kwetsbaarheidsperiode te beperken
   vensters
- **Autorisatie per aanvraag**: Beschouw een status-handle nooit als authenticatie;
   autoriseer elke aanvraag waarin een status-handle wordt aangeboden

**Beveiliging van de transportlaag:**

- Vereis HTTPS voor externe HTTP-transporten in productie
- Gebruik procesisolatie en omgevingsreferenties voor lokale stdio-servers
- Configureer moderne TLS met correcte certificaatrotatie en -validatie

## 3. **Bescherming tegen AI-specifieke bedreigingen** 🤖

**Verdediging tegen promptinjectie:**
   - **Microsoft Prompt Shields**: Implementeer AI Prompt Shields voor geavanceerde detectie en filtering van schadelijke instructies
   - **Invoervalidatie**: Valideer argumenten en dwing autorisatie af; invoervalidatie alleen voorkomt niet elke promptinjectie of aanval met een verwarde tussenpersoon
   - **Inhoudsgrenzen**: Behandel tooluitvoer, resourcetekst en metadata als
     niet-vertrouwde gegevens. Scheidingstekens en classificatiesystemen zijn geen autorisatiebeheersmaatregelen

**Preventie van toolvergiftiging:**
   - **Validatie van toolmetadata**: Implementeer integriteitscontroles voor tooldefinities en controleer op onverwachte wijzigingen
   - **Dynamische toolbewaking**: Bewaak runtimegedrag en stel waarschuwingen in voor onverwachte uitvoeringspatronen
   - **Goedkeuringsworkflows**: Vereis expliciete goedkeuring van gebruikers voor wijzigingen aan tools en mogelijkheden

## 4. **Toegangsbeheer en machtigingen**

**Principe van minimale bevoegdheden:**
   - Verleen MCP-servers alleen de minimale machtigingen die nodig zijn voor de beoogde functionaliteit
   - Implementeer rolgebaseerd toegangsbeheer (RBAC) met fijnmazige machtigingen
   - Controleer machtigingen regelmatig en houd voortdurend toezicht op escalatie van bevoegdheden

**Runtime-machtigingsbeheer:**
   - Pas resourcelimieten toe om aanvallen door uitputting van resources te voorkomen
   - Gebruik containerisolatie voor uitvoeringsomgevingen van tools  
   - Beperk bestandssysteemtoegang na canonicalisatie en het oplossen van symbolische koppelingen;
     expliciete padargumenten en resource-URI's verlenen geen machtiging
   - Implementeer just-in-time-toegang voor beheerdersfuncties

## 5. **Inhoudsveiligheid en bewaking**

**Implementatie van inhoudsveiligheid:**
   - **Integratie met Azure Content Safety**: Gebruik Azure Content Safety om schadelijke inhoud, jailbreakpogingen en beleidsschendingen te detecteren
   - **Gedragsanalyse**: Implementeer runtimebewaking van gedrag om afwijkingen in de uitvoering van MCP-servers en tools te detecteren
   - **Uitgebreide logboekregistratie**: Registreer alle authenticatiepogingen, toolaanroepen en beveiligingsgebeurtenissen in veilige, fraudebestendige opslag

**Voortdurende bewaking:**
   - Waarschuw in realtime voor verdachte patronen en pogingen tot ongeautoriseerde toegang  
   - Integratie met SIEM-systemen voor gecentraliseerd beheer van beveiligingsgebeurtenissen
   - Voer regelmatig beveiligingsaudits en penetratietests uit van MCP-implementaties

## 6. **Beveiliging van de toeleveringsketen**

**Verificatie van componenten:**
   - **Scannen van afhankelijkheden**: Gebruik geautomatiseerde kwetsbaarheidsscans voor alle softwareafhankelijkheden en AI-componenten
   - **Validatie van herkomst**: Controleer de herkomst, licenties en integriteit van modellen, gegevensbronnen en externe services
   - **Ondertekende pakketten**: Gebruik cryptografisch ondertekende pakketten en verifieer handtekeningen vóór implementatie

**Beveiligde ontwikkelpijplijn:**
   - **GitHub Advanced Security**: Implementeer geheimenscans, afhankelijkheidsanalyse en statische CodeQL-analyse
   - **CI/CD-beveiliging**: Integreer beveiligingsvalidatie in geautomatiseerde implementatiepijplijnen
   - **Integriteit van artefacten**: Implementeer cryptografische verificatie van geïmplementeerde artefacten en configuraties

## 7. **OAuth-beveiliging en preventie van het probleem van de verwarde tussenpersoon**

**Implementatie van OAuth 2.1:**

- **PKCE**: Gebruik de autorisatiecodestroom met **S256**
- **Clientregistratie**: Geef de voorkeur aan Client ID Metadata Documents of
  voorafgaande registratie; gebruik verouderde Dynamic Client Registration alleen als
  terugvaloptie voor compatibiliteit
- **Expliciete toestemming**: MCP-proxy's met een statische client-ID van een derde partij moeten
  toestemming verkrijgen voor elke MCP-client voordat autorisatie wordt doorgestuurd
- **Validatie van omleidings-URI's**: Vereis exacte controles van omleidings-URI en client-ID
- **Uitgever van het antwoord**: Vergelijk een aanwezige RFC 9207 `iss` exact met de
  gevalideerde uitgever die vóór het omleiden is vastgelegd, ook als deze niet is aangekondigd.
  Wijs een ontbrekende `iss` af als ondersteuning is aangekondigd, vóór de code-uitwisseling
- **SSRF via CIMD en ontdekking**: Valideer de metadata-identiteit en omleidings-URI's.
  Beperk uitgaand verkeer, opgeloste IP-adressen, omleidingen, DNS-wijzigingen, antwoordgroottes en
  time-outs; ga er niet van uit dat een HTTPS-URL veilig is om op te halen

### Opmerkingen over verouderde functies

[Roots, Sampling, Logging en DCR zijn verouderd](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
maar niet verwijderd uit deze revisie. Geef de voorkeur aan expliciete padargumenten met een jail,
directe provider-API's, stderr,/OpenTelemetry en CIMD of voorafgaande registratie.
Als protocolregistratie wordt behouden, stel dan `io.modelcontextprotocol/logLevel` in
de `_meta`van elke aanvraag in; gebruik geen permanente instelling voor het registratieniveau.

**Proxybeveiliging:**

- Voorkom het omzeilen van autorisatie via misbruik van statische client-ID's
- Implementeer correcte toestemmingsworkflows voor API-toegang van derden
- Houd toezicht op diefstal van autorisatiecodes en ongeautoriseerde API-toegang

## 8. **Incidentrespons en herstel**

**Mogelijkheden voor snelle respons:**
   - **Geautomatiseerde respons**: Implementeer geautomatiseerde systemen voor het roteren van referenties en het indammen van bedreigingen
   - **Terugdraaiprocedures**: Mogelijkheid om snel terug te keren naar bekende goede configuraties en componenten
   - **Forensische mogelijkheden**: Gedetailleerde controlesporen en logboekregistratie voor incidentonderzoek

**Communicatie en coördinatie:**
   - Duidelijke escalatieprocedures voor beveiligingsincidenten
   - Integratie met incidentresponsteams van de organisatie
   - Voer regelmatig simulaties van beveiligingsincidenten en tabletoefeningen uit

## 9. **Compliance en governance**

**Naleving van regelgeving:**
   - Zorg dat MCP-implementaties voldoen aan branchespecifieke vereisten (GDPR, HIPAA, SOC 2)
   - Implementeer gegevensclassificatie en privacymaatregelen voor AI-gegevensverwerking
   - Houd uitgebreide documentatie bij voor compliance-audits

**Wijzigingsbeheer:**
   - Formele beveiligingsbeoordelingsprocessen voor alle wijzigingen aan MCP-systemen
   - Versiebeheer en goedkeuringsworkflows voor configuratiewijzigingen
   - Voer regelmatig compliancebeoordelingen en gap-analyses uit

## 10. **Geavanceerde beveiligingsmaatregelen**

**Zero Trust-architectuur:**
   - **Vertrouw nooit, verifieer altijd**: Voortdurende verificatie van gebruikers, apparaten en verbindingen
   - **Microsegmentatie**: Gedetailleerde netwerkmaatregelen die afzonderlijke MCP-componenten isoleren
   - **Voorwaardelijke toegang**: Risicogebaseerde toegangsmaatregelen die zich aanpassen aan de huidige context en het gedrag

**Runtimebescherming van toepassingen:**
   - **Zelfbescherming van toepassingen tijdens runtime (RASP)**: Implementeer RASP-technieken voor realtime detectie van bedreigingen
   - **Bewaking van toepassingsprestaties**: Houd toezicht op prestatieafwijkingen die op aanvallen kunnen wijzen
   - **Dynamisch beveiligingsbeleid**: Implementeer beveiligingsbeleid dat zich aanpast aan het huidige dreigingslandschap

## 11. **Integratie met het Microsoft-beveiligingsecosysteem**

**Uitgebreide Microsoft-beveiliging:**
   - **Microsoft Defender for Cloud**: Beheer van de beveiligingsstatus van cloudworkloads voor MCP
   - **Azure Sentinel**: Cloudsysteemeigen SIEM- en SOAR-mogelijkheden voor geavanceerde detectie van bedreigingen
   - **Microsoft Purview**: Gegevensbeheer en compliance voor AI-workflows en gegevensbronnen

**Identiteits- en toegangsbeheer:**
   - **Microsoft Entra ID**: Bedrijfsbreed identiteitsbeheer met beleid voor voorwaardelijke toegang
   - **Privileged Identity Management (PIM)**: Just-in-time-toegang en goedkeuringsworkflows voor beheerdersfuncties
   - **Identity Protection**: Risicogebaseerde voorwaardelijke toegang en geautomatiseerde respons op bedreigingen

## 12. **Voortdurende ontwikkeling van de beveiliging**

**Bijblijven:**
   - **Bewaking van specificaties**: Controleer regelmatig updates van de MCP-specificatie en wijzigingen in beveiligingsrichtlijnen
   - **Dreigingsinformatie**: Integratie van AI-specifieke dreigingsfeeds en indicatoren van compromittering
   - **Deelname aan de beveiligingscommunity**: Actieve deelname aan de MCP-beveiligingscommunity en programma's voor het melden van kwetsbaarheden

**Aanpasbare beveiliging:**
   - **Beveiliging op basis van machine learning**: Gebruik op ML gebaseerde anomaliedetectie om nieuwe aanvalspatronen te identificeren
   - **Voorspellende beveiligingsanalyse**: Implementeer voorspellende modellen om bedreigingen proactief te identificeren
   - **Beveiligingsautomatisering**: Werk beveiligingsbeleid automatisch bij op basis van dreigingsinformatie en wijzigingen in specificaties

---

## **Kritieke beveiligingsbronnen**

### **Officiële MCP-documentatie**
- [MCP-specificatie (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Aanbevolen procedures voor MCP-beveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP-autorisatiespecificatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP-bronnen voor MCP-beveiliging**
- [OWASP-gids voor Azure-beveiliging van MCP](https://microsoft.github.io/mcp-azure-security-guide/) - Uitgebreide OWASP Top 10 voor MCP met implementatie in Azure
- [OWASP Top 10 voor MCP](https://owasp.org/www-project-mcp-top-10/) - Officiële beveiligingsrisico's van OWASP voor MCP
- [Workshop van de MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktische beveiligingstraining voor MCP op Azure

### **Beveiligingsoplossingen van Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Beveiliging van Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Beveiligingsstandaarden**
- [Aanbevolen beveiligingsprocedures voor OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 voor grote taalmodellen](https://genai.owasp.org/)
- [NIST-framework voor AI-risicobeheer](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementatiehandleidingen**
- [MCP-authenticatiegateway voor Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID met MCP-servers](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Beveiligingsmelding:** MCP-beveiligingspraktijken veranderen snel. Controleer altijd
> aan de hand van de actuele [MCP-specificatie](https://modelcontextprotocol.io/specification/2026-07-28/)
> en [officiële beveiligingsdocumentatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> voordat u ze implementeert.

## Belangrijkste conclusie

Tokenvalidatie, toegangsbeslissingen, controles op eigenaarschap van status en inhouds
inspectie beschermen verschillende grenzen. Geen ervan vervangt de andere.

## Wat nu?

- Vorige: [Beknopt beveiligingsoverzicht](./mcp-best-practices.md)
- Optioneel vervolg: [MCP-beveiligingsmaatregelen](./mcp-security-controls.md)
- Terug naar: [Overzicht van de beveiligingsmodule](./README.md)
- Vervolg het kerntraject: [Eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->