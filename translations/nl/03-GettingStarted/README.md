# Aan de slag

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Bouw je eerste MCP-server](../../../translated_images/nl/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klik op de afbeelding hierboven om de video van deze les te bekijken)_

## Je leerroute

Voltooi eerst [Kernconcepten](../01-CoreConcepts/README.md). Volg daarna deze
lessen in volgorde. Een **server** biedt tools of gegevens aan; een **client** maakt verbinding
ermee. Een groot taalmodel (LLM) is optioneel voor de eerste twee lessen.
Stdio betekent standaardinvoer en -uitvoer: de streams die een host gebruikt om
berichten uit te wisselen met een lokaal serverproces.

1. [Bouw je eerste server](01-first-server/README.md).
2. [Maak een client](02-client/README.md).
3. [Voeg een LLM toe aan je client](03-llm-client/README.md).
4. [Gebruik een server in Visual Studio Code](04-vscode/README.md).
5. [Gebruik het lokale stdio-transport](05-stdio-server/README.md).
6. [Gebruik Streamable HTTP](06-http-streaming/README.md).
7. [Inspecteer en debug een server](13-mcp-inspector/README.md).

Bestudeer daarna [MCP-beveiliging](../02-Security/README.md), vervolgens
[eenvoudige authenticatie](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), en
[Microsoft Entra-beveiliging](../05-AdvancedTopics/mcp-security-entra/README.md).
Keer hier terug voor [testen](08-testing/README.md) en
[implementatie](09-deployment/README.md), ga daarna verder met
[praktische implementatie](../04-PracticalImplementation/README.md).

### Optionele leerpaden

Verken [Microsoft Foundry Toolkit](07-aitk/README.md) of
[andere MCP-hosts](12-mcp-hosts/README.md) zodra je een lokale server kunt uitvoeren.
Probeer na de kernroute [geavanceerd servergebruik](10-advanced/README.md),
[staatloze aanvragen en expliciete handles](17-stateless-core/README.md),
[invoer van gebruikers over meerdere rondes](18-multi-round-trip/README.md) (waaronder
URL-modus: stel vragen in de browser zonder inloggegevens bloot te geven),
[abonnementen en wijzigingsgebeurtenissen](19-subscriptions/README.md),
[migreer een November-peer en bewijs welk protocol is uitgevoerd](20-migrate-legacy-peer/README.md), of
[MCP Apps](15-mcp-apps/README.md). Deze vallen buiten het beginnerspad.

De zelfstandige Sampling-demo's zijn verwijderd. Zie
[waar les 3.14 naartoe is verplaatst](14-sampling/README.md): vraag het aan een gebruiker in 3.18, of roep
een model rechtstreeks aan in 5.6.

**Optioneel – cloud vereist:** [Wat is Foundry Toolbox?](16-foundry-toolbox/README.md)
geeft een overzicht van de tools in een Microsoft Foundry-toolbox. Hiervoor zijn Azure (betaalde resources)
nodig, en dit valt buiten het gratis beginnerstraject.

Het Model Context Protocol (MCP) is een open protocol dat standaardiseert hoe toepassingen context aan LLM's leveren. Zie MCP als de USB-C-poort voor AI-toepassingen: het biedt een gestandaardiseerde manier om AI-modellen met verschillende gegevensbronnen en tools te verbinden.

## Leerdoelen

Aan het einde van deze les kun je:

- Ontwikkelomgevingen voor MCP instellen in C#, Java, Python, TypeScript en JavaScript
- Eenvoudige MCP-servers met aangepaste functies bouwen en implementeren (resources, prompts en tools)
- Hosttoepassingen maken die verbinding maken met MCP-servers
- MCP-implementaties testen en debuggen
- Veelvoorkomende installatieproblemen en hun oplossingen begrijpen
- Je MCP-implementaties verbinden met populaire LLM-services

## Je MCP-omgeving instellen

Voordat je met MCP aan de slag gaat, is het belangrijk om je ontwikkelomgeving voor te bereiden en de basisworkflow te begrijpen. In dit gedeelte doorloop je de eerste installatiestappen, zodat je soepel met MCP kunt beginnen.

### Vereisten

Zorg voordat je met MCP-ontwikkeling begint voor het volgende:

- **Ontwikkelomgeving**: Voor de taal van je keuze (C#, Java, Python, TypeScript of JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm of een moderne code-editor
- **Pakketbeheerders**: NuGet, Maven/Gradle, pip of npm/yarn
- **API-sleutels**: Alleen voor voorbeelden die een externe AI-service aanroepen; de eerste
  lokale server en client hebben er geen nodig. Houd sleutels buiten versiebeheer.


### Officiële SDK's

In de komende hoofdstukken zie je oplossingen die zijn gebouwd met Python, TypeScript,
Java en .NET. Hier vind je de officiële SDK's.

SDK-ondersteuning voor MCP `2026-07-28` wordt per taal afzonderlijk uitgerold.
Controleer voordat je een voorbeeld uitvoert de pakketversie en de release notes van de SDK
voor ondersteunde protocolrevisies. Zie de
[officiële lijst met SDK's](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Onderhouden in samenwerking met Microsoft
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk) - Onderhouden in samenwerking met Spring AI
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk) - De officiële TypeScript-implementatie
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk) - De officiële Python-implementatie (`MCPServer`, destijds genaamd `FastMCP` vóór SDK 2.x)
- [Kotlin-SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - De officiële Kotlin-implementatie
- [Swift-SDK](https://github.com/modelcontextprotocol/swift-sdk) - Onderhouden in samenwerking met Loopwork AI
- [Rust-SDK](https://github.com/modelcontextprotocol/rust-sdk) - De officiële Rust-implementatie
- [Go-SDK](https://github.com/modelcontextprotocol/go-sdk) - De officiële Go-implementatie

## Controleer je begrip

1. Wat is het verschil tussen een MCP-client en een MCP-server?
2. Welk transport start een lokale server als subprocess?
3. Wat moet je bestuderen voordat je een server beschikbaar maakt voor andere gebruikers?

Een MCP-client maakt verbinding met een server, die mogelijkheden zoals tools beschikbaar stelt.
Het stdio-transport gebruikt een lokaal subprocess. Bestudeer de beveiligingsfase voordat
je een server beschikbaar maakt voor anderen.

## Belangrijkste punten

- Een MCP-ontwikkelomgeving instellen is eenvoudig met taalspecifieke SDK's
- MCP-servers bouwen omvat het maken en registreren van tools met duidelijke schema's
- MCP-clients maken verbinding met servers en modellen om uitgebreide mogelijkheden te benutten
- Testen en debuggen zijn essentieel voor betrouwbare MCP-implementaties
- Implementatieopties lopen uiteen van lokale ontwikkeling tot cloudoplossingen

## Oefenen

We hebben een reeks voorbeelden die de oefeningen aanvullen die je in alle hoofdstukken van dit gedeelte tegenkomt. Daarnaast heeft elk hoofdstuk ook eigen oefeningen en opdrachten

- [Java-rekenmachine](./samples/java/calculator/README.md)
- [.NET-rekenmachine](./samples/csharp/README.md)
- [JavaScript-rekenmachine](./samples/javascript/README.md)
- [TypeScript-rekenmachine](./samples/typescript/README.md)
- [Python-rekenmachine](./samples/python/README.md)

## Aanvullende bronnen

- [Agents bouwen met Model Context Protocol op Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wat nu?

Begin met de eerste les: [Je eerste MCP-server maken](01-first-server/README.md)

Volg na Inspector de beveiligings- en testfasen in
[je leerroute](#your-learning-path) voordat je doorgaat naar Module 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->