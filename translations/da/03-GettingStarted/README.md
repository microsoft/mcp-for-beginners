# Kom godt i gang

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Byg din første MCP-server](../../../translated_images/da/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klik på billedet ovenfor for at se videoen til denne lektion)_

## Din læringssti

Gennemfør først [kernebegreberne](../01-CoreConcepts/README.md). Følg derefter disse
lektioner i rækkefølge. En **server** eksponerer værktøjer eller data; en **klient** opretter forbindelse
til den. En stor sprogmodel (LLM) er valgfri i de første to lektioner.
Stdio betyder standard input og output: de datastrømme, som en vært bruger til at udveksle
meddelelser med en lokal serverproces.

1. [Byg din første server](01-first-server/README.md).
2. [Opret en klient](02-client/README.md).
3. [Føj en LLM til din klient](03-llm-client/README.md).
4. [Brug en server i Visual Studio Code](04-vscode/README.md).
5. [Brug den lokale stdio-transport](05-stdio-server/README.md).
6. [Brug Streamable HTTP](06-http-streaming/README.md).
7. [Undersøg og fejlfind en server](13-mcp-inspector/README.md).

Studér derefter [MCP-sikkerhed](../02-Security/README.md), og derefter
[simpel godkendelse](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), og
[Microsoft Entra-sikkerhed](../05-AdvancedTopics/mcp-security-entra/README.md).
Vend tilbage hertil for at lære om [test](08-testing/README.md) og
[udrulning](09-deployment/README.md), og fortsæt derefter med
[praktisk implementering](../04-PracticalImplementation/README.md).

### Valgfrie forløb

Udforsk [Microsoft Foundry Toolkit](07-aitk/README.md) eller
[andre MCP-værter](12-mcp-hosts/README.md) når du kan køre en lokal server.
Når du har gennemført kerneforløbet, kan du prøve [avanceret brug af servere](10-advanced/README.md),
[tilstandsløse forespørgsler og eksplicitte handles](17-stateless-core/README.md),
[brugerinput over flere rundrejser](18-multi-round-trip/README.md) (herunder
URL-tilstand: spørg i browseren uden at eksponere legitimationsoplysninger),
[abonnementer og hændelser ved ændringer](19-subscriptions/README.md),
[migrér en peer fra november, og dokumentér, hvilken protokol der blev brugt](20-migrate-legacy-peer/README.md), eller
[MCP Apps](15-mcp-apps/README.md). Disse emner går videre end begynderforløbet.

De selvstændige Sampling-demoer er fjernet. Se
[hvor lektion 3.14 er flyttet hen](14-sampling/README.md): spørg en bruger i 3.18, eller kald
en model direkte i 5.6.

**Valgfrit – kræver cloud:** [Hvad er Foundry Toolbox?](16-foundry-toolbox/README.md)
viser værktøjerne i en Microsoft Foundry-værktøjskasse. Det kræver Azure (betalte ressourcer)
og indgår ikke i det gratis begynderforløb.

Model Context Protocol (MCP) er en åben protokol, der standardiserer, hvordan applikationer leverer kontekst til LLM'er. Tænk på MCP som en USB-C-port til AI-applikationer – den giver en standardiseret måde at forbinde AI-modeller med forskellige datakilder og værktøjer på.

## Læringsmål

Når du er færdig med denne lektion, kan du:

- Opsætte udviklingsmiljøer til MCP i C#, Java, Python, TypeScript og JavaScript
- Bygge og udrulle grundlæggende MCP-servere med brugerdefinerede funktioner (ressourcer, prompts og værktøjer)
- Oprette værtsapplikationer, der opretter forbindelse til MCP-servere
- Teste og fejlfinde MCP-implementeringer
- Forstå almindelige udfordringer ved opsætning og deres løsninger
- Forbinde dine MCP-implementeringer med populære LLM-tjenester

## Opsætning af dit MCP-miljø

Før du begynder at arbejde med MCP, er det vigtigt at klargøre dit udviklingsmiljø og forstå den grundlæggende arbejdsgang. Dette afsnit guider dig gennem de indledende opsætningstrin, så du får en god start med MCP.

### Forudsætninger

Før du går i gang med MCP-udvikling, skal du sørge for at have:

- **Udviklingsmiljø**: Til det sprog, du har valgt (C#, Java, Python, TypeScript eller JavaScript)
- **IDE/editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller en anden moderne kodeeditor
- **Pakkehåndteringer**: NuGet, Maven/Gradle, pip eller npm/yarn
- **API-nøgler**: Kun til eksempler, der kalder en ekstern AI-tjeneste; den første
  lokale server og klient kræver ikke en. Opbevar ikke nøgler i versionsstyring.


### Officielle SDK'er

I de kommende kapitler kan du se løsninger bygget med Python, TypeScript,
Java og .NET. Her er de officielle SDK'er.

SDK-understøttelse af MCP `2026-07-28` udrulles uafhængigt for hvert sprog.
Før du kører et eksempel, skal du kontrollere pakkens version og SDK'ets versionsnoter
for at finde oplysninger om understøttede protokolrevisioner. Se
[den officielle liste over SDK'er](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Vedligeholdes i samarbejde med Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Vedligeholdes i samarbejde med Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Den officielle TypeScript-implementering
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Den officielle Python-implementering (`MCPServer`, kaldet `FastMCP` før SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Den officielle Kotlin-implementering
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Vedligeholdes i samarbejde med Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Den officielle Rust-implementering
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Den officielle Go-implementering

## Test din forståelse

1. Hvad er forskellen mellem en MCP-klient og en MCP-server?
2. Hvilken transport starter en lokal server som en underproces?
3. Hvad bør du undersøge, før du gør en server tilgængelig for andre brugere?

En MCP-klient opretter forbindelse til en server, som eksponerer funktioner såsom værktøjer.
Stdio-transporten bruger en lokal underproces. Undersøg sikkerhedsfasen, før du
gør en server tilgængelig for andre.

## Vigtigste pointer

- Det er enkelt at opsætte et MCP-udviklingsmiljø med sprogspecifikke SDK'er
- Når du bygger MCP-servere, skal du oprette og registrere værktøjer med tydelige skemaer
- MCP-klienter opretter forbindelse til servere og modeller for at udnytte udvidede funktioner
- Test og fejlfinding er afgørende for pålidelige MCP-implementeringer
- Udrulningsmuligheder spænder fra lokal udvikling til cloudbaserede løsninger

## Øvelse

Vi har en række eksempler, der supplerer øvelserne i alle kapitlerne i dette afsnit. Derudover har hvert kapitel også sine egne øvelser og opgaver

- [Java-beregner](./samples/java/calculator/README.md)
- [.NET-beregner](./samples/csharp/README.md)
- [JavaScript-beregner](./samples/javascript/README.md)
- [TypeScript-beregner](./samples/typescript/README.md)
- [Python-beregner](./samples/python/README.md)

## Yderligere ressourcer

- [Byg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Hvad er det næste?

Begynd med den første lektion: [Oprettelse af din første MCP-server](01-first-server/README.md)

Efter Inspector kan du følge sikkerheds- og testfaserne i
[din læringssti](#your-learning-path) før du fortsætter til modul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->