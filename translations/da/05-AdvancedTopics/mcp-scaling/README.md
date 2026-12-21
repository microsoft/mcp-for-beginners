# Skalér en tilstandsløs MCP-applikation

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Kørbare eksempler bruger Python **3.13.17**, `mcp` **2.3.0**, og modulets
[fastlåste afhængigheder](../../../../05-AdvancedTopics/requirements.txt).

**Trin 5 · Avanceret · Anslået 60–120 minutter**, eksklusive opsætning, downloads,
og klargøring af cloud. Gennemfør [Modul 09](../../09-CaseStudy/README.md)
og forbered [det lokale testmiljø](../README.md#run-and-validate).
Skalering øger kapaciteten ved at tilføje ressourcer eller kopier af tjenesten (replikaer).
For eksempel er p95-latens svartiden, som 95 % af de
målte anmodninger blev færdigbehandlet inden for.
Levetid (TTL) er det tidsrum, hvor et cachelagret resultat kan genbruges.
En idempotent handling kan gentages uden at medføre en yderligere effekt.
Server-sendte hændelser (SSE) transporterer serverhændelser via HTTP. JSON-RPC er det
meddelelsesformat, der bruges til anmodninger og svar.

## Læringsmål

- Skalér replikaer uden at være afhængig af MCP-forbindelsestilstand.
- Begræns CPU, I/O, samtidighed og udbyderomkostninger.
- Brug cachetip uden at overskride autorisationsgrænser.
- Planlæg fejlhåndtering, og mål gennemløb samt halelatens.

## Tag udgangspunkt i den faktiske protokol

Brug [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Den stiller et aritmetisk
værktøj til rådighed, bruger Streamable HTTP og
binder kun til loopback med Host- og Origin-kontroller.

Fra `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Serveren lytter på `http://127.0.0.1:8000` og fortsætter med at køre, indtil du
trykker på Ctrl+C. En kørende proces alene er ikke et bevis på skalering. Hvis
porten allerede er i brug, skal du stoppe den anden lokale tjeneste eller vælge en ledig port i
en kopi af eksemplet, før du prøver igen.

Dette er en offentlig data- **lokal testressource**, ikke en autentificeret udrulning.
Til beskyttede arbejdsbelastninger skal du tage udgangspunkt i
[OAuth-eksemplet](../mcp-oauth2-demo/README.md) og
[sikkerhedskravene](../mcp-security/README.md) før du eksponerer en tjeneste.

## Horisontal og vertikal skalering

Hver aktuel anmodning indeholder protokolversion og klientfunktioner;
der er intet initialiseringshåndtryk eller `Mcp-Session-Id`. Tilstandsløse
replikaer kan håndtere uafhængige anmodninger. Opdagelse skaber ikke en fast session,
og kataloglister varierer ikke efter forbindelse.

Opbevar applikationstilstand i en autoriseret delt tjeneste, der refereres til via
eksplicitte handles, som serveren har oprettet. Testressourcen for
[kontekst](../../../../05-AdvancedTopics/samples/advanced_server.py) gemmer med vilje sine
kortlivede handles i én proces: Den demonstrerer ejerskab og udløb,
**ikke** et distribueret lager. Hvis det flyttes bag en load balancer uden
at erstatte lageret, bliver handles utilgængelige på andre replikaer.

Ved vertikal skalering skal providerforbindelser genbruges, I/O-annulleringsbevidst,
undgå blokering af hændelsesløkken, og begræns arbejdet pr. kald. Søgeserveren
genbruger én HTTP-klient; `stream_observations` accepterer kun 1-10 poster.
Brug en begrænset arbejdspulje til CPU-tungt arbejde i stedet for at oprette et ubegrænset antal
opgaver.

## Caching

Opdagelse, lister og ressourceaflæsninger indeholder `ttlMs` og `cacheScope`.
Overhold en TTL på nul og skellet mellem offentlige og private cachedata.
Cache-nøgler for beskyttet indhold skal omfatte autorisationskonteksten og
relevante parametre; en delt URI er ikke nok.

Returnér værktøjer i en stabil rækkefølge, og ugyldiggør cachelagrede data bevidst.
Cache aldrig en timeout fra en upstream-tjeneste eller en autorisationsfejl som et tomt
vellykket resultat. Overhold udbyderens krav til aktualitet og licensering.

## Pålidelighed og observerbarhed

Angiv deadlines fra start til slut og timeouts pr. udbyder. Begræns antal genforsøg, tilføj jitter
hvor det er relevant, og kræv idempotens i applikationen for genforsøgte sideeffekter.
Et afbrudt svar er ikke et bevis på, at en handling ikke blev udført.
SSE-hændelses-id'er og `Last-Event-ID` genlevering indgår ikke i den aktuelle
transport; udsend en passende anmodning igen med et nyt JSON-RPC-id.

Mål anmodningsrate, fejlrate, kødybde, ressourceforbrug og p50/p95/p99
latens. Undlad at medtage tokens og private værktøjsdata i telemetri. Adskil
adgangsafvisninger, udbyderfejl og protokolfejl.

## Afprøvning og dokumentation

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Dette er funktionelle kontroller, ikke en kapacitetsbenchmark. Udform en belastningstest
med en fast arbejdsbelastning, en samtidighedsgrænse, en mållatens og et fejlb budget.
Kør den mod to beskyttede replikaer og et delt kontekstlager. De lokale
kontroller dokumenterer ikke distribueret belastning, autoskalering eller cloud-failover; det
kræver en klargjort udrulning og målinger.

## Kontrollér og opsummér

Kan to replikaer dele denne testressources kontek handles sikkert, som den er skrevet? Nej.
Handles findes i én proces. En udrulning med flere replikaer kræver et
autoriseret delt lager, kontroller ved hver brug og målt kapacitet i stedet for
at antage, at funktionelle test fastlægger et gennemløbsmål.

## Hvad nu?

**Forrige:** [kald en model direkte](../mcp-sampling/README.md) ·
**Næste:** [sikkerhed](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->