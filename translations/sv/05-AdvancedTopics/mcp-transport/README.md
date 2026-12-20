# Anpassa en transport utan att ändra MCP

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17** och den officiella `mcp` SDK:n **2.3.0**, som är låst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · uppskattad tid: 60–120 minuter**, exklusive installation, nedladdningar,
och molnprovisionering. Slutför [modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
En transport överför MCP-meddelanden mellan en klient och en server.
Ett felaktigt meddelande misslyckas upprepade gånger vid bearbetning och kräver en genomtänkt
hanteringspolicy i stället för en oändlig serie återförsök.
En idempotent åtgärd kan upprepas utan att orsaka ytterligare effekt.
Server-Sent Events (SSE) är ett sätt för en server att skicka händelser via HTTP.
JSON-RPC är meddelandeformatet som används för begäranden och svar.
En begäran med flera tur- och retursvar (MRTR) gör det möjligt för en server att begära indata innan klienten
försöker utföra åtgärden igen med ett svar.

## Lärandemål

- Skilj mellan JSON-RPC:s/MCP-semantik och en transports leveransmekanism.
- Implementera begränsade köer, svarskorrelation och upprensning vid avbrytning.
- Bevara metadata per begäran och det befintliga upptäcktsbeteendet.
- Utvärdera Event Grid/och Event Hubs-lösningar utan att hitta på SDK-gränssnitt.
- Föredra standardtransporter när en kompatibel klient behöver ansluta.

## Kör exemplet

Kötransporten [kötransporten](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrerar
adaptergränsen. Den använder offentliga lågnivå- `Server` återanrop,
officiella SDK-minnesströmmar och `ClientSession`.

Från `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Köexemplet listar ett `echo` verktyg och skriver ut `Bounded queue transport`.
Testerna rapporterar antalet godkända/misslyckade tester. Om `mcp` inte kan importeras, aktivera
miljön från [modulens installationsanvisningar](../README.md#run-and-validate).

Två begränsade köer med ett meddelande vardera överför `SessionMessage` objekt mellan
klienten och servern. SDK:n hanterar begärande-ID:n, upptäckt, versionsmetadata,
scheman och svarskuvert. Adaptern startar servern i en uppgiftsgrupp
och avbryter/och ansluter den när anslutningen stängs. Validering av nyttolasten
begränsar ekots indata till 1 000 tecken.

Det här är en **undervisningstransport i processen,**, inte ett trådformat för en meddelandekömäklare,
en beständig kö eller en distribuerad auktoriseringsmekanism. Den gör inte anspråk på stöd för
anslutning till Event Grid, Event Hubs, Kafka eller Pulsar. En riktig nätverksadapter
måste serialisera och validera ramar samt autentisera sina motparter oberoende av varandra.

## Bevara det befintliga kontraktet

Varje begäran är fristående; upptäckt skapar inte en session.
Använd `server/discover`, version och klientfunktioner per begäran samt
`resultType` för resultat. Stabil listning omfattar aktuella cacheledtrådar. Håll
transportens meddelandeidentitet åtskild från JSON-RPC-begärandans ID.

Leverera förlopps- och diagnostikaviseringar som är knutna till en begäran tillsammans med
den initierande åtgärden. Returnera MRTR `input_required` resultat och behandla
klientens nya försök i stället för att göra oombedda omvända RPC-anrop. Validera eventuellt
fortsättningstillstånd och härled inte auktorisering från en köpartition.

En beständig meddelandekömäklares leverans minst en gång gör inte ett verktyg med sidoeffekter
exakt-en-gång. Definiera idempotens i applikationen, dubblettfiltrering, begränsad
lagringstid, tidsfrister, avbrytning och hantering av felaktiga meddelanden. Återleverans
efter ett osäkert utfall får inte leda till att en avgiftsbelagd åtgärd körs två gånger utan förvarning.

## Standardalternativ via HTTP

HTTP-exemplet [HTTP-exemplet](../../../../05-AdvancedTopics/samples/http_server.py) använder den officiella Streamable HTTP-
transporten och loopback-kontroller av Host-/och Origin-rubriker. Kör det från modulens katalog:

```powershell
python samples\http_server.py
```

Aktuella POST-begäranden innehåller `Mcp-Method` och `Mcp-Name` där så krävs.
`MCP-Protocol-Version` och metadata i meddelandekroppen måste stämma överens. GET-strömmar, SSE-händelse-
ID:n, `Last-Event-ID` återleverans och protokollsessionsrubriker ingår inte i
den aktuella transporten. Långlivade ändringsaviseringar använder en uttryckligen aktiverad
`subscriptions/listen` POST-ström.

Den lokala aritmetikservern saknar avsiktligt autentisering och innehåller inga
skyddade data. Använd [OAuth-exemplet](../mcp-oauth2-demo/README.md) innan du
utformar en skyddad fjärrinstallation.

## Designövning för Event Grid och Event Hubs

Behåll en standardiserad MCP-slutpunkt i kanten och använd meddelandekön bakom ett verktyg,
såvida inte både klienten och servern avsiktligt implementerar samma anpassade
transport. Det bevarar klientkompatibiliteten och isolerar meddelandeköns
leveranssemantik från protokollbeteendet.

För Event Grid bör du avgöra hur en webhook bekräftar mottagandet separat från
slutförandet av ett verktyg, hur dubbletthändelser upptäcks och var ett svar kan
hämtas. För Event Hubs bör du definiera partitionsnycklar, kontrollpunkter för konsumenter,
ordning och lagringstid. I båda lösningarna ska du använda hanterade autentiseringsuppgifter, minsta möjliga
behörighet, kryptering, säker telemetri och auktorisering per åtgärd.

Testa leverans i fel ordning, dubblettleverans, för stora meddelanden,
avbrytning, utgångna begäranden och förlorade svar. Mät latens och ködjup
under en begränsad arbetsbelastning. Köexemplets tester verifierar inte aktiv
leverans via Azure-meddelandekömäklare, driftsättning eller prestanda; det kräver provisionerade
resurser och separata tester.

## Kontrollera och sammanfatta

Erbjuder köexemplet i processen beständig leverans? Nej. Dess begränsade
köer demonstrerar meddelandeutbyte och upprensning i en enda process. En distribuerad
adapter behöver autentisering, leverans och återuppspelningsbeteende som verifierats oberoende,
samtidigt som MCP-kontraktet för begäranden och svar bevaras.

## Referenser

- [Transportkrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Nästa steg

**Föregående:** [kontextutformning](../mcp-contextengineering/README.md) ·
**Nästa:** [protokollfunktioner](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->