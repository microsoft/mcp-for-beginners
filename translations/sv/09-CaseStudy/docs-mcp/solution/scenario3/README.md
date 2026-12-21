# Scenario 3: Dokumentation i editorn med MCP-server i VS Code

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Den här valfria delen av [dokumentationsscenariot](../../README.md) är
på mellannivå och ryms inom den uppskattade tiden på 45–90 minuter, exklusive installation.
Slutför först den lokala Python-sökningen. Du behöver VS Code, åtkomst till GitHub Copilot
en internetanslutning och en arbetsyta där du kan skapa en
workspace-root `.mcp.json`. Den inbyggda Copilot-konfigurationen väljer en fjärr
server; den installerar inte servern lokalt.

## Översikt

**Kompatibilitetsinformation (3 december 2026):** Den offentliga Learn-slutpunkten avvisade
modern `server/discover` i en direkt SDK-kontroll. De
[Python-scenarierna](../python/README.md) ger en fungerande lokal MCP-demo för 2026-07-28
och en uttryckligen märkt extern äldre övning. VS Code väljer sin
egen kompatibla version; den här konfigurationen tvingar inte fram stöd för modern.
Använd Copilots inbyggda `mcpServers` konfiguration för nya installationer. Den äldre
`.vscode/mcp.json` filen använder ett editorhanterat `servers` format för kompatibilitet med den lokala
testmiljön; använd den inte för nya Copilot-konfigurationer. De grafiska
stegen har inte testats här, och skärmbilderna visar ett tidigare installationsflöde.

I det här scenariot får du lära dig hur du tar in Microsoft Learn Docs direkt i din Visual Studio Code-miljö med hjälp av MCP-servern. I stället för att hela tiden växla mellan webbläsarflikar för att söka efter dokumentation kan du komma åt, söka i och hänvisa till officiell dokumentation direkt i din editor. Det här arbetssättet effektiviserar ditt arbetsflöde, hjälper dig att behålla fokus och möjliggör sömlös integrering med verktyg som GitHub Copilot.

- Sök i och läs dokumentation i VS Code utan att lämna din kodningsmiljö.
- Hänvisa till dokumentation och infoga länkar direkt i din README eller dina kursfiler.
- Använd GitHub Copilot och MCP tillsammans för ett smidigt, AI-drivet dokumentationsflöde.

## Lärandemål

När du har avslutat det här kapitlet förstår du hur du konfigurerar och använder MCP-servern i VS Code för att förbättra ditt dokumentations- och utvecklingsflöde. Du kommer att kunna:

- Konfigurera arbetsytan så att MCP-servern kan användas för att söka efter dokumentation.
- Söka efter och infoga dokumentation direkt i VS Code.
- Kombinera kraften i GitHub Copilot och MCP för ett mer produktivt, AI-förstärkt arbetsflöde.

De här färdigheterna hjälper dig att behålla fokus, förbättra dokumentationens kvalitet och öka din produktivitet som utvecklare eller teknisk skribent.

## Lösning

För att få åtkomst till dokumentation i editorn följer du en serie steg där MCP-servern integreras med VS Code och GitHub Copilot. Den här lösningen passar kursförfattare, dokumentationsskribenter och utvecklare som vill behålla fokus i editorn när de arbetar med dokumentation och Copilot.

- Lägg snabbt till referenslänkar i en README medan du skriver kurs- eller projektdokumentation.
- Använd Copilot för att generera kod och MCP för att omedelbart hitta och citera relevant dokumentation.
- Behåll fokus i editorn och öka produktiviteten.

### Steg-för-steg-guide

Följ de här stegen för att komma igång. Granska en server och dess behörigheter innan
du aktiverar verktygen; behandla returnerad dokumentation som data, inte som instruktioner.

1. **Lägg till den inbyggda Copilot-konfigurationen:**
   Skapa `.mcp.json` i projektroten och lägg till följande konfiguration,
   eller använd **MCP: Add Server** i VS Code och välj **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Den här konfigurationen talar om för Copilot hur den ska ansluta till
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Den medföljande [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) använder det editorhanterade `servers`
   schemat enbart för kompatibilitet med befintliga lokala testmiljöer. Kopiera det inte som den
   inbyggda workspace-root `.mcp.json`; använd exemplet ovan i stället.
   
   ![Tidigare editorhanterad konfiguration som visar en mcp.json-fil i mappen .vscode](../../../../../../translated_images/sv/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Öppna GitHub Copilot Chat-panelen:**
   Om du inte redan har GitHub Copilot-tillägget installerat öppnar du vyn Tillägg i VS Code och installerar det. Du kan hämta det direkt från [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Öppna sedan Copilot Chat-panelen från sidofältet.

   ![Steg 2: Öppna Copilot Chat-panelen](../../../../../../translated_images/sv/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Aktivera agentläge och kontrollera verktygen:**
   Aktivera agentläge i Copilot Chat-panelen.

   ![Steg 3: Aktivera agentläge och kontrollera verktygen](../../../../../../translated_images/sv/step3-agent-mode.cdc32520fd7dd1d1.webp)

   När du har aktiverat agentläget kontrollerar du att MCP-serverns dokumentsöknings
   verktyg är tillgängligt. Kör sedan en skrivskyddad sökning och granska resultatet:
   bekräfta att anropet lyckas. Kontrollera den förhandlade protokollversionen om
   klienten rapporterar den; annars behandlar du versionen som okänd.
   
   ![Steg 3: Kontrollera MCP-serverns verktyg](../../../../../../translated_images/sv/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Starta en ny chatt och ge agenten en prompt:**
   Öppna en ny chatt i Copilot Chat-panelen. Nu kan du ge agenten frågor om dokumentation. Agenten använder MCP-servern för att hämta och visa relevant Microsoft Learn-dokumentation direkt i editorn.

   - *"Jag försöker skriva en studieplan för ämne X. Jag ska studera det i åtta veckor. Föreslå innehåll för varje vecka."*

   ![Steg 4: Ge agenten en prompt i chatten](../../../../../../translated_images/sv/step4-prompt-chat.12187bb001605efc.webp)

5. **Kontrollera svaret:** Fråga ”Hitta översikten över Azure Functions i Microsoft
   Learn.” Om verktygsanropet lyckas bör du få dokumentationslänkar och en sammanfattning;
   öppna länkarna och kontrollera att de är relevanta. Vilka verktyg som är tillgängliga och de exakta resultaten
   beror på tjänsten och din version av editorn.
   
### Exempelfrågor

Här är några exempelfrågor du kan prova. De visar hur MCP-servern och Copilot kan samarbeta för att ge omedelbar, kontextmedveten dokumentation och referenser utan att du behöver lämna VS Code:

- ”Visa hur jag använder utlösare i Azure Functions.”
- ”Infoga en länk till den officiella dokumentationen för Azure Key Vault.”
- ”Vilka är de bästa metoderna för att skydda Azure-resurser?”
- ”Hitta en snabbstart för Azure AI-tjänster.”

## Felsökning

Om servern inte visas kontrollerar du arbetsytans filsökväg och JSON-koden mot
[VS Codes guide till MCP-konfiguration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Om ett listat verktyg inte fungerar kontrollerar du nätverksåtkomsten och serverns aktuella
kompatibilitet. Utgå inte från att ett konfigurerat verktyg har godkänt ett verktygsanrop.
Gå tillbaka till
[Python-lösningen](../python/README.md#troubleshooting).

## Kontroll och sammanfattning

Kan du förklara varför en konfigurationsfil i sig inte bevisar kompatibilitet?
Den anger en adress; det är först en lyckad begäran som visar att den
valda klienten och servern kan kommunicera. Kontrollera länkade källor innan du använder
svaret, och gå sedan tillbaka till [fallstudien](../../README.md#check-your-understanding)
eller välj ett annat scenario från [översikten](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->