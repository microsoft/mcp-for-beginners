# Säkerhetskalkylator för innehåll

Den här lektionen riktar sig till [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 och
LangChain4j 1.24.1. MCP-klienten väljer uttryckligen `2026-07-28`, utan
äldre reservlösning.

Det här är en avancerad, valfri del av den
[praktiska implementeringslektionen](../../../README.md), som beräknas ta 60–120
minuter, exklusive konfigurering, nedladdningar och etablering av molnresurser. Du bör vara
bekväm med Java, att köra en HTTP MCP-server och miljövariabler.
Offline-testerna kräver inga Azure-resurser. Webbövningen kräver en modelldistribution i Microsoft
Foundry, en Azure Content Safety-resurs och en igångkörd
kalkylatorserver. Molntjänster kan medföra kostnader.

Du får följa en prompt genom kontroll, en modell och ett kalkylatorverktyg, samt
identifiera vilka kontroller som inte ersätter autentisering eller behörighetskontroll.
LangChain4j är ett Java-bibliotek som kopplar modellen till MCP-klienten. En
slutpunkt är adressen som programmet använder för att nå en tjänst. En modelldistribution
är en modell som gjorts tillgänglig via en tjänstslutpunkt.

## Systemarkitektur

Projektet visar en webbapplikation som använder innehållssäkerhetskontroll innan användarprompter skickas till en kalkylatortjänst via Model Context Protocol (MCP).

![Sekvensdiagram som visar promptkontroll, kalkylatoranrop och kontroll av svar.](../../../../../../translated_images/sv/plant.b079fed84e945b7c.webp)

Steget ”Visa varning” i diagrammet är ofullständigt när svaret är osäkert:
den visade säkerhetsanalysen innehåller också den flaggade svarstexten.

### Så fungerar det

1. **Användarinmatning**: Användaren skriver en beräkningsprompt i webbgränssnittet
2. **Innehållssäkerhetskontroll (Indata)**: Prompten analyseras av Azure Content Safety API
3. **Säkerhetsbeslut (Indata)**:
   - Om innehållet är säkert (allvarlighetsgrad < 2 i alla kategorier), skickas det vidare till kalkylatorn
   - Om innehållet flaggas som potentiellt skadligt avbryts processen och en varning visas
4. **Kalkylatorintegration**: Säkert innehåll bearbetas av LangChain4j, som kommunicerar med MCP-kalkylatorservern
5. **Innehållssäkerhetskontroll (Utdata)**: Bottens svar analyseras av Azure Content Safety API
6. **Säkerhetsbeslut (Utdata)**:
   - Om bottens svar är säkert visas det för användaren
   - Om bottens svar flaggas som potentiellt skadligt visas en varning i svarsfältet,
     men den visade säkerhetsanalysen innehåller fortfarande den
     flaggade svarstexten
7. **Svar**: Resultaten (om de är säkra) visas för användaren tillsammans med båda säkerhetsanalyserna

## Använd Model Context Protocol med kalkylatortjänster

Det här projektet visar hur du använder Model Context Protocol (MCP) för att anropa MCP-kalkylatortjänster från LangChain4j. Implementeringen använder en lokal MCP-server som körs på port 8080 och tillhandahåller kalkylatorfunktioner.

### Konfigurera Azure Content Safety

Innan du använder innehållssäkerhetsfunktionerna behöver du skapa en Azure Content Safety-tjänstresurs:

1. Logga in på [Azure Portal](https://portal.azure.com)
2. Klicka på ”Skapa en resurs” och sök efter ”Content Safety”
3. Välj ”Content Safety” och klicka på ”Skapa”
4. Ange ett unikt namn för resursen
5. Välj din prenumeration och resursgrupp (eller skapa en ny)
6. Välj en region som stöds (se [Regiontillgänglighet](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) för mer information)
7. Välj en lämplig prisnivå
8. Klicka på ”Skapa” för att distribuera resursen
9. När distributionen är klar klickar du på ”Gå till resurs”
10. Välj ”Nycklar och slutpunkt” i den vänstra panelen under ”Resurshantering”
11. Kopiera någon av nycklarna och slutpunktens URL för användning i nästa steg

### Konfigurera miljövariabler

Ange slutpunkten och API-nyckeln för Microsoft Foundry-modellen samt namnet på din befintliga
distribution i terminalen där appen ska startas. Följande
exempel gäller PowerShell. Ersätt platshållarna lokalt och checka aldrig in nycklar:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Använd `export` i stället i ett POSIX-skal:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Ange följande för innehållssäkerhetsfunktionerna:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Programmet behöver giltiga autentiseringsuppgifter. Om inställningar för Content Safety saknas
används platshållarvärden, som inte autentiserar; om modellens slutpunkt saknas
kan programmet inte starta. Klistra inte in hemligheter i promptar och
dela inte terminalutdata som innehåller dem.

### Starta MCP-kalkylatorservern

Följ instruktionerna i en separat terminal för
[Java-kalkylatorservern](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
för att bygga och köra servern på localhost:8080. Låt den vara igång medan du använder
appen. Klienten ansluter till `http://127.0.0.1:8080/mcp` via Streamable
HTTP.

## Projektbeskrivning

Det här projektet visar integrering av Model Context Protocol (MCP) med LangChain4j för att anropa kalkylatortjänster. Viktiga funktioner:

- Användning av MCP för att ansluta till en kalkylatortjänst för grundläggande matematiska operationer
- Innehållssäkerhetskontroll i två lager av både användarprompter och botsvar
- Integrering med en distribuerad Microsoft Foundry-modell via LangChain4j
- Användning av Streamable HTTP-transport för MCP (LangChain4j `StreamableHttpMcpTransport`)
- Byggd med Java 25 LTS, Spring Boot 4.1.2 och LangChain4j 1.24.1

## Bygg och testa

```powershell
mvn clean verify
```

Kör detta från `04-PracticalImplementation/samples/java/containerapp` och
förvänta dig att Maven visar `BUILD SUCCESS`. Om Maven eller Java inte hittas kontrollerar du
installerade versioner och terminal `PATH`; om beroenden inte kan hämtas kontrollerar du
registeranslutningen och försöker igen efter att ha felsökt felet.

Offline-testerna startar en lokal testserver och kontrollerar att MCP-klienten kan
identifiera, lista och anropa verktyg med den version och de HTTP-huvuden som krävs.
Andra tester ersätter modell- och Content Safety-tjänsterna med testdubletter,
så att de kan kontrollera in- och utdata utan Azure. Kalkylatorns
verktygslista är fast; klienten prenumererar inte på ändringar i verktygslistan.

Microsoft Entra ID är Microsofts tjänst för identitets- och åtkomsthantering.
Live-anrop till Content Safety och Microsoft Foundry-modeller samt Entra ID och Azure
kräver separata autentiseringsuppgifter och måste kontrolleras var för sig.
Webbapplikationen är som standard bunden till `127.0.0.1` ; granska autentisering och
HTTP-skydd innan du gör den tillgänglig utanför din dator.

## Integrering med Content Safety

Projektet kontrollerar både användarinmatning och systemets svar:

1. **Kontroll av indata**: Alla användarprompter analyseras för skadliga innehållskategorier, såsom hatpropaganda, våld, självskadebeteende och sexuellt innehåll, innan de bearbetas.

2. **Kontroll av utdata**: Systemet kontrollerar genererade svar med hjälp av
   samma innehållssäkerhetsfilter. Analysen visar den kontrollerade texten,
   inklusive flaggade svar.

Kontroll minskar risken, men garanterar inte att allt skadligt innehåll
upptäcks. Granska tjänstens kategorier och tröskelvärden för ditt användningsfall.

## Webbklient

Programmet har ett användarvänligt webbgränssnitt där användare kan interagera med systemet Content Safety Calculator:

### Webbgränssnittets funktioner

- Enkelt och intuitivt formulär för att ange beräkningsprompter
- Innehållssäkerhetsvalidering i två lager (av indata och utdata)
- Återkoppling i realtid om promptens och svarets säkerhet
- Färgkodade säkerhetsindikatorer som är lätta att tolka
- Ren och responsiv design som fungerar på olika enheter
- Exempel på säkra promptar som vägleder användarna

### Använd webbklienten

1. Starta programmet:
   ```sh
   mvn spring-boot:run
   ```

2. Öppna webbläsaren och gå till `http://localhost:8087`

3. Ange en beräkningsprompt i textfältet (t.ex. ”Beräkna summan av 24.5 och 17.3”)

4. Klicka på ”Skicka” för att behandla begäran

5. Visa resultaten, som innehåller:
   - Innehållssäkerhetsanalys av prompten
   - Det beräknade resultatet (om prompten var säker)
   - Innehållssäkerhetsanalys av bottens svar
   - Eventuella säkerhetsvarningar om indata eller utdata flaggades

I exemplet ovan bör ett lyckat svar visa resultatet `41.8`
och båda säkerhetsanalyserna. Formuleringen i modellens svar kan variera. Om programmet inte startar
kontrollerar du miljövariablerna och bekräftar att kalkylatorn lyssnar på
port 8080. Om kontroller eller modell-anrop misslyckas kontrollerar du relevant slutpunkt,
distribution, autentiseringsuppgifter och tjänståtkomst. Publicera inte autentiseringsuppgifter när du
delar felmeddelanden. Tryck på Ctrl+C i varje terminal för att stoppa båda lokala processerna.
Ta bort eventuella molnresurser som skapats enbart för den här övningen när du är klar.

## Kontrollera och fortsätt

**Kontrollera:** Betyder godkänd indatakontroll att det genererade svaret är säkert
eller att användaren har behörighet att anropa ett verktyg? Nej. Appen kontrollerar
svaret separat, och kontrollen ger varken behörighet eller garanterar
säkerhet.

Appen kontrollerar prompten, anropar modellen och kalkylatorn för godkänd indata
och kontrollerar svaret. Exemplet är en lokal demonstration, inte en
säkerhetsgräns för produktion.
Gå tillbaka till [lektionsövningen](../../../README.md#exercise) eller fortsätt till
[bästa praxis](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->