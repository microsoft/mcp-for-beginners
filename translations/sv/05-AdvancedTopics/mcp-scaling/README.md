# Skala ett tillståndslöst MCP-program

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Körbara exempel använder Python **3.13.17**, `mcp` **2.3.0**, och modulens
[låsta beroenden](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
Skalning ökar kapaciteten genom att lägga till resurser eller kopior av tjänsten (repliker).
Till exempel är p95-latens den svarstid som 95 % av de
uppmätta förfrågningarna slutfördes inom eller under.
Time to live (TTL) är det tidsintervall under vilket ett cachelagrat resultat kan återanvändas.
En idempotent åtgärd kan upprepas utan att orsaka någon ytterligare effekt.
Server-sent events (SSE) överför serverhändelser via HTTP. JSON-RPC är det
meddelandeformat som används för förfrågningar och svar.

## Lärandemål

- Skala repliker utan att förlita dig på MCP-anslutningstillstånd.
- Begränsa CPU, I/O, samtidighet och leverantörskostnader.
- Använd cacheledtrådar utan att överskrida auktoriseringsgränser.
- Utforma felhantering och mät genomströmning och svanslatens.

## Börja med det faktiska protokollet

Använd [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Den exponerar ett aritmetik
verktyg, använder Streamable HTTP och
binder endast till loopback med kontroller av Host och Origin.

Från `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Servern lyssnar på `http://127.0.0.1:8000` och fortsätter att köras tills du
trycker på Ctrl+C. Att en process körs visar inte i sig att skalning fungerar. Om
porten redan används stoppar du den andra lokala tjänsten eller väljer en ledig port i
en kopia av exemplet innan du försöker igen.

Det här är en lokal **testfixtur med offentliga data**, inte en autentiserad driftsättning.
För skyddade arbetsbelastningar börjar du med
[OAuth-exemplet](../mcp-oauth2-demo/README.md) och
[säkerhetskraven](../mcp-security/README.md) innan du exponerar en tjänst.

## Horisontell och vertikal skalning

Varje aktuell förfrågan innehåller protokollversion och klientfunktioner;
det finns ingen initieringshandskakning eller `Mcp-Session-Id`. Tillståndslösa
repliker kan hantera oberoende förfrågningar. Upptäckt skapar inte en klibbig session,
och kataloglistor varierar inte mellan anslutningar.

Lagra applikationstillstånd i en auktoriserad delad tjänst, som refereras med
uttryckliga handtag skapade av servern. Testfixturen för
[kontext](../../../../05-AdvancedTopics/samples/advanced_server.py) lagrar medvetet sina
kortlivade handtag i en enda process: den demonstrerar ägarskap och utgångstid,
**inte** en distribuerad lagring. Om du flyttar den bakom en lastbalanserare utan att
ersätta lagringen blir handtagen otillgängliga på andra repliker.

För vertikal skalning återanvänder du leverantörsanslutningar, gör I/O med stöd för avbrytning,
undviker att blockera händelseslingan och begränsar arbete per anrop. Sökservern
återanvänder en HTTP-klient; `stream_observations` accepterar endast 1–10 poster.
Använd en begränsad arbetarpool för CPU-intensivt arbete i stället för att skapa obegränsat många
uppgifter.

## Cachelagring

Upptäckt, listor och resursläsningar innehåller `ttlMs` och `cacheScope`.
Respektera TTL-värdet noll och skillnaden mellan offentliga och privata cachedata.
Cache-nycklar för skyddat innehåll måste innehålla auktoriseringskontexten och
relevanta parametrar; en delad URI räcker inte.

Returnera verktyg i en stabil ordning och ogiltigförklara cachelagrade data medvetet.
Cachelagra aldrig en timeout från en uppströmstjänst eller ett auktoriseringsfel som ett tomt
resultat utan fel. Respektera leverantörens aktualitetskrav och licensvillkor.

## Tillförlitlighet och observerbarhet

Ange tidsgränser från början till slut och per leverantör. Begränsa antal återförsök, lägg till jitter
när det är lämpligt och kräv idempotens i applikationen för återförsökta sidoeffekter. Ett
frånkopplat svar bevisar inte att en åtgärd inte kördes.
SSE-händelse-ID:n och `Last-Event-ID` vidareleverans ingår inte i den aktuella
transporten; skicka en lämplig förfrågan på nytt med ett nytt JSON-RPC-ID.

Mät förfrågningsfrekvens, felfrekvens, ködjup, resursanvändning och p50-/p95-/p99-
latens. Håll token och privata verktygsdata borta från telemetrin. Skilj mellan
avvisningar vid insläpp, leverantörsfel och protokollfel.

## Testning och belägg

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Det här är funktionstester, inte ett kapacitetstest. Utforma ett belastningstest
med en fast arbetsbelastning, en gräns för samtidighet, en mållatens och en felbudget.
Kör det mot två skyddade repliker och en delad kontextlagring. De lokala
kontrollerna fastställer inte distribuerad belastning, automatisk skalning eller molnbaserad redundans; detta
kräver en provisionerad driftsättning och mätningar.

## Kontroll och sammanfattning

Kan två repliker säkert dela den här testfixturens kontexthandtag som den är skriven? Nej.
Handtagen finns i en enda process. En driftsättning med flera repliker behöver en
auktoriserad delad lagring, kontroller vid varje användning och uppmätt kapacitet i stället för
att anta att funktionstester fastställer ett genomströmningsmål.

## Nästa steg

**Föregående:** [anropa en modell direkt](../mcp-sampling/README.md) ·
**Nästa:** [säkerhet](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->