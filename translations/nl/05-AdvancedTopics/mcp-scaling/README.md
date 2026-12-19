# Een staatloze MCP-toepassing schalen

Deze les is gebaseerd op [de MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uitvoerbare voorbeelden gebruiken Python **3.13.17**, `mcp` **2.3.0**, en de
[vastgezette afhankelijkheden](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Gevorderd · Geschatte duur: 60–120 minuten**, exclusief installatie, downloads,
en cloudprovisioning. Voltooi [Module 09](../../09-CaseStudy/README.md)
en maak de [lokale testomgeving gereed](../README.md#run-and-validate).
Schalen vergroot de capaciteit door resources of service-exemplaren toe te voegen (replica's).
Bijvoorbeeld: p95-latentie is de responstijd waarbinnen 95% van de
gemeten verzoeken is afgehandeld.
Time to live (TTL) is de periode waarin een resultaat uit de cache opnieuw kan worden gebruikt.
Een idempotente bewerking kan worden herhaald zonder een extra effect te veroorzaken.
Serververzonden gebeurtenissen (SSE) dragen servergebeurtenissen over HTTP. JSON-RPC is het
berichtformaat voor verzoeken en antwoorden.

## Leerdoelen

- Schaal replica's zonder afhankelijk te zijn van de MCP-verbindingsstatus.
- Beperk CPU-, I/O-gebruik, gelijktijdigheid en kosten bij providers.
- Gebruik cachehints zonder autorisatiegrenzen te overschrijden.
- Ontwerp foutafhandeling en meet doorvoer en staartlatentie.

## Begin met het daadwerkelijke protocol

Gebruik [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Deze biedt een rekenkundige
tool, gebruikt Streamable HTTP en
bindt uitsluitend aan loopback, met controles voor Host en Origin.

Voer uit vanuit `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

De server luistert op `http://127.0.0.1:8000` en blijft actief totdat je
op Ctrl+C drukt. Alleen een actief proces bewijst niet dat er sprake is van schaling. Als de
poort al in gebruik is, stop dan de andere lokale service of kies een vrije poort in
een kopie van het voorbeeld voordat je het opnieuw probeert.

Dit is een fixture met openbare gegevens voor **lokaal gebruik**, geen geauthenticeerde implementatie.
Begin voor beschermde workloads met het
[OAuth-voorbeeld](../mcp-oauth2-demo/README.md) en de
[beveiligingsvereisten](../mcp-security/README.md) voordat je een service openbaar maakt.

## Horizontaal en verticaal schalen

Elk huidig verzoek bevat de protocolversie en clientmogelijkheden;
er is geen initialisatiehandshake of `Mcp-Session-Id`. Staatloze
replica's kunnen onafhankelijke verzoeken afhandelen. Discovery leidt niet tot het aanmaken van plaksessies
en cataloguslijsten verschillen niet per verbinding.

Bewaar de applicatiestatus in een geautoriseerde gedeelde service, waarnaar wordt verwezen met
expliciete, door de server aangemaakte handles. De
[contextfixture](../../../../05-AdvancedTopics/samples/advanced_server.py) bewaart de
kortlevende handles bewust in één proces: dit demonstreert eigenaarschap en verloop,
**niet** een gedistribueerde opslag. Als je deze achter een load balancer plaatst zonder
die opslag te vervangen, zijn de handles niet beschikbaar op andere replica's.

Voor verticale schaling hergebruik je providerverbindingen en maak je I/O-annulering mogelijk,
voorkom je blokkering van de eventloop en begrens je het werk per aanroep. De zoekserver
hergebruikt één HTTP-client; die `stream_observations` accepteert slechts 1–10 records.
Gebruik een begrensde workerpool voor CPU-intensief werk in plaats van onbeperkt
taken aan te maken.

## Caching

Discovery, lijsten en resourcelezingen bevatten `ttlMs` en `cacheScope`.
Houd rekening met een TTL van nul en het onderscheid tussen openbare en privé-cachegegevens.
Cachesleutels voor beschermde inhoud moeten de autorisatiecontext en
relevante parameters bevatten; alleen een gedeelde URI volstaat niet.

Geef tools in een vaste volgorde terug en maak de cache op een doordachte manier ongeldig.
Cache een time-out bij een upstreamservice of een autorisatiefout nooit als een leeg
succesvol resultaat. Houd rekening met de actualiteitseisen en licentiebeperkingen van providers.

## Betrouwbaarheid en waarneembaarheid

Stel deadlines voor de volledige aanvraag en time-outs per provider in. Begrens het aantal retries, voeg waar nodig jitter toe
en vereis applicatie-idempotentie voor opnieuw uitgevoerde neveneffecten.
Een verbroken verbinding bewijst niet dat een bewerking niet is uitgevoerd.
SSE-gebeurtenis-ID's en `Last-Event-ID` opnieuw afleveren maken geen deel uit van het huidige
transport; dien een passend verzoek opnieuw in met een nieuwe JSON-RPC-ID.

Meet het aantal verzoeken, de foutfrequentie, de wachtrijdiepte, het resourcegebruik en de p50-/p95-/p99-
latentie. Neem tokens en privé-toolgegevens niet op in telemetrie. Maak onderscheid tussen
afwijzingen bij toelating, fouten bij providers en protocolfouten.

## Testen en bewijsmateriaal

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Dit zijn functionele controles, geen capaciteitstest. Ontwerp een belastingstest
met een vaste werklast, een limiet voor gelijktijdigheid, een doellatentie en een foutbudget.
Voer de test uit met twee beschermde replica's en een gedeelde contextopslag. De lokale
controles bewijzen geen gedistribueerde belasting, automatisch schalen of failover in de cloud; daarvoor
zijn een ingerichte implementatie en metingen nodig.

## Controleren en samenvatten

Kunnen twee replica's de context-handles van deze fixture veilig delen zoals die is geschreven? Nee.
De handles worden in één proces bewaard. Voor een implementatie met meerdere replica's is een
geautoriseerde gedeelde opslag nodig, met controles bij elk gebruik en gemeten capaciteit, in plaats van
aan te nemen dat functionele tests een doorvoersnelheid garanderen.

## Wat nu

**Vorige:** [rechtstreeks een model aanroepen](../mcp-sampling/README.md) ·
**Volgende:** [beveiliging](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->