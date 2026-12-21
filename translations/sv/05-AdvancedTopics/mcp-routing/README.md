# Dirigera begäranden till MCP-verktyg

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Använd Python **3.13.17** och `mcp` **2.3.0** från modulens
[krav](../../../../05-AdvancedTopics/requirements.txt).

**Steg 5 · Avancerad · Beräknad tid 60–120 minuter**, exklusive installation, nedladdningar,
och molnprovisionering. Slutför [Modul 09](../../09-CaseStudy/README.md)
och förbered [den lokala testmiljön](../README.md#run-and-validate).
Routning väljer destinationen som hanterar en begäran.
Baktryck bromsar eller avvisar nytt arbete när en tjänst når sin kapacitet.
En idempotent operation kan upprepas utan att orsaka ytterligare effekt.

## Lärandemål

- Implementera innehållsbaserad routning till kända tjänster.
- Skilj applikationsroutning från HTTP-metod/namnroutning.
- Planera lastbalansering med tidsgränser, hälsokontroller och baktryck.
- Tillämpa auktorisering innan du väljer en backend.

## Kör exemplet

Den [avancerade servern](../../../../05-AdvancedTopics/samples/advanced_server.py) exponerar
`route_query` verktyget via det officiella MCP SDK:t. Dess enum för ämne väljer
en av två kända backendtjänster, `weather` eller `security`, och returnerar både text och
en källidentifierare. Destinationer som inte stöds misslyckas vid schemavalideringen.

Från `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klienten skriver ut protokollets upptäckt och fixture-dokumenten; den
anropar `route_query`. Testet anropar verktyget med `security` och kontrollerar att
resultatets `source` är `security`; det kontrollerar också att en godtycklig URL är
avvisad. Förvänta dig pytest-sammanfattningen över godkända/och underkända tester. Om `mcp` inte kan importeras,
aktivera miljön i [modulens installationsanvisningar](../README.md#run-and-validate).

Den [Foundry-bryggan](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
visar en modell som väljer det här verktyget, med en uttrycklig tillåtelselista och godkännande
innan värden utför anropet. Modellen kan inte ange en godtycklig
destinations-URL eller ändra vilka verktyg som är tillåtna.

## Routningslager

| Lager | Ansvar |
| --- | --- |
| MCP HTTP-transport | Matcha `Mcp-Method`/`Mcp-Name` till operationen |
| Applikationspolicy | Kontrollera identitet, behörigheter, indata och destinationer |
| Innehållsrouter | Välj en behörig backend för det begärda ämnet |
| Lastbalanserare | Välj en felfri replika inom den auktoriserade backendtjänsten |
| Leverantörsklient | Begränsa begäranden; använd tjänstespecifika autentiseringsuppgifter |

Routningsheaders är inte identitetsintyg. Använd inte modellgenererade headers
för att kringgå policy. Ett ämne eller dokumentnamn väljer kontext, inte behörigheter.

## Skala beslutet på ett säkert sätt

Använd uttryckliga routningsregler innan du introducerar en modellbaserad klassificerare.
Mät klassificerarens fel, latens och kostnad mot märkta frågor. Om en
klassificerare inte kan välja med säkerhet, returnera en uttrycklig begäran som inte stöds
eller be om förtydligande via en
[begäran med flera tur- och returresor (MRTR)](../mcp-protocol-features/README.md). I en
MRTR ber servern om indata och klienten försöker igen med svaret.
Skicka inte i tysthet känsliga data till en annan leverantör.

Inom en auktoriserad backend använder du uppmätt ködjup, latens och hälsa
för balansering. Begränsa samtidighet och återförsök; ett verktygsanrop med externa
sidoeffekter kräver idempotens före redundansväxling. Kretsbrytare måste rapportera
den otillgängliga tjänsten, inte returnera påhittade resultat.

MCP tillhandahåller inte längre en protokollsession för affinitet. Placera nödvändigt
tillstånd mellan anrop i en auktoriserad delad backend och skicka ett
[serverutfärdat handtag](../mcp-root-contexts/README.md). Upptäckts- och verktygs
kataloger får inte variera beroende på en anslutning.

## Övning

Lägg till ett tredje ämne på tillåtelselistan och testa sedan dess rutt och avvisning av en
godtycklig URL. Utforma en backend med två repliker och ange dess tidsgräns,
samtidighetsgräns, hälsopolicy och regler för återförsök. Det lokala exemplet
mäter inte belastning och testar inte distribuerad redundansväxling; testa detta mot din
driftsättning innan du förlitar dig på det.

## Kontroll och sammanfattning

Kan en modell välja en godtycklig backend-URL i det här exemplet? Nej. Verktyget
accepterar bara `weather` och `security` ämnen. Routning väljer en
destination efter policykontroller; själva routningsvalet är inte auktorisering.

## Nästa

**Föregående:** [uttrycklig kontext](../mcp-root-contexts/README.md) ·
**Nästa:** [anropa en modell direkt](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->