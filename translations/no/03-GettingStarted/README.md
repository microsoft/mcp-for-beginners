# Kom i gang

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Bygg din første MCP-server](../../../translated_images/no/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

## Læringsløpet ditt

Fullfør først [Kjernebegrepene](../01-CoreConcepts/README.md). Følg deretter disse
leksjonene i rekkefølge. En **server** eksponerer verktøy eller data; en **klient** kobler seg til den
til den. En stor språkmodell (LLM) er valgfri for de to første leksjonene.
Stdio betyr standard input og output: strømmene en vert bruker til å utveksle
meldinger med en lokal serverprosess.

1. [Bygg din første server](01-first-server/README.md).
2. [Opprett en klient](02-client/README.md).
3. [Legg til en LLM i klienten](03-llm-client/README.md).
4. [Bruk en server i Visual Studio Code](04-vscode/README.md).
5. [Bruk den lokale stdio-transporten](05-stdio-server/README.md).
6. [Bruk Streamable HTTP](06-http-streaming/README.md).
7. [Inspiser og feilsøk en server](13-mcp-inspector/README.md).

Studer deretter [MCP-sikkerhet](../02-Security/README.md), så
[enkel autentisering](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), og
[Microsoft Entra-sikkerhet](../05-AdvancedTopics/mcp-security-entra/README.md).
Gå tilbake hit for [testing](08-testing/README.md) og
[distribusjon](09-deployment/README.md), og fortsett deretter til
[praktisk implementering](../04-PracticalImplementation/README.md).

### Valgfrie læringsløp

Utforsk [Microsoft Foundry Toolkit](07-aitk/README.md) eller
[andre MCP-verter](12-mcp-hosts/README.md) når du kan kjøre en lokal server.
Etter kjerneløpet kan du prøve [avansert serverbruk](10-advanced/README.md),
[tilstandsløse forespørsler og eksplisitte håndtak](17-stateless-core/README.md),
[brukerinput over flere rundeturer](18-multi-round-trip/README.md) (inkludert
URL-modus: spør i nettleseren uten å eksponere legitimasjon),
[abonnementer og endringshendelser](19-subscriptions/README.md),
[migrer en november-peer og bevis hvilken protokoll som ble kjørt](20-migrate-legacy-peer/README.md), eller
[MCP Apps](15-mcp-apps/README.md). Dette går utover nybegynnerløpet.

De frittstående Sampling-demoene ble fjernet. Se
[hvor leksjon 3.14 ble flyttet](14-sampling/README.md): spør en bruker i 3.18, eller kall
en modell direkte i 5.6.

**Valgfritt – krever sky:** [Hva er Foundry Toolbox?](16-foundry-toolbox/README.md)
viser verktøyene i en Microsoft Foundry-verktøykasse. Den krever Azure (betalte ressurser)
og er utenfor det gratis nybegynnersporet.

Model Context Protocol (MCP) er en åpen protokoll som standardiserer hvordan applikasjoner gir kontekst til LLM-er. Tenk på MCP som en USB-C-port for AI-applikasjoner – den gir en standardisert måte å koble AI-modeller til ulike datakilder og verktøy på.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Sette opp utviklingsmiljøer for MCP i C#, Java, Python, TypeScript og JavaScript
- Bygge og distribuere grunnleggende MCP-servere med egendefinerte funksjoner (ressurser, ledetekster og verktøy)
- Opprette vertsprogrammer som kobler seg til MCP-servere
- Teste og feilsøke MCP-implementasjoner
- Forstå vanlige oppsettsutfordringer og løsningene på dem
- Koble MCP-implementasjonene dine til populære LLM-tjenester

## Sette opp MCP-miljøet

Før du begynner å arbeide med MCP, er det viktig å klargjøre utviklingsmiljøet og forstå den grunnleggende arbeidsflyten. Denne delen veileder deg gjennom de første oppsettstrinnene, slik at du får en god start med MCP.

### Forutsetninger

Før du går i gang med MCP-utvikling, må du sørge for at du har:

- **Utviklingsmiljø**: For språket du har valgt (C#, Java, Python, TypeScript eller JavaScript)
- **IDE/Redigeringsprogram**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller et hvilket som helst moderne kodeverktøy
- **Pakkehåndterere**: NuGet, Maven/Gradle, pip eller npm/yarn
- **API-nøkler**: Bare for eksempler som kaller en ekstern AI-tjeneste; den første
  lokale serveren og klienten trenger ingen. Ikke legg nøkler i kildekodekontroll.


### Offisielle SDK-er

I de kommende kapitlene vil du se løsninger bygget med Python, TypeScript,
Java og .NET. Her er de offisielle SDK-ene.

SDK-støtte for MCP `2026-07-28` rulles ut uavhengig for hvert språk.
Før du kjører et eksempel, bør du sjekke pakkeversjonen og SDK-ens versjonsmerknader
for støttede protokollrevisjoner. Se
[den offisielle SDK-listen](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Vedlikeholdes i samarbeid med Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Vedlikeholdes i samarbeid med Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Den offisielle TypeScript-implementasjonen
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Den offisielle Python-implementasjonen (`MCPServer`, kalt `FastMCP` før SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Den offisielle Kotlin-implementasjonen
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Vedlikeholdes i samarbeid med Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Den offisielle Rust-implementasjonen
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Den offisielle Go-implementasjonen

## Sjekk forståelsen din

1. Hva er forskjellen mellom en MCP-klient og en MCP-server?
2. Hvilken transport starter en lokal server som en underprosess?
3. Hva bør du studere før du eksponerer en server for andre brukere?

En MCP-klient kobler seg til en server, som eksponerer funksjoner som verktøy.
Stdio-transporten bruker en lokal underprosess. Studer sikkerhetsdelen før du
gjør en server tilgjengelig for andre.

## Viktige punkter

- Det er enkelt å sette opp et MCP-utviklingsmiljø med språkspesifikke SDK-er
- Å bygge MCP-servere innebærer å opprette og registrere verktøy med tydelige skjemaer
- MCP-klienter kobler seg til servere og modeller for å dra nytte av utvidede funksjoner
- Testing og feilsøking er avgjørende for pålitelige MCP-implementasjoner
- Distribusjonsalternativene spenner fra lokal utvikling til skybaserte løsninger

## Øving

Vi har et sett med eksempler som supplerer øvelsene du vil møte i alle kapitlene i denne delen. I tillegg har hvert kapittel også egne øvelser og oppgaver

- [Java-kalkulator](./samples/java/calculator/README.md)
- [.NET-kalkulator](./samples/csharp/README.md)
- [JavaScript-kalkulator](./samples/javascript/README.md)
- [TypeScript-kalkulator](./samples/typescript/README.md)
- [Python-kalkulator](./samples/python/README.md)

## Ytterligere ressurser

- [Bygg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Hva er det neste

Begynn med den første leksjonen: [Opprette din første MCP-server](01-first-server/README.md)

Etter Inspector følger du sikkerhets- og testdelene i
[læringsløpet ditt](#your-learning-path) før du fortsetter til modul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->