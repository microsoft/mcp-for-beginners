# Returnera multimodalt MCP-innehåll

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17** och `mcp` **2.3.0**, låst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · uppskattad tid 60–120 minuter**, exklusive konfiguration, nedladdningar,
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md),
och förbered sedan [den lokala testmiljön](../README.md#run-and-validate).
Multimodalt innehåll kombinerar format som text, bilder och ljud.
En MIME-typ identifierar ett innehållsformat, till exempel `image/png`.
Förfalskning av förfrågningar på serversidan (SSRF) gör att en server hämtar en oavsedd
nätverksdestination.
Pulskodmodulering (PCM) representerar ljud som en serie digitala samplingar.

## Lärandemål

- Skilja bild-/och ljudtransport från modellanalys eller generering.
- Returnera flera typade innehållsblock från ett och samma verktyg.
- Bevara MIME-typer och validera nyttolastens storlek och proveniens.
- Utforma ett tillgängligt textalternativ för utdata som inte är text.

## Kör exemplet

Verktyget `media_preview` i [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
returnerar ett faktiskt `CallToolResult` innehållsblock som innehåller text, en base64-kodad PNG och
en kort PCM-WAV. SDK:n serialiserar `mimeType` och det obligatoriska
`resultType: "complete"` fältet.

Mediet är uttryckligen **syntetiskt**: en bild på en pixel och 0,1 sekunders
tystnad. Det är inget påstående om bildförståelse, taligenkänning eller generering från en aktiv
leverantör. Den tillhörande texten beskriver exakt vad som returnerades.

Från `05-AdvancedTopics`, kör:

```powershell
python -m pytest tests\test_advanced.py -q
```

Den officiella SDK-klienten anropar verktyget; testet avkodar den returnerade bilden
och WAV-filen, kontrollerar PNG-signaturen och läser antalet ljudbildrutor. Om du vill utforska
servern interaktivt konfigurerar du din MCP-värd så att den startar
`samples\advanced_server.py` med samma Python-miljö.
godkända/underkända tester
nyttolaster, inte att en modell förstår dem. Om `mcp` inte kan importeras,
aktiverar du miljön i [modulens installationsanvisningar](../README.md#run-and-validate).

## Gränser mellan analys och generering

MCP-innehållsblock transporterar typade data. En leverantör måste fortfarande utföra bildanalys,
transkribering eller syntes. Använd en konfigurerad distribution som
stöder modaliteten och dess dokumenterade API. Utgå inte från att alla chatt- eller
Responses-modeller stöder ljud- eller bildgenerering.

Lektionen om [direkta leverantörer](../mcp-sampling/README.md) visar isolering av autentiseringsuppgifter
och injicering av leverantörer med ett testat verktyg för textgenerering. Tillämpa
dessa gränser när du lägger till en medieleverantör: testa den exakta begärandeformen,
modellens/driftsättningskapacitet, svarskonvertering och felhantering. Det lokala
exemplet testar inte bild- eller ljudanalys och generering i realtid; detta
kräver en konfigurerad leverantör.

## Säkerhet och användbarhet

Tillåt endast MIME-typer på en godkännandelista och avkoda/validera nyttolaster före bearbetning.
Sätt gränser för kodad storlek, avkodade dimensioner, ljudlängd och leverantörskostnad.
Läs inte in godtyckliga sökvägar och följ inte medie-URL:er som tillhandahålls av modellen utan
auktorisering och SSRF-skydd. Skanna eller isolera obetrodda kodekar enligt
kraven för din distribution.

Behandla inbäddad text och transkriberat tal som obetrodd indata. De kan innehålla
instruktioner, men dessa instruktioner åsidosätter inte programmets policy.
Håll känsliga medier utanför loggarna och inhämta samtycke innan du skickar dem till en
extern leverantör. Returnera ett meningsfullt textalternativ och bevara källans
attribuering och tidsstämplar där det är tillämpligt.

## Övning

Ersätt den syntetiska bilden med en lokal fixtur på godkännandelistan. Lägg till en storleksbegränsning och tester för en ogiltig nyttolast och MIME-typ. Utforma sedan ett
verktyg för transkribering med leverantörsstöd och uttryckliga krav på datalagring och godkännande; märk det inte som verifierat
förrän du har testat det aktiva API:et.
krav; märk det inte som verifierat förrän du har testat det aktiva API:et.

## Kontroll och sammanfattning

Betyder det att en modell har tolkat bilden om den tar emot ett PNG-innehållsblock? Nej.
MCP transporterar det typade innehållet; en separat modell eller leverantör utför
analysen. Fixturen innehåller en syntetisk pixel, tystnad och ett textalternativ
som beskriver dem.

## Nästa steg

**Föregående:** [integrering](../mcp-integration/README.md) ·
**Nästa:** [uttrycklig kontext](../mcp-root-contexts/README.md).
Läs om auktorisering genom att gå tillbaka till [OAuth-lektionen i steg 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->