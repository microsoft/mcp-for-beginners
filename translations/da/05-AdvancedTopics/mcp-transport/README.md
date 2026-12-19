# Tilpas en transport uden at ændre MCP

Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17** og den officielle `mcp` SDK **2.3.0**, fastlåst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloudressourcer. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og klargør det [lokale testmiljø](../README.md#run-and-validate).
En transport fører MCP-meddelelser mellem en klient og en server.
En giftig meddelelse fejler gentagne gange under behandling og kræver en bevidst
håndteringspolitik i stedet for en uendelig genforsøgsløkke.
En idempotent handling kan gentages uden at medføre en yderligere effekt.
Server-Sent Events (SSE) er en måde, hvorpå en server kan sende hændelser over HTTP.
JSON-RPC er det meddelelsesformat, der bruges til anmodninger og svar.
En anmodning med flere rundrejser (MRTR) lader en server bede om input, før klienten
forsøger handlingen igen med et svar.

## Læringsmål

- Adskil JSON-RPC/MCP-semantik fra en transports leveringsmekanisme.
- Implementer begrænsede køer, korrelation af svar og oprydning efter annullering.
- Bevar metadata pr. anmodning og den aktuelle funktionsmåde for discovery.
- Evaluer Event Grid-/og Event Hubs-design uden at opfinde SDK-grænseflader.
- Foretræk standardtransporter, når en interoperabel klient skal oprette forbindelse.

## Kør eksemplet

Den [køtransport](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrerer
adaptergrænsen. Den bruger offentlige lavniveau- `Server` tilbagekald,
officielle SDK-hukommelsesstrømme og `ClientSession`.

Fra `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Køeksemplet viser et `echo` værktøj og udskriver `Bounded queue transport`.
Testene viser en oversigt over/beståede og fejlede tests. Hvis `mcp` ikke kan importeres, skal du aktivere
miljøet fra modulets [opsætning](../README.md#run-and-validate).

To begrænsede køer med én meddelelse hver overfører `SessionMessage` objekter mellem
klienten og serveren. SDK'et håndterer anmodnings-id'er, discovery, versionsmetadata,
skemaer og svarindpakninger. Adapteren starter serveren i en opgavegruppe
og annullerer/og afventer den, når forbindelsen lukkes. Validering af nyttelasten
begrænser ekko-inputtet til 1.000 tegn.

Dette er en **undervisningstransport i én proces**, ikke et wire-format for en broker,
en varig kø eller en distribueret autorisationsmekanisme. Den hævder ikke at
have forbindelse til Event Grid, Event Hubs, Kafka eller Pulsar. En reel netværksadapter
skal serialisere og validere rammer og godkende sine modparter uafhængigt.

## Bevar den nuværende kontrakt

Hver anmodning er selvstændig; discovery opretter ikke en session.
Brug `server/discover`, version og klientfunktioner pr. anmodning samt
`resultType` for resultater. Stabile lister omfatter aktuelle cachetip. Hold
transportens meddelelsesidentitet adskilt fra JSON-RPC-anmodnings-id'et.

Lever status- og diagnosticeringsmeddelelser, der er knyttet til anmodningen, sammen med den
oprindelige handling. Returner MRTR- `input_required` resultater, og behandl
klientens genforsøg i stedet for at foretage uopfordrede omvendte RPC-kald. Valider enhver
fortsættelsestilstand, og udled ikke autorisation fra en køpartition.

En brokers levering mindst én gang betyder ikke, at et værktøj med sideeffekter
udføres præcis én gang. Definer applikations-idempotens, undertrykkelse af dubletter, begrænset
opbevaringsperiode, frister, annullering og håndtering af giftige meddelelser. Genlevering
efter et usikkert udfald må ikke ubemærket udføre en betalt handling to gange.

## Standardalternativ med HTTP

Det [HTTP-eksempel](../../../../05-AdvancedTopics/samples/http_server.py) bruger den officielle Streamable HTTP-
transport og loopback-Host-/Origin-kontroller. Kør det fra modulmappen:

```powershell
python samples\http_server.py
```

Aktuelle POST-anmodninger indeholder `Mcp-Method` og `Mcp-Name` hvor det kræves.
`MCP-Protocol-Version` og metadata for meddelelsens brødtekst skal stemme overens. GET-strømme, SSE-hændelses-
id'er, `Last-Event-ID` genlevering og protokolheaders for sessioner er ikke en del af
den aktuelle transport. Langvarige ændringsmeddelelser bruger en tilvalgt
`subscriptions/listen` POST-strøm.

Den lokale regneserver er bevidst uden godkendelse og indeholder ingen
beskyttede data. Brug [OAuth-eksemplet](../mcp-oauth2-demo/README.md) før du
designer en beskyttet fjerndeployment.

## Designøvelse med Event Grid og Event Hubs

Behold et standard-MCP-slutpunkt ved kanten, og brug brokeren bag et værktøj,
medmindre både klienten og serveren bevidst implementerer den samme brugerdefinerede
transport. Det bevarer klientinteroperabiliteten og adskiller brokerens
leveringssemantik fra protokoladfærden.

For Event Grid skal du beslutte, hvordan en webhook kvitterer for modtagelse adskilt fra
værktøjets færdiggørelse, hvordan dublerede hændelser opdages, og hvor et svar kan
hentes. For Event Hubs skal du definere partitionsnøgler, forbrugercheckpoint,
rækkefølge og opbevaringsperiode. I begge design skal du bruge administrerede legitimationsoplysninger, mindst mulige
rettigheder, kryptering, sikker telemetri og autorisation pr. handling.

Test levering i forkert rækkefølge, dubletlevering, for store meddelelser,
annullering, udløbne anmodninger og mistede svar. Mål latenstid og kødybde
under en begrænset arbejdsbelastning. Køeksemplets test fastslår ikke live-
levering via Azure-broker, deployment eller ydeevne; det kræver klargjorte
ressourcer og separate test.

## Kontrol og opsummering

Sikrer køeksemplet i én proces varig levering? Nej. Dets begrænsede
køer demonstrerer udveksling af meddelelser og oprydning i én proces. En distribueret
adapter kræver uafhængigt verificeret godkendelse, levering og afspilnings-
adfærd, samtidig med at MCP-kontrakten for anmodninger og svar bevares.

## Referencer

- [Transportkrav](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Hvad er det næste?

**Forrige:** [kontekstudvikling](../mcp-contextengineering/README.md) ·
**Næste:** [protokolfunktioner](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->