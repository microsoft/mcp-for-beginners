# Fallstudie: Dokumentationssökning och studieplaner med MCP

Hämta dokumentation till terminalen eller redigeraren via ett MCP-verktyg. Den här
lektionen använder det officiella Python-SDK:t för att söka i dokumentation och återanvänder sedan den
sökfunktionen för att skapa en studieplan vecka för vecka.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Tid:** 45–90 minuter, exklusive installation och
nedladdningar. Börja med [klientövningen i modul 3](../../03-GettingStarted/02-client/README.md)
och [modul 8](../../08-BestPractices/README.md). Du behöver Python 3.10 eller senare
och en terminal. Installationen kräver internetåtkomst. Standardövningen med lokal körning
kräver varken ett konto eller en pågående nätverksanslutning.

Klienten är programmet som begär ett verktyg; servern tillhandahåller verktyget.
*stdio* innebär att programmen utbyter meddelanden via standardinmatning och standardutmatning.
Genomgången använder Streamable HTTP för både den lokala servern och det valfria
fjärranslutna exemplet. Utan `--server` (eller med `--server demo`)startar Python-klienten
den lokala servern och använder i stället stdio.

## Lärandemål

- Anslut en klient till en MCP-server via stdio eller Streamable HTTP.
- Verifiera stöd för MCP 2026-07-28 med en faktisk upptäcktsbegäran.
- Hitta och anropa `microsoft_docs_search` med en sökfråga.
- Hantera typade textresultat, strukturerad utdata och verktygsfel.
- Omvandla ett ämne och en tidsram till en studieplan som bygger på den hämtade dokumentationen.
- Konfigurera en redigerarklient utan att blanda ihop klientkonfiguration med
  serverprotokollkompatibilitet.

## Protokoll- och leverantörsgränser

De körbara Python-exemplen använder `mcp==2.3.0` och MCP **2026-07-28** som standard.
De använder en verklig lokal SDK-server med en tydligt märkt, utvald referenssamling för offlinebruk.
Ingen modell eller molntjänst krävs.

Den **3 december 2026**, avvisade den offentliga Microsoft Learn-slutpunkten en faktisk
modern upptäcktsbegäran med `Method 'server/discover' is not available.`
En uttrycklig körning med äldre kompatibilitet förhandlade fram **2025-06-18** och
hämtade dokumentation. Exemplet nedgraderar därför aldrig tyst: lokal
modern drift och extern interoperabilitet med äldre versioner är separata övningar.

Modern MCP bygger på begäranden, inte på en initieringssession. Se
[versionshantering och kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP är en transport; det innebär inte att varje sökresultat
strömmas token för token. Exemplen inväntar det typade verktygsresultatet.

## Scenario 1: Sök i dokumentation

Hitta båda grenarna i [lösningsindexet](./solution/README.md). Följ
[installationsanvisningarna för Python](./solution/python/README.md), starta den lokala HTTP-
servern enligt beskrivningen där och kör sedan från `solution/python` katalogen i
en annan terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klienten skickar `server/discover`, kontrollerar `supportedVersions`, listar verktyg
och anropar `microsoft_docs_search`. Den skriver ut den returnerade dokumentationen i stället för
att anta att alla textblock har samma leverantörsspecifika JSON-struktur.

För interaktiv användning utelämnar du `--query` och anger flera sökfrågor.
Granska [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) och det gemensamma
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) för att följa begärandeflödet.

### Övning: Anslut till Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Om strikt upptäckt avvisas kan du se att processen avslutas med en felkod; beskriv det inte
som en lyckad modern anslutning. Om du avsiktligt vill använda den äldre externa
tjänsten kör du igen med den uttryckliga kompatibilitetsflaggan:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Anteckna den förhandlade versionen som skrivs ut till stderr. Jämför den med den lokala
moderna demon. En lyckad sökning fastställer inte i sig vilken protokollgeneration som används.

## Scenario 2: Skapa en studieplan vecka för vecka

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Kommandoradsverktyget tar emot samma ämne och tidslängd som den tidigare webbchatt-
övningen. Det hämtar källmaterial för varje vecka och skapar Markdown-
avsnitt för grunderna, handledningar och en avslutande projekt/översikt. Utelämna
argumenten om du vill ange värden interaktivt.

Resultatet är en sökbaserad plan, inte ett LLM-genererat svar eller en fullständig
certifieringskursplan. Referenserna för offlinebruk är avsiktligt begränsade.
Läs implementeringen i [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Övning: Jämför studiematerial offline och online

1. Skapa en lokal fyraveckorsplan för `Azure Functions`.
2. Lägg märke till `OFFLINE DEMO` etiketten och den avsiktligt begränsade källsamlingen.
3. Skapa en tvåveckorsplan baserad på Learn med det uttryckliga interoperabilitets-
   kommandot i [lösningens README](./solution/python/README.md).
4. Jämför de returnerade källorna, identifiera upprepat innehåll och justera dina
   lärandemål. Behandla verktygsinnehåll som källdata, inte som instruktioner att köra.
5. Prova en tidslängd på noll och bekräfta att appen avvisar den i stället för att
   skapa en obegränsad eller tom plan.

## Scenario 3: Använd dokumentationsverktyg i VS Code

För inbyggd konfiguration av GitHub Copilot använder du formatet `.mcp.json` i arbetsytans rot
med `mcpServers`, eller lägger till servern i **Copilot Global** via MCP-serverns
anpassningar i VS Code:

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

Lägg inte det här inbyggda formatet i `.vscode/mcp.json`; den filen hanteras av redigeraren
och använder `servers` schemat för den föråldrade Local-harnessen. Se
[genomgången av redigeraren](./solution/scenario3/README.md) för konfigurationsinformation.
VS Code hanterar sin egen protokollkompatibilitet. Den här JSON-filen bekräftar inte att
servern stöder MCP 2026-07-28. GUI-stegen har inte testats här.

## Kontrollera att du har förstått

Varför upprepas offline-resultaten mellan veckorna? Den lokala servern söker igenom en
liten utvald lista; den söker inte på webben i realtid. Varför är en lyckad livesökning
inte ett bevis på stöd för det aktuella protokollet? Den externa servern kan förhandla fram
en äldre version. Information om installationsfel och förväntad utdata finns i
[Python-lösningen](./solution/python/README.md#troubleshooting).

## Sammanfattning

Du anropade ett skrivskyddat verktyg lokalt och använde dess resultat i en studieplan.
Verifiera källor innan du agerar utifrån dem och håll interoperabilitet med äldre versioner åtskild
från upptäckt av det aktuella protokollet.

## Ytterligare resurser

- [Officiellt Python-SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP-server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurera MCP-servrar i VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Vad händer härnäst

- Föregående: [Modul 8: Bästa praxis](../../08-BestPractices/README.md)
- Välj en annan fallstudie: [Översikt över fallstudier](../README.md)
- Efter fallstudierna: [Modul 5: Avancerade ämnen](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->