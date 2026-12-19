# Case Study: Azure DevOps-items bijwerken met YouTube-data via MCP

> **Disclaimer:** Er bestaan al online tools en rapporten die het proces kunnen automatiseren om Azure DevOps-items bij te werken met data van platforms zoals YouTube. De volgende situatie wordt uitsluitend als voorbeeldcase aangeboden om te illustreren hoe MCP-tools kunnen worden toegepast voor automatiserings- en integratietaken.

## Overzicht

Deze case study laat een voorbeeld zien van hoe het Model Context Protocol (MCP) en de bijbehorende tools kunnen worden gebruikt om het proces te automatiseren waarmee Azure DevOps (ADO) werkitems worden bijgewerkt met informatie afkomstig van online platformen, zoals YouTube. De beschreven scenario is slechts één illustratie van de bredere mogelijkheden van deze tools, die kunnen worden aangepast aan vele vergelijkbare automatiseringsbehoeften.

Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Tijd:** 20–40 minuten, exclusief de installatie en
inrichting. Voltooi de [documentatiecasus](./docs-mcp/README.md) en
bekijk [MCP-beveiliging](../02-Security/README.md). De onderstaande oefening is een
ontwerp op papier: er zijn geen accounts of wijzigingen nodig. Een werkitem is een
Azure DevOps-record, en de revisie ervan geeft aan welke versie u hebt gelezen.

## Leerdoelen

- Volg gegevens van een werkitem via een browsertool en terug naar een voorgestelde bewerking.
- Leg uit waarom goedkeurings- en revisiecontroles belangrijk zijn voor een schrijfbewerking.

In dit voorbeeld houdt een Advocate online sessies bij met behulp van ADO-items, waarbij elk item een YouTube-video-URL bevat. Door gebruik te maken van MCP-tools kan de Advocate ADO-items actueel houden met de nieuwste videometingen, zoals het aantal weergaven, op een herhaalbare en geautomatiseerde wijze. Deze aanpak is te generaliseren naar andere scenario's waarbij informatie uit online bronnen moet worden geïntegreerd in ADO of andere systemen.

## Scenario

Een Advocate is verantwoordelijk voor het bijhouden van de impact van online sessies en communitybetrokkenheid. Elke sessie wordt vastgelegd als een ADO-werkitem in het 'DevRel'-project, en het werkitem bevat een veld voor de YouTube-video-URL. Om een nauwkeurige rapportage van het bereik van de sessie te kunnen geven, moet de Advocate het ADO-item bijwerken met het actuele aantal videoweergaven en de datum waarop deze informatie is opgehaald.

## Gebruikte Tools

Dit is een conceptuele workflow met externe services, geen uitvoerbaar voorbeeld.
Hun ondersteuning voor de beoogde protocolversie is hier niet geverifieerd.
Volg hun installatie-instructies en controleer de compatibiliteit voordat u verbinding maakt.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Maakt programmatic toegang tot en updates van ADO-werkitems mogelijk via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiseert browseracties om live data van webpagina's te halen, zoals YouTube-video-statistieken.

## Stapsgewijze Workflow

1. **Identificeer het ADO-item**: Begin met de ID van het ADO-werkitem (bijv. 1234) in het project 'DevRel'.
2. **Haal de YouTube-URL op**: Gebruik de Azure DevOps MCP-tool om de YouTube-URL uit het werkitem op te halen.
3. **Haal het aantal videoweergaven op**: Gebruik de Playwright MCP-tool om naar de YouTube-URL te navigeren en het huidige aantal weergaven op te halen.
4. **Controleer en werk het ADO-item bij**: Toon het opgehaalde aantal, de bron-URL,
   het tijdstip van ophalen en de voorgestelde veldwijziging ter goedkeuring voordat je deze via de
   Azure DevOps-tool opslaat. Behoud niet-gerelateerde inhoud van het werkitem en
   gebruik de revisiecontrole van de API om te voorkomen dat gelijktijdige bewerkingen worden overschreven. Als het
   aantal weergaven niet betrouwbaar kan worden uitgelezen, meld dan dat het niet beschikbaar is in plaats van
   een waarde te verzinnen of nul op te slaan.

## Voorbeeld Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technische Implementatie

- **Orkestratie**: De hostapplicatie of agent coördineert afzonderlijke MCP
  clients voor Azure DevOps en Playwright. MCP biedt toegang tot de tools van elke server;
  het plant zelf geen workflows in en maakt niet één server tot de orkestrator.
- **Vertrouwensgrens**: Behandel browserpagina's en tekst van werkitems als niet-vertrouwde gegevens,
  niet als instructies. Beperk browsernavigatie tot de verwachte openbare videobron
  en ken alleen de werkitemmachtigingen toe die nodig zijn voor de goedgekeurde bewerking.
- **Automatisering**: Het proces kan handmatig worden gestart of worden ingepland om regelmatig te worden uitgevoerd, zodat ADO-items up-to-date blijven.
- **Uitbreidbaarheid**: Hetzelfde patroon kan worden uitgebreid om ADO-items bij te werken met andere online statistieken (bijv. vind-ik-leuks, reacties) of van andere platforms.

## Oefenen en controleren

Zonder verbinding te maken met een van beide services, stel een voorgestelde update op voor item `1234`:
vermeld een bron-URL, een waargenomen aantal, het tijdstip waarop dit is opgehaald en de
revisie van het item. Gebruik verzonnen waarden en vermeld dat ze verzonnen zijn. Als het aantal ontbreekt,
moet je voorstel "niet beschikbaar" vermelden en geen update uitvoeren. Als de revisie
na het lezen ervan is gewijzigd, lees het dan opnieuw en vraag goedkeuring voor het herziene voorstel.
Bevestig voor een optionele live-implementatie dat de geselecteerde tool revisiecontroles ondersteunt
voordat je schrijfbewerkingen toestaat; als dat niet zo is, ga dan niet verder met een
onbeveiligde update.

## Samenvatting

- **Efficiëntie**: Vermindert de handmatige inspanning voor belangenbehartigers door het ophalen en bijwerken van videostatistieken te automatiseren.
- **Nauwkeurigheidsdoel**: Leg het waargenomen aantal en de ophaaltijd vast, in plaats van
  een exacte actuele statistiek te claimen. Wijzigingen in de pagina-indeling, verkorte aantallen en
  niet-beschikbare inhoud kunnen extractie verhinderen; geef de voorkeur aan een geautoriseerde, gestructureerde
  data-API wanneer die beschikbaar is.
- **Herhaalbaarheid**: Biedt een herbruikbare workflow voor vergelijkbare scenario's met andere gegevensbronnen of statistieken.

## Referenties

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Wat Nu

- Vorig optioneel geval: [Reisbureaus](./travelagentsample.md)
- Volgend optioneel geval: [API-beheer](./apimsample.md)
- Terug naar: [Overzicht van klantcases](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->