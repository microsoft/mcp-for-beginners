# Använda en server från GitHub Copilot Agent-läget

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Nybörjare. **Beräknad tidsåtgång:** 45–90 minuter, exklusive installation.
**Förkunskaper:** [Skapa en klient](../02-client/README.md), en lokal MCP-
server, Visual Studio Code och GitHub Copilot-tillägget.
Övningen använder Node.js 26.14.0 LTS och en fullständig klon av ett kodförråd.

**Lärstig:** [Föregående: Klient med en LLM](../03-llm-client/README.md) |
[Nästa: stdio-transport](../05-stdio-server/README.md).

Visual Studio Code med GitHub Copilot är en MCP-värd. Värden skapar en
MCP-klient för varje server, vilket gör serverns verktyg tillgängliga i din
redigerare. En GitHub MCP-server kan till exempel låta dig arbeta med GitHub via
prompter i stället för att skriva varje kommando i en terminal.

## Översikt

Den här lektionen går igenom hur du ansluter en MCP-server till en Copilot-session i
Visual Studio Code.

## Lärandemål

När lektionen är slut kommer du att kunna:

- Använda en MCP-server via Visual Studio Code.
- Köra funktioner som verktyg via GitHub Copilot.
- Konfigurera Visual Studio Code så att programmet hittar och hanterar din MCP-server.

## Användning

Använd VS Code-gränssnittet för att lägga till servern i en Copilot-session. Granska
serverns kommando och behörigheter innan du startar den.

### Tidigare gränssnittsexempel

De här skärmbilderna visar ett tidigare gränssnitt. Följ de aktuella stegen
nedan för Copilot-sessioner.

![Tidigare meny för chattläge med Agent valt.](../../../../translated_images/sv/chat-mode-agent.729a22473f822216.webp)
![Tidigare verktygsval med verktyg från fetch- och memory-servrarna.](../../../../translated_images/sv/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Tidigare serverlista med stoppade fetch- och memory-servrar.](../../../../translated_images/sv/mcp-list-servers.fce89eefe3f30032.webp)

Låt oss gå igenom hur vi använder det visuella gränssnittet i de kommande avsnitten.

## Tillvägagångssätt

Så här behöver vi gå till väga på en övergripande nivå:

- Konfigurera en fil så att MCP-servern hittas.
- Starta/Anslut till servern så att den kan visa sina funktioner.
- Använd funktionerna via GitHub Copilot Chat-gränssnittet.

Bra, nu när vi förstår flödet ska vi prova att använda en MCP-server via Visual Studio Code i en övning.

## Övning: Använda en server

I den här övningen konfigurerar vi Visual Studio Code så att programmet hittar din MCP-server, så att den kan användas från GitHub Copilot Chat-gränssnittet.

### -1- Bygg servern

I det här exemplet utgår vi från att du har öppnat det här kodförrådet i VS Code. Börja med att
[TypeScript first server](../01-first-server/solution/typescript/README.md).
bygga den servern i dess egen projektmapp:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Lägg till servern i Copilot

1. I en VS Code-chattsession väljer du **Copilot** som mål för sessionen.
1. Öppna kommandopaletten, kör **MCP: Add Server**, och välj **Command
   (stdio)**.
1. Ange `node` följt av den absoluta sökvägen till den byggda
   `01-first-server/solution/typescript/build/index.js` filen i din arbetskopia.
   Sätt sökvägen inom citattecken om den innehåller blanksteg.
1. Namnge servern `hello-mcp`och välj **Global** > **Copilot Global**.
   Granska serverns förtroendeprompt innan du godkänner den.

Den guidade konfigurationen använder Copilots inbyggda konfiguration. Det äldre
`.vscode/mcp.json` `servers` formatet hanteras av redigeraren och tillhör den
föråldrade Local-harnessen; kvalificerade befintliga poster kan vidarebefordras, men
bör inte användas som standard för en ny Copilot-konfiguration. Se
[konfigurationsreferensen](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
för delning mellan arbetsytor och kompatibilitet.

### -3- Kör ett verktyg

1. Be Copilot att använda `hello-mcp` verktyget addition för att addera 22 och 1.
1. Granska och godkänn verktygsanropet om du uppmanas till det. Kontrollera informationen om verktygsanropet
   för att bekräfta att det använde verktyget `add` och returnerade 23.

Om servern inte startar kontrollerar du den absoluta sökvägen och bekräftar att `node` finns i
din PATH, och granskar serverutdata via **MCP: List Servers**. För
mer hjälp, se [MCP-felsökning](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Uppgift

Lägg till servern i Copilot, anropa dess `add` verktyg och granska resultatet.
Inaktivera sedan servern när du inte längre behöver den.

## Lösning

[Lösning](./solution/README.md)

## Viktiga punkter

Det här är kapitlets viktigaste punkter:

- Visual Studio Code med GitHub Copilot är en värd som skapar en klient för
  varje MCP-server som den ansluter till.
- GitHub Copilot Chat-gränssnittet är hur du interagerar med servrarna.
- Copilots inbyggda konfiguration skiljer sig från det äldre formatet som hanteras av redigeraren.
  Lägg inte API-nycklar i delade konfigurationsfiler.

## Kontrollera dina kunskaper

Varför ska du kontrollera verktygsanropet utöver chatsvaret? Informationen om verktygsanropet
visar vilket MCP-verktyg som anropades och vad det returnerade.

## Exempel

- [Java-kalkylator](../samples/java/calculator/README.md)
- [.NET-kalkylator](../samples/csharp/README.md)
- [JavaScript-kalkylator](../samples/javascript/README.md)
- [TypeScript-kalkylator](../samples/typescript/README.md)
- [Python-kalkylator](../samples/python/README.md)

## Ytterligare resurser

- [Visual Studio-dokumentation](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Nästa steg

- Nästa: [Skapa en stdio-server](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->