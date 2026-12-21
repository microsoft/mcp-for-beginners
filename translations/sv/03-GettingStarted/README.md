# Kom igång

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Bygg din första MCP-server](../../../translated_images/sv/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klicka på bilden ovan för att se en video av den här lektionen)_

## Din utbildningsväg

Börja med att slutföra [grundläggande begrepp](../01-CoreConcepts/README.md). Följ sedan dessa
lektioner i ordning. En **server** tillhandahåller verktyg eller data; en **klient** ansluter
till den. En stor språkmodell (LLM) är valfri för de två första lektionerna.
Stdio står för standard input och output: strömmarna som en värd använder för att utbyta
meddelanden med en lokal serverprocess.

1. [Bygg din första server](01-first-server/README.md).
2. [Skapa en klient](02-client/README.md).
3. [Lägg till en LLM i klienten](03-llm-client/README.md).
4. [Använd en server i Visual Studio Code](04-vscode/README.md).
5. [Använd den lokala stdio-transporten](05-stdio-server/README.md).
6. [Använd Streamable HTTP](06-http-streaming/README.md).
7. [Inspektera och felsöka en server](13-mcp-inspector/README.md).

Studera härnäst [MCP-säkerhet](../02-Security/README.md), sedan
[enkel autentisering](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), och
[Microsoft Entra-säkerhet](../05-AdvancedTopics/mcp-security-entra/README.md).
Kom tillbaka hit för [testning](08-testing/README.md) och
[distribution](09-deployment/README.md), fortsätt sedan till
[praktisk implementering](../04-PracticalImplementation/README.md).

### Valfria vägar

Utforska [Microsoft Foundry Toolkit](07-aitk/README.md) eller
[andra MCP-värdar](12-mcp-hosts/README.md) när du kan köra en lokal server.
När du har gått igenom grundspåret kan du prova [avancerad serveranvändning](10-advanced/README.md),
[tillståndslösa begäranden och explicita handtag](17-stateless-core/README.md),
[indata från användaren i flera rundor](18-multi-round-trip/README.md) (inklusive
URL-läge: ställ frågor i webbläsaren utan att exponera autentiseringsuppgifter),
[prenumerationer och ändringshändelser](19-subscriptions/README.md),
[migrera en novemberversion av en peer och bevisa vilket protokoll som användes](20-migrate-legacy-peer/README.md), eller
[MCP-appar](15-mcp-apps/README.md). Dessa går utöver nybörjarspåret.

De fristående Sampling-demonstrationerna har tagits bort. Se
[vart lektion 3.14 har flyttats](14-sampling/README.md): fråga en användare i 3.18 eller anropa
en modell direkt i 5.6.

**Valfritt – moln krävs:** [Vad är Foundry Toolbox?](16-foundry-toolbox/README.md)
visar verktygen i en Microsoft Foundry-verktygslåda. Den kräver Azure (betalda resurser)
och ingår inte i det kostnadsfria nybörjarspåret.

Model Context Protocol (MCP) är ett öppet protokoll som standardiserar hur program tillhandahåller kontext till LLM:er. Tänk på MCP som en USB-C-port för AI-program – den erbjuder ett standardiserat sätt att ansluta AI-modeller till olika datakällor och verktyg.

## Lärandemål

När du har slutfört den här lektionen kan du:

- Konfigurera utvecklingsmiljöer för MCP i C#, Java, Python, TypeScript och JavaScript
- Bygga och distribuera grundläggande MCP-servrar med anpassade funktioner (resurser, promptar och verktyg)
- Skapa värdprogram som ansluter till MCP-servrar
- Testa och felsöka MCP-implementationer
- Förstå vanliga konfigurationsproblem och deras lösningar
- Ansluta dina MCP-implementationer till populära LLM-tjänster

## Konfigurera din MCP-miljö

Innan du börjar arbeta med MCP är det viktigt att förbereda utvecklingsmiljön och förstå det grundläggande arbetsflödet. I det här avsnittet går vi igenom de första konfigurationsstegen så att du får en smidig start med MCP.

### Förkunskaper

Innan du börjar utveckla med MCP bör du se till att du har:

- **Utvecklingsmiljö**: för det språk du har valt (C#, Java, Python, TypeScript eller JavaScript)
- **IDE/redigerare**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm eller någon modern kodredigerare
- **Pakethanterare**: NuGet, Maven/Gradle, pip eller npm/yarn
- **API-nycklar**: Endast för exempel som anropar en extern AI-tjänst; den första
  lokala servern och klienten behöver ingen. Förvara inte nycklar i källkodshanteringen.


### Officiella SDK:er

I de kommande kapitlen får du se lösningar som bygger på Python, TypeScript,
Java och .NET. Här är de officiella SDK:erna.

SDK-stöd för MCP `2026-07-28` lanseras separat för varje språk.
Innan du kör ett exempel bör du kontrollera paketversionen och SDK:ns versionsinformation
för vilka protokollrevisioner som stöds. Se
[den officiella SDK-listan](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Underhålls i samarbete med Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Underhålls i samarbete med Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Den officiella TypeScript-implementationen
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Den officiella Python-implementationen (`MCPServer`, kallad `FastMCP` före SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Den officiella Kotlin-implementationen
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Underhålls i samarbete med Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Den officiella Rust-implementationen
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Den officiella Go-implementationen

## Kontrollera vad du har lärt dig

1. Vad är skillnaden mellan en MCP-klient och en MCP-server?
2. Vilken transport startar en lokal server som en underprocess?
3. Vad bör du studera innan du gör en server tillgänglig för andra användare?

En MCP-klient ansluter till en server som tillhandahåller funktioner, till exempel verktyg.
Stdio-transporten använder en lokal underprocess. Studera säkerhetsavsnittet innan
du gör en server tillgänglig för andra.

## Viktiga slutsatser

- Det är enkelt att konfigurera en MCP-utvecklingsmiljö med språkspecifika SDK:er
- Att bygga MCP-servrar innebär att skapa och registrera verktyg med tydliga scheman
- MCP-klienter ansluter till servrar och modeller för att dra nytta av utökade funktioner
- Testning och felsökning är avgörande för tillförlitliga MCP-implementationer
- Distributionsalternativen sträcker sig från lokal utveckling till molnbaserade lösningar

## Övning

Vi har en uppsättning exempel som kompletterar övningarna i alla kapitel i det här avsnittet. Dessutom har varje kapitel egna övningar och uppgifter

- [Java-kalkylator](./samples/java/calculator/README.md)
- [.NET-kalkylator](./samples/csharp/README.md)
- [JavaScript-kalkylator](./samples/javascript/README.md)
- [TypeScript-kalkylator](./samples/typescript/README.md)
- [Python-kalkylator](./samples/python/README.md)

## Ytterligare resurser

- [Bygg agenter med Model Context Protocol på Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Vad händer härnäst

Börja med den första lektionen: [Skapa din första MCP-server](01-first-server/README.md)

Följ säkerhets- och testningsavsnitten efter Inspector i
[din utbildningsväg](#your-learning-path) innan du fortsätter till modul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->