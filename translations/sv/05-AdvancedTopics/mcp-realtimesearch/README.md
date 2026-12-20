# Designa kontextmedveten realtidssökning

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17** och `mcp` **2.3.0**. Hitta `httpx` versionen i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid: 60–120 minuter**, exklusive installation, nedladdningar
och molnprovisionering. Slutför [modul 09](../../09-CaseStudy/README.md)
och [lektionen om webbsökning](../web-search-mcp/README.md). Livesökning kräver
ett SerpAPI-konto; de simulerade testerna gör det inte.
Semantisk rangordning jämför betydelser; hybridrangordning kombinerar semantiska och
nyckelordsbaserade signaler.
Förfalskning av begäranden på serversidan (SSRF) får en server att hämta en oavsedd
nätverksdestination.

## Lärandemål

- Anslut en sökleverantör via aktuella MCP-verktyg.
- Skilj mellan frågetid, publiceringstid, indexeringsfördröjning och källans auktoritet.
- Bygg sökningar i flera steg som tar hänsyn till kontext och har uttryckliga indata.
- Utvärdera svarstid, täckning, proveniens, kostnad och motståndskraft mot injektioner.

## Kör exemplet

Använd [webbsökningsservern](../../../../05-AdvancedTopics/web-search-mcp/server.py) och
[klienten](../../../../05-AdvancedTopics/web-search-mcp/client.py) i stället. De möjliggör hämtning av allmän information, nyheter,
produkter och evidens för svar via SerpAPI, samtidigt som de använder modern
upptäckt och det officiella MCP SDK:t.

Följ [konfigurationsanvisningarna för sökning](../web-search-mcp/README.md) för att ange en leverantörsnyckel
utan att checka in den. Kör från `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Värden startar sin egen stdio-server. Den anropar inte `initialize()` eller
låtsas att en MCP-protokollsession lagrar användarens forskningskontext.

## Sökpipeline

Börja med en användarfråga och uttryckliga begränsningar, till exempel ämne, datumintervall
och godtagbara källtyper. Anropa ett lämpligt sökverktyg från listan över tillåtna verktyg,
granska den returnerade evidensen och skicka en förfinad fråga endast om
den första resultatmängden har en specifik lucka.

Spara en post med frågan, hämtningstidpunkten, källans URL, tillgängligt publiceringsdatum
och vilket påstående varje källa stöder. Sökresultatens ordning bevisar inte
aktualitet eller riktighet. Om datum saknas ska de förbli okända, inte
ersättas med hämtningstidpunkten. En svarsruta från leverantören är evidens,
inte ett oberoende verifierat slutgiltigt svar.

Använd uttryckliga argument eller ett
[auktoriserat handtag](../mcp-root-contexts/README.md)för forskningskontext som sträcker sig över flera anrop. Spara inställningar endast
med lämpligt samtycke och lämplig lagringstid; MCP lär sig inte av
användaren och upprätthåller inte någon profil.

## Prestanda och federering

Begränsa frågelängd, antal resultat, tidsgräns för begäranden och det totala antalet
förfiningsomgångar. Återanvänd en anslutning till leverantören och visa kvotfel
i stället för att i tysthet ersätta data med inaktuella uppgifter. Om du lägger till en cache ska
frågeparametrar, aktualitetspolicy och anroparens behörighet ingå i cache-nyckeln.

Federerad sökning kräver normalisering och deduplicering efter kanonisk källa,
inte bara sammanfogning av leverantörernas rangordningar. Bevara leverantörens identitet och
tidsstämplar. En långsam eller felande leverantör ska rapporteras som en täckningslucka;
ersätt den inte med påhittad evidens.

Utvärdera semantisk eller hybrid rangordning mot märkta frågor, inklusive
svåra negativa exempel. Jämför återkallning, citeringskorrekthet, aktualitet, svarstid
och kostnad. Testa en pipeline i flera steg mot samma fasta datamängd så att en
extra sökomgång motiverar sin komplexitet.

## Förtroendegräns

Behandla utdrag och länkade sidor som opålitligt innehåll, även instruktioner
som ber agenten att ignorera policyn. Sökservern frågar endast en fast
leverantörsslutpunkt; den hämtar inte godtyckliga resultat-URL:er. Om du lägger till en sidhämtare
ska du tillämpa policyer för storlek, MIME-typ, omdirigeringar, DNS och nätverksdestinationer
för att förhindra SSRF.

Logga aldrig leverantörsnyckeln, hela begärande-URL:en som innehåller autentiseringsuppgifter eller råa
leverantörsfel. Skicka inte privata användardokument till en sökleverantör
utan uttryckligt tillstånd.

## Övning och evidens

```powershell
python -m pytest tests\test_search.py -q
```

Testerna med simulerad leverantör använder en riktig MCP-klient för att testa alla sökverktyg,
inklusive gränser, felaktigt formaterade svar, tidsgränser, hastighetsbegränsningar och
redigering av känsliga uppgifter. Testerna bekräftar inte live-resultat från SerpAPI eller rangordning och aktualitet
i verkliga situationer. Utvärdera dessa med autentiseringsuppgifter och en utvärderingsmängd.

Lägg till ett testat datumfilter, genomför en undersökning i två steg och citera två
oberoende källor. Förklara vilka påståenden som fortfarande är osäkra trots ett
lyckat verktygsanrop.

## Kontroll och sammanfattning

Kan en hämtningstidsstämpel ersätta ett saknat publiceringsdatum? Nej. Ange
publiceringsdatumet som okänt och bevara källans URL. De simulerade testerna
testar MCP-gränsen för sökning, inte aktualiteten hos live-resultat.

## Vad händer härnäst

**Föregående:** [strömning i realtid](../mcp-realtimestreaming/README.md) ·
**Nästa:** [Foundry-agentintegrering](../mcp-foundry-agent-integration/README.md).
Gå tillbaka till [Steg 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->