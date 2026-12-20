# Lab 2: Anslut en webbläsaragent till moderna MCP-verktyg

Bygg en webbläsaragent för automatisering som hittar verktyg, navigerar på en sida med
Playwright och eventuellt skickar verktygsresultat till en Microsoft Foundry-modell.
Den här lektionen riktar sig till [MCP-specifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Medel. **Tid:** 45–90 minuter, exklusive installation, nedladdningar
och etablering av molnresurser.

## Lärandemål

- Skilj mellan agentvärden, MCP-klient, server och modellleverantörens API.
- Upptäck serverfunktioner utan den äldre initieringshandshake-proceduren.
- Navigera på en sida och extrahera synligt innehåll med en riktig headless-webbläsare.
- Konvertera typade MCP-verktygsscheman och resultat till meddelanden för modellleverantören.
- Begränsa behörigheter, kostnader och verktygsanropsloopar.

## Förkunskaper

Slutför [Lab 1](../lab1/README.md), och installera sedan CPython **3.13.17**.
Exemplet låser MCP SDK till **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
och valfria debugpy **1.8.22**. Installationskommandon, båda transporterna och testerna
finns i det [körbara exemplet](code/README.md).

## Så fungerar webbläsarverktyget

Den [webbläsarservern](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) använder Python SDK och kapslar in
Playwrights Chromium-API. Playwright styr en webbläsare från Python. Serverns
enda verktyg, `inspect_lesson_page`läser in en medföljande sida
via Playwrights begärandeavlyssning; alla andra webbläsarförfrågningar
avbryts. Inget konto, ingen skrapning av webbplatser, filuppladdning eller ändring av en riktig webbplats
behövs. Detta är en avsiktligt begränsad webbläsaradapter, inte en ersättning
för alla verktyg i det externa Playwright MCP-projektet.

## Kör och granska agenten

1. Följ [exempelkonfigurationen](code/README.md#install-and-run) och kör `agent.py`
   utan `--model`.
2. Leta upp `MCP 2026-07-28` och `"resultType": "complete"` i utdata.
   Det strukturerade resultatet har titeln `MCP browser lesson` och tre
   rubriker: `Browser automation with MCP`, `Discover`, och `Inspect`.
3. Jämför den returnerade texten med [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Ändra
   texten i din lokala kopia, kör om agenten och observera hur utdata ändras.
   Återställ den ursprungliga texten efteråt.

Öppna [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Anslutningen låser protokollet till
`mode="2026-07-28"` och skickar `client.session.send_discover("2026-07-28")`
uttryckligen, och validerar och använder sedan svaret. Ett cachat eller syntetiskt
upptäcktsresultat är inte tillräckliga bevis för ett serversvar.
SDK:t stämplar varje begäran med protokollversionen och klientfunktionerna;
det finns ingen initieringshandshake eller implicit protokollsession.

Modellintegrationen listar verktyg och skickar vart och ett `input_schema` till leverantören,
registrerar assistentens verktygsanrops-ID:n, anropar det valda verktyget och returnerar sedan det
fullständiga strukturerade resultatet i ett matchande verktygsmeddelande. Okända verktyg och
felaktiga argument ger uttryckliga fel. Åtta modellomgångar begränsar loopen.

## Anslut en modell eller visuell värd

Den [valfria modellsökvägen](code/README.md#optional-microsoft-foundry-inference)
använder Azure OpenAI i Microsoft Foundry Models `/openai/v1/` API. Ange ditt
eget distributionsnamn via `AZURE_OPENAI_DEPLOYMENT`. Körning med `--model`
innebär att du godkänner inferenskostnader; standardkörningen gör det inte.

Starta `browser_server.py http` för en visuell skrivbordsvärd och lägg till en anpassad
Streamable HTTP-server på `http://127.0.0.1:3001/mcp`. Använd
[Inspector 2.18.0](../inspector/README.md) eller en Toolkit-version som stöder
det aktuella protokollet. Välj inte alla verktyg från en extern katalog bara
för att få anslutningen att fungera. Verifiera upptäckten och aktivera endast det verktyg som behövs
för den här övningen.

Om värden fortfarande skickar `initialize`, bevisar det inte att den aktuella protokollvägen i den här laborationen används.
Använd den låsta Python-klienten i stället för att tyst nedgradera.
Fjärragenter som finns på Foundry kan inte komma åt den här loopback-slutpunkten.

## Testa och reflektera

Kör från modulens katalog [det fullständiga testkommandot](../README.md#install-and-test-the-complete-module).
Webbläsartestet kör riktig Chromium mot den medföljande testfilen; leverantörstesterna
använder det riktiga OpenAI SDK:t med typade HTTP-svar och riktig MCP-verktygsroutning.
Inga molnuppgifter används.

Förklara vilken gräns som hindrar sidinnehåll från att bli instruktioner,
varför verktyget saknar en godtycklig URL-parameter och hur
`resultType`/`structuredContent` fälten skiljer sig från leverantörens chattmeddelanden.

**Kontrollera:** Modellen tar emot sidtext som opålitliga verktygsdata, medan
servern begränsar navigeringen till den medföljande sidan. MCP-resultatet beskriver
verktygsanropet; leverantörens meddelanden innehåller konversationen och verktygssvaret. Enbart modellinstruktioner utgör ingen verkställighetsgräns.
Modellinstruktioner i sig utgör ingen verkställighetsgräns.

Om Chromium saknas kör du webbläsarens installationskommando i exempelmiljön igen.
Om du får anslutnings- eller leverantörsfel kan du läsa
[felsökningsguiden för exemplet](code/README.md#troubleshooting).

Du upptäckte en server och granskade en avgränsad sida. Gå tillbaka till
den [föregående lektionen: Lab 1](../lab1/README.md), eller fortsätt till
[Lab 3: Bygg och felsök en väderserver](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->