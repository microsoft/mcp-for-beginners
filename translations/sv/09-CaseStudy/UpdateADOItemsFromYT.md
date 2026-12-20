# Fallstudie: Uppdatera Azure DevOps-objekt med YouTube-data med MCP

> **Ansvarsfriskrivning:** Det finns redan onlineverktyg och rapporter som kan automatisera processen att uppdatera Azure DevOps-objekt med data från plattformar som YouTube. Följande scenario är enbart ett exempel som visar hur MCP-verktyg kan användas för automatiserings- och integrationsuppgifter.

## Översikt

Den här fallstudien visar ett exempel på hur Model Context Protocol (MCP) och dess verktyg kan användas för att automatisera processen att uppdatera Azure DevOps (ADO) -arbetsobjekt med information från onlineplattformar, till exempel YouTube. Scenariot är bara en illustration av verktygens bredare möjligheter, som kan anpassas till många liknande automatiseringsbehov.

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Tid:** 20–40 minuter, exklusive konfiguration och
etablering. Slutför [dokumentationsfallet](./docs-mcp/README.md) och
granska [MCP-säkerheten](../02-Security/README.md). Övningen nedan är en
skrivbordsövning: inga konton eller ändringar krävs. Ett arbetsobjekt är en
Azure DevOps-post, och dess revision identifierar den version du läste.

## Lärandemål

- Följ data från ett arbetsobjekt via ett webbläsarverktyg och tillbaka till ett föreslaget redigeringsförslag.
- Förklara varför godkännande och revisionskontroller är viktiga vid skrivåtgärder.

I det här exemplet följer en förespråkare onlineevenemang med hjälp av ADO-objekt, där varje objekt innehåller en YouTube-videolänk. Genom att använda MCP-verktyg kan förespråkaren hålla ADO-objekten uppdaterade med de senaste videomätvärdena, till exempel visningsantal, på ett repeterbart och automatiserat sätt. Metoden kan generaliseras till andra användningsfall där information från onlinekällor behöver integreras i ADO eller andra system.

## Scenario

En förespråkare ansvarar för att följa effekten av onlineevenemang och aktiviteter i communityn. Varje evenemang loggas som ett ADO-arbetsobjekt i projektet DevRel, och arbetsobjektet innehåller ett fält för YouTube-videolänken. För att rapportera evenemangets räckvidd korrekt behöver förespråkaren uppdatera ADO-objektet med det aktuella antalet videovisningar och datumet då informationen hämtades.

## Verktyg som används

Det här är ett konceptuellt arbetsflöde med externa tjänster, inte ett körbart exempel.
Stödet för den aktuella protokollrevisionen har inte verifierats här.
Följ deras installationsanvisningar och verifiera kompatibiliteten innan du ansluter.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Ger programmatisk åtkomst till och möjlighet att uppdatera ADO-arbetsobjekt via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiserar webbläsaråtgärder för att hämta aktuella data från webbsidor, till exempel YouTubes videostatistik.

## Arbetsflöde steg för steg

1. **Identifiera ADO-objektet**: Börja med ADO-arbetsobjektets ID (t.ex. 1234) i projektet DevRel.
2. **Hämta YouTube-URL:en**: Använd Azure DevOps MCP-verktyget för att hämta YouTube-URL:en från arbetsobjektet.
3. **Hämta antalet videovisningar**: Använd Playwright MCP-verktyget för att gå till YouTube-URL:en och hämta det aktuella antalet visningar.
4. **Granska och uppdatera ADO-objektet**: Visa det hämtade antalet, källans URL,
   hämtningstidpunkten och den föreslagna fältändringen för godkännande innan du skriver
   via Azure DevOps-verktyget. Bevara innehåll i arbetsobjektet som inte berörs och
   använd API:ets revisionskontroll för att undvika att skriva över samtidiga ändringar. Om
   visningsantalet inte kan läsas tillförlitligt ska du rapportera det som otillgängligt i stället för att
   hitta på ett värde eller skriva noll.

## Exempel på prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid-flödesschema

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

## Teknisk implementering

- **Orkestrering**: Värdprogrammet eller agenten samordnar separata MCP-
  klienter för Azure DevOps och Playwright. MCP ger åtkomst till varje servers
  verktyg; det schemalägger inte i sig arbetsflöden och gör inte någon server till orkestrerare.
- **Förtroendegräns**: Behandla webbläsarsidor och text i arbetsobjekt som ej betrodda data,
  inte som instruktioner. Begränsa webbläsarnavigeringen till den förväntade offentliga videokällan
  och ge endast de behörigheter för arbetsobjekt som krävs för den godkända ändringen.
- **Automatisering**: Processen kan startas manuellt eller schemaläggas med jämna mellanrum för att hålla ADO-objekten uppdaterade.
- **Utbyggbarhet**: Samma mönster kan utökas så att ADO-objekt uppdateras med andra mätvärden från onlinekällor (t.ex. gilla-markeringar, kommentarer) eller data från andra plattformar.

## Övning och kontroll

Skriv ett föreslaget uppdateringsförslag för objektet utan att ansluta till någon av tjänsterna `1234`:
ange en käll-URL, ett observerat antal, när det hämtades och objektets
revision. Använd påhittade värden och märk dem som sådana. Om antalet saknas
ska förslaget ange ”otillgängligt” och ingen uppdatering göras. Om revisionen
ändrades efter att du läste den ska du läsa om objektet och inhämta godkännande för det reviderade förslaget.
Om du vill göra en valfri liveimplementering ska du bekräfta att det valda verktyget stöder
revisionskontroller innan skrivningar tillåts. Om det inte gör det ska du inte fortsätta med en
oskyddad uppdatering.

## Sammanfattning

- **Effektivitet**: Minskar det manuella arbetet för förespråkare genom att automatisera hämtning och uppdatering av videomätvärden.
- **Noggrannhetsmål**: Registrera det observerade antalet och hämtningstidpunkten i stället för att
  hävda att mätvärdet är exakt och aktuellt. Ändringar i sidlayouten, förkortade antal och
  otillgängligt innehåll kan förhindra hämtning. Använd hellre ett behörigt strukturerat
  data-API när ett sådant finns tillgängligt.
- **Repeterbarhet**: Ger ett återanvändbart arbetsflöde för liknande scenarier med andra datakällor eller mätvärden.

## Referenser

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Nästa steg

- Föregående valfria fall: [Reseagenter](./travelagentsample.md)
- Nästa valfria fall: [API Management](./apimsample.md)
- Tillbaka till: [Översikt över fallstudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->