# Implementatie van Azure Content Safety met MCP

Deze les richt zich op [MCP-specificatie 2026-07-28][mcp-spec].
Pas de actuele [autorisatievereisten toe](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en [officiële best practices voor beveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Hierin wordt een integratiepatroon beschreven, geen uitvoerbare Azure SDK-implementatie.
Met het bijbehorende lokale autorisatievoorbeeld worden geen Azure-resources geïmplementeerd.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Ontwerpreferentie voor gemiddeld niveau. **Geschatte tijd:** 20 minuten,
exclusief de installatie.

**Vereisten:** Lees [concepten van Azure Content Safety](./azure-content-safety.md)
en voltooi de [beveiligingsles](./README.md). **Middleware** is code die
wordt uitgevoerd als onderdeel van de aanvraagverwerking; een **classifier** analyseert inhoud op
mogelijke risico's. Het resultaat van een classifier verleent geen autorisatie. Zie de
[geavanceerde termen](./README.md#terms-for-the-advanced-references) voor OAuth
aanvraagtermen. Deze pagina beschrijft waar controles thuishoren; het is geen uitvoerbare
Azure SDK-implementatie. Gebruik de gekoppelde Azure-snelstartgids voor de configuratie van de service.

## Leerdoelen

Na het lezen van deze ontwerpdocumentatie kun je:

- Plaats inhoudsinspectie en autorisatie in een aanvraagstroom.
- Beschrijf wat er moet gebeuren wanneer een vereiste inspectiecontrole een time-out krijgt.

> **OWASP MCP Risico Aangepakt**: [MCP06 - Intentiestroom Subversie](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Om de beveiliging van MCP te versterken tegen promptinvoer, toolvergiftiging en andere AI-specifieke kwetsbaarheden, wordt het sterk aanbevolen om Azure Content Safety te integreren. Deze implementatiehandleiding is in lijn met het [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Kamp 3: I/O Security.

## Integratie met MCP Server

Om Azure Content Safety te integreren met je MCP-server, voeg de content safety-filter toe als middleware in je verzoekverwerkingspipeline:

1. Initialiseer het filter tijdens het opstarten van de server.
2. Verifieer elk verzoek, valideer machtigingsbereiken en argumenten en controleer de
   `Host`, `Origin`, gereserveerde `_meta`, en gespiegelde HTTP-headers.
3. Inspecteer niet-vertrouwde inhoud voordat tools worden uitgevoerd. Houd machtigingen voor bewerkingen
   onafhankelijk van de beslissing van de inhoudsclassificator.
4. Inspecteer uitgaande inhoud voordat je deze retourneert, ook inhoud die is verkregen
   van onderliggende tools. Behoud de protocol `resultType` envelop.
5. Leg veiligheidsevenementen met weggelakte gegevens vast en waarschuw bij beleidsschendingen zonder
   tokens, persoonsgegevens of ruwe gevoelige inhoud te loggen.
6. Als de inspectie mislukt, stop dan de beveiligde actie en geef een expliciete
   foutmelding. Ga nooit verder alsof een veiligheidscontrole is geslaagd.

MCP `2026-07-28` heeft geen initialisatiehandshake of protocolsessie. Gebruik
`server/discover` en expliciete argumenten of aan een principal gebonden handles. Voor
MRTR moet je bij elke nieuwe poging opnieuw autoriseren en de inhoud inspecteren; verifieer beveiligde
`requestState` inhoud voordat je die gebruikt. Zie de
[checklist voor het aanvraagmodel](./README.md#secure-the-current-request-model).

Contentinspectie kan helpen onveilige of vijandige tekst te identificeren, maar kan niet
garanderen dat tool poisoning, data-exfiltratie of schadelijke inhoud wordt gedetecteerd.
Gebruik controles op de integriteit van tools, toegangscontroles en uitvoerverwerking als afzonderlijke
verdedigingsmaatregelen.

## Controleer een foutscenario

Stel dat de inspectieservice een time-out krijgt voordat een tool een actie uitvoert
die volgens uw beleid moet worden geïnspecteerd. Stop die actie en geef een
expliciete fout terug in plaats van de time-out als een geslaagd resultaat te behandelen. Probeer het alleen opnieuw
nadat een nieuw verzoek is geautoriseerd en de inspectie slaagt.

## Beste Praktijken voor Azure Content Safety Integratie

1. **Aangepaste blokkeerlijsten**: Maak aangepaste blokkeerlijsten speciaal voor MCP-injectiepatronen
2. **Ernstniveaus afstemmen**: Pas de drempelwaarden voor ernst aan op basis van je specifieke gebruikssituatie en risicotolerantie
3. **Uitgebreide dekking**: Pas veiligheidscontroles voor inhoud toe op alle invoer en uitvoer
4. **Caching**: Cache inspectieresultaten op basis van inhoud, beleid/modelversie en
   tenantgrens. Respecteer `ttlMs`/`cacheScope` voor MCP-resultaten; hergebruik niet
   de gecachete inhoud of autorisatiebeslissingen van een andere principal.
5. **Gedrag bij fouten**: Weiger standaard bewerkingen waarvoor inspectie vereist is
   wanneer de service een time-out krijgt of niet beschikbaar is; geef een expliciete foutmelding terug
6. **Gebruikersfeedback**: Geef gebruikers duidelijke feedback wanneer inhoud om veiligheidsredenen wordt geblokkeerd
7. **Voortdurende verbetering**: Werk blokkeerlijsten en patronen regelmatig bij op basis van nieuwe bedreigingen

Classifiers voorkomen niet op betrouwbare wijze elke promptinjectie. Behandel geaccepteerde
inhoud als niet-vertrouwd, dwing minimale bevoegdheden af, isoleer de toegang tot het bestandssysteem na
het oplossen van symbolische koppelingen en vereis menselijke goedkeuring voor gevoelige acties.

## Aanvullende Bronnen

### OWASP MCP Beveiligingsrichtlijnen
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Uitgebreide OWASP MCP Top 10 met Azure-implementatie  
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Gedetailleerde mitigatiepatronen voor promptinvoer  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Praktisch Kamp 3: I/O Security behandelt content safety  

### Azure Documentatie
- [Azure Content Safety Overzicht](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Prompt Shields Documentatie](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Conclusie

Inspecteer inhoud als een aparte laag en stop beveiligde acties wanneer een vereiste
inspectie mislukt. Blijf verzoeken autoriseren en beperk de toegang tot tools.

## Wat Nu?

- Vorige: [Concepten van Azure Content Safety](./azure-content-safety.md)
- Terug naar: [Beveiligingsles](./README.md)
- Ga verder met het kerntraject: [Eenvoudige verificatie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->