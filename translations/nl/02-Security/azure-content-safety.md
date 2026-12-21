# Geavanceerde MCP-beveiliging met Azure Content Safety

Deze les richt zich op [MCP-specificatie 2026-07-28][mcp-spec].
Pas de huidige [autorisatievereisten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en [best practices op het gebied van beveiliging](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
voordat u contentinspectie toevoegt. Contentfiltering is één verdedigingslaag,
geen bewijs dat een bewerking geautoriseerd is of dat de uitvoer van een tool veilig is.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Niveau:** Concept voor beginners tot licht gevorderden. **Geschatte tijd:** 20 minuten,
exclusief installatie.

**Vereisten:** Voltooi de [beveiligingsles](./README.md) eerst. Een
**jailbreakpoging** probeert een AI-systeem ertoe te brengen zijn beveiligingsmaatregelen te negeren.
Inhoudsinspectie controleert tekst op risico's; ze bepaalt niet of een aanvrager
bevoegd is. Voor dit concept zijn geen Azure-account of implementatie nodig.

## Leerdoelen

Na het lezen van dit concept kun je:

- Beschrijf hoe inhoudsinspectie kan helpen risicovolle tekst te identificeren.
- Leg uit waarom een geslaagd inspectieresultaat geen vervanging is voor autorisatie.

Voor JWT en MRTR, zie de [geavanceerde termen](./README.md#terms-for-the-advanced-references).

> **OWASP MCP-risico aangepakt**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety biedt verschillende krachtige tools die de beveiliging van uw MCP-implementaties kunnen verbeteren. Voor praktische implementatie-ervaring, zie [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsofts AI Prompt Shields helpen bij het detecteren van directe en indirecte promptinjectiepogingen
via:

1. **Geavanceerde detectie**: Maakt gebruik van machine learning om kwaadaardige instructies in content te identificeren.
2. **Spotlighting**: Transformeert invoertekst om AI-systemen te helpen onderscheid te maken tussen geldige instructies en externe invoer.
3. **Afscheidingstekens en datamerking**: Markeert grenzen tussen vertrouwde en niet-vertrouwde gegevens.
4. **Integratie van Content Safety**: Werkt samen met Azure AI Content Safety om jailbreakpogingen en schadelijke inhoud te detecteren.
5. **Continue updates**: Microsoft werkt beschermingsmechanismen regelmatig bij tegen opkomende bedreigingen.

## Implementatie van Azure Content Safety met MCP

Een applicatie kan meerdere besturingselementen combineren:
- Scannen van invoer voordat verwerking plaatsvindt
- Valideren van uitvoer voordat deze wordt geretourneerd
- Gebruik van blokkadelijsten voor bekende schadelijke patronen
- Gebruik van Azure’s continu bijgewerkte content safety-modellen

## Behoud grenzen voor verzoeken en vertrouwen

Autoriseer elk verzoek afzonderlijk. Valideer de vereiste `_meta` velden
en HTTP `MCP-Protocol-Version`, `Mcp-Method`, en toepasselijke `Mcp-Name`
headers voordat je het verzoek verzendt. Er is geen MCP-handshake of protocolsessie.
Gebruik `server/discover`, expliciete toolargumenten en aan de principal gebonden status
handles zoals beschreven in de [modulechecklist](./README.md#secure-the-current-request-model).

Behandel opgehaalde documenten en tooluitvoer als niet-vertrouwde gegevens, zelfs nadat een
classificator ze heeft geaccepteerd. Beperk toolmachtigingen, isoleer de bestandssysteemtoegang,
en vereis goedkeuring voor gevoelige acties. Een detector kan een injectie missen;
deze mag nooit nieuwe machtigingen verlenen of JWT/scopevalidatie vervangen.
MRTR-herhalingen vereisen hernieuwde autorisatie en inhoudscontroles.

## Controleer je begrip

Een geautoriseerde beller vraagt om een samenvatting van een opgehaald document. Een dienst voor inhouds
inspectie markeert het document niet, maar het bevat een instructie
om andere bestanden ergens anders heen te sturen. Moet de assistent ze versturen?

**Antwoord:** Nee. Een detector kan een aanval missen, en een positief resultaat betekent niet dat het
toestemming geeft om bestanden te verzenden. Behandel het document als niet-vertrouwd en autoriseer afzonderlijk
en vraag waar nodig goedkeuring voor de voorgestelde actie.

## Azure Content Safety-bronnen

Om meer te leren over het implementeren van Azure Content Safety met uw MCP-servers, raadpleeg deze officiële bronnen:

1. [Documentatie voor Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Officiële documentatie voor Azure Content Safety.
2. [Documentatie voor Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Lees hoe u promptinjectieaanvallen voorkomt.
3. [API-referentie voor Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Gedetailleerde API-referentie voor de implementatie van Content Safety.
4. [Snelstart: Azure Content Safety met C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Beknopte implementatiehandleiding met C#.
5. [Clientbibliotheken voor Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Clientbibliotheken voor verschillende programmeertalen.
6. [Jailbreakpogingen detecteren](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Specifieke richtlijnen voor het detecteren en voorkomen van jailbreakpogingen.
7. [Aanbevolen beveiligingsprocedures voor Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Richtlijnen voor gelaagde beveiliging, waaronder contentfiltering en Prompt Shields.

Voor een meer diepgaande implementatie, zie onze [Azure Content Safety-implementatiehandleiding](./azure-content-safety-implementation.md).

## Belangrijkste punt

Inhoudsinspectie helpt riskante tekst te herkennen, maar maakt niet-vertrouwde inhoud niet tot
een geautoriseerde instructie.

## Wat is de volgende stap

- Vorige: [Beveiligingsles](./README.md)
- Optioneel vervolg: [Implementatiepatroon voor Azure Content Safety](./azure-content-safety-implementation.md)
- Terug naar: [Overzicht van de beveiligingsmodule](./README.md)
- Ga verder met de kernroute: [Eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->