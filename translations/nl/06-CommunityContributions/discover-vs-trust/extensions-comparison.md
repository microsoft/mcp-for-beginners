# Skills, Server Cards en Events vergelijken

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards en Events zijn officiële MCP-uitbreidingen. Alle drie zijn
in **bèta**: "Gebruik in de praktijk is welkom. Compatibiliteitsbrekende wijzigingen worden gedocumenteerd." Elk ervan
is gemakkelijk te verwarren met iets wat het niet is, en geen ervan geeft toestemming
om iets te doen. Op deze pagina lees je wat elk ervan standaardiseert, hoe de stroom
werkt en wat het niet bewijst.

Denk aan een hotel. Een Skill is een gedrukte procedure die de receptie je
geeft, afgestempeld met de naam van de balie die hem aan je gaf. Een Server Card is het bord buiten.
Een Event is de receptie die je kamer belt wanneer er een pakketje aankomt. Je zou
de procedure lezen voordat je die volgt, het bord controleren bij de persoon aan
de balie en nog steeds zelf beslissen of je naar beneden gaat voor het pakketje.

Uitbreidingen zijn standaard uitgeschakeld. Een server kondigt een uitbreiding aan in
`server/discover`, en een client gebruikt die pas nadat deze zich ervoor heeft aangemeld en die aankondiging heeft gezien.
die in dit lab is vastgezet, `mcp==2.3.0`, heeft geen ingebouwde
ondersteuning voor deze drie: een zoekopdracht in de broncode vindt geen `skills/list`,
`skills/get`, `events/list`, `events/poll`, of `server-card`. Daarom is het
enige uitvoerbare deel van deze pagina het optionele Server Card-onderdeel, dat het lab
handmatig implementeert.

## In één oogopslag

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Uitbreiding** | `io.modelcontextprotocol/skills` | MCP Server Card, mediatype `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Fase** | Bèta, bestemming nog niet vastgesteld | Bèta, bestemming nog niet vastgesteld | Bèta, bestemming nog niet vastgesteld |
| **Bèta-label op het overzicht van uitbreidingen sinds** | 2026-10-29 (de specificatie ook naar `specification/beta/` die dag verhuisde) | 2026-10-29 | 2026-11-20 (de specificatie op 2026-11-19 aan de bètafase werd toegevoegd) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), definitief. Geopend op 2026-04-23, samengevoegd op 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), definitief. Geopend op 2026-01-21, samengevoegd op 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), definitief. Geopend op 2026-10-05, samengevoegd op 2026-11-19. |
| **Wat het standaardiseert** | Agent Skills aanbieden via MCP: `skills/list`, `skills/get`, optioneel `resources/directory/read`, en een skill-vermelding met frontmatter plus een manifest met bestandsdigests. Bestanden worden gelezen met `resources/read`. | Een JSON-document dat de identiteit en verbindingsgegevens van één server beschrijft voordat je verbinding maakt, te vinden via een AI-catalogus op `/.well-known/ai-catalog.json` | Abonneren op upstream-events met argumenten: `events/list`, gevolgd door polling (`events/poll`), push (`events/stream`)of webhook (`events/subscribe`) -levering met een hervatbare cursor |
| **Wie het aanbiedt** | Een verbonden MCP-server, via je MCP-verbinding | De serveroperator, op een HTTP-origin. Een catalogus kan verwijzen naar kaarten op andere domeinen. | Een verbonden MCP-server die een upstream-systeem overbrugt, zoals e-mail of incidenten |
| **Wanneer je het leest** | Nadat `server/discover` de uitbreiding heeft aangekondigd, wanneer de host de lijst met skills samenstelt of het model of de gebruiker een skill selecteert | Voordat je verbinding maakt met een externe HTTP-server, bijvoorbeeld om de verbinding te configureren | Nadat `server/discover` de uitbreiding heeft aangekondigd, wanneer je je abonneert en telkens wanneer een event binnenkomt |
| **Wat het niet bewijst** | Dat de skill veilig is of geschreven is door degene van wie je denkt dat die is. Digests bewijzen dat het bestand overeenkomt met de vermelding, niet dat een van beide betrouwbaar is. Een skillnaam draagt geen auteurschap of aanbeveling over. | Niets gezaghebbends. Clients MOGEN de inhoud van kaarten NIET als gezaghebbend behandelen voor beveiligings- of toegangsbeheerbeslissingen. Ondersteuning voor uitbreidingen kan per gebruiker verschillen. Een kaart vermeldt geen tools. | Dat de payload waar of veilig is. Payloads zijn niet-vertrouwd, net als toolresultaten. Het ontvangen van een event geeft de agent nooit toestemming om te handelen. |
| **Niet hetzelfde als** | Skills van leveranciers, zoals [skills in Microsoft Foundry-agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), die je binnen dat product schrijft en van versies voorziet. Skills op het lokale bestandssysteem, die hosts NIET mogen toestaan dat een via MCP aangeboden skill zich voordoet als zo'n skill. Een tool, die op de server wordt uitgevoerd in plaats van het model instructies te geven. | Een register `server.json`, waaraan een uitgever iets indient bij het MCP-register onder een geverifieerde namespace. `server/discover`, dat live is en per verbinding geldt. Een catalogus per gebruiker van tools die je mag aanroepen. | `notifications/tools/list_changed` en de rest van de `list_changed` familie, die alleen aangeven dat een lijst is gewijzigd en geen argumenten, payload of cursor bevatten. `notifications/resources/updated`. Tasks, die een bewerking bijhouden die de client zelf is gestart. |
| **Ondersteuning in `mcp==2.3.0`** | Geen | Geen. Dit lab haalt kaarten op en valideert ze met eigen code. | Geen |
| **In dit lab** | Hier vergeleken, niet uitgevoerd | Het [bèta-onderdeel](README.md#elective-check-a-server-card-against-serverdiscover) | Hier vergeleken, niet uitgevoerd |

Zie voor de registervermelding, Server Card, `server/discover`, en `tools/list`
naast elkaar
[Vier manieren om meer over een server te weten te komen](README.md#four-ways-to-learn-about-a-server).

## Skills ontdekken die aan de origin zijn gebonden

De identiteit van een skill is het paar van het label dat de host toekent aan de server die de skill heeft aangeboden
en de URI van de skill. Twee servers kunnen allebei
`skill://refunds/SKILL.md`aanbieden, maar dat zijn twee niet-gerelateerde skills.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. De server declareert `resources` en `io.modelcontextprotocol/skills` in
   `server/discover`. Clients roepen `skills/list` en `skills/get` alleen aan nadat
   ze die declaratie hebben gezien.
2. `skills/list` geeft voor elke skill de frontmatter en een volledig manifest van
   de bestanden, met SHA-256-digests en groottes. Wanneer de host alleen een URI heeft,
   `skills/get` geeft die ene vermelding terug. Een onbekende URI levert `-32602`.
3. Wanneer de host een vermeld bestand leest, MOET deze de grootte en digest verifiëren en
   MAG de host inhoud die niet overeenkomt NIET gebruiken. De host MOET ook de
   `SKILL.md` frontmatter vergelijken met de vermelding.
4. Hosts MOETEN skillinhoud voorzien van een label met de oorspronkelijke server wanneer die
   in de modelcontext terechtkomt, en MOETEN servers identificeren met een door de host toegewezen label,
   niet met `serverInfo.name`.
5. Als een host een goedkeuring opslaat, MOET deze die koppelen aan elke `uri` en
   `digest` in de vermelding. Een andere set betekent dat de goedkeuring is ingetrokken, en
   de host MOET opnieuw om goedkeuring vragen voordat deze de skill laadt of uitvoert.

Ontdekking is geen toestemming. Hosts MOETEN skillinhoud behandelen als niet-vertrouwde invoer
en MOGEN die NIET als gezaghebbender behandelen dan andere context. Code-uitvoering aan de hostzijde
en het veld `allowed-tools` vereisen expliciete goedkeuring per skill. De
specificatie staat toe dat hosts het laden zelf achter goedkeuring zetten; in dit lab is het gebruikelijk
om dat te doen en opnieuw te vragen wanneer het manifest verandert.

Het [Skills-onderdeel](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
toetst elke genummerde stap aan vastgelegde snapshots in
`SkillsElectiveTests` in
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
In dit lab is er geen live `skills/list` server.

## Openbare Server Card ophalen

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Clients die ontdekking op domeinniveau uitvoeren, ZOUDEN moeten proberen
   `/.well-known/ai-catalog.json`.
2. Een Server Card-vermelding heeft een `identifier`, een `type` van
   `application/mcp-server-card+json`en precies één van `url` of `data`.
3. Een client ZOU `Accept: application/mcp-server-card+json` moeten versturen wanneer deze
   de kaart ophaalt. Een server MAG zijn kaart hosten op
   `<streamable-http-url>/server-card`.
4. Gehoste kaarten MOETEN in productie HTTPS gebruiken. HTTP is alleen voor lokale ontwikkeling
   en daarom blijft het optionele onderdeel beperkt tot `127.0.0.1`.
5. Clients ZOUDEN de claims van een kaart moeten controleren aan de hand van de live verbinding en
   runtimewaarden moeten verkiezen wanneer die afwijken. Clients MOGEN de inhoud van kaarten NIET behandelen als gezaghebbend voor beveiligings- of toegangsbeheerbeslissingen.
   Ontdekking is geen toestemming. Een kaart is een openbare beschrijving vooraf. Ze

somt geen tools op, is niet gebruikersspecifiek en ondersteuning voor uitbreidingen wordt
onderhandeld in
Aflevering van upstream-Events `server/discover`.

## Deze reeks laat aflevering via polling zien. Push en webhook leveren dezelfde

vorm van gebeurtenis.
Een client MAG geen

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. verzoeken sturen naar een server die de uitbreiding niet heeft `events/*` aangekondigd.
   beschrijft elk eventtype. De client abonneert zich met een naam
2. `events/list` en argumenten, en een
   cursor betekent "vanaf nu beginnen". `null` Elke gebeurtenis is
3. . De client `{eventId, name, timestamp, data, cursor}`slaat de cursor op en hervat vanaf die positie.
   betekent dat events mogelijk zijn overgeslagen. Clients ZOUDEN
4. `truncated: true` dit als een hiaat moeten behandelen en de nieuwe cursor moeten opslaan.
   Payloads MOETEN met dezelfde voorzichtigheid worden behandeld als toolresultaten, en
5. clients ZOUDEN ze moeten opschonen of afschermen voordat ze bij een model terechtkomen.
   Ontdekking is geen toestemming. Het ontvangen van een event geeft de agent geen toestemming om te

handelen. Vervolgtoolaanroepen verlopen via de normale MCP-autorisatie en, bij een
host zoals die van dit lab, via dezelfde goedkeuringscontrole voor tools.
Deze drie stromen zijn bèta en optioneel. Je hebt ze niet nodig om het

> [!NOTE]
> lab af te ronden. Bekijk het
> overzicht van uitbreidingen [voor de huidige fase voordat je ermee aan de slag gaat.](https://modelcontextprotocol.io/extensions/overview)
> Herkomst van bronnen

## Fasen en datum van fasen:

Overzicht van uitbreidingen

- [de bron van elk faselabel en de beschrijving van de bètafase. De geschiedenis ervan](https://modelcontextprotocol.io/extensions/overview),
  vermeldt de labels:
  `modelcontextprotocol/modelcontextprotocol` 2026-10-29, Skills en Server
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (Cards
  en) 2026-11-20, Events `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` ("Verplaats de Skills-specificatie naar specificatie).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  bèta/SEP-3392/ ("Voeg de Events-uitbreidingsspecificatie toe in de bètafase", 2026-11-19.)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  Datums van SEP-pull-aanvragen komen van GitHub:
- en
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  Stromen en regels: [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Skills:

- overzicht
  [en](https://modelcontextprotocol.io/extensions/skills/overview) onderhandeling over mogelijkheden L35-67, skill-URI's L196-205, integriteit L476-512,
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (beveiligingsoverwegingen L921-958
  Server Cards:).
- SEP-2127
  [en](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) well-known-URI L20-31, catalogusvermeldingen L33-43, clientstroom L102-126,
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (consistentie L146-179, gehoste locatie L181-200, transportbeveiliging
  L287-290
  Events:).
- overzicht
  [en](https://modelcontextprotocol.io/extensions/events/overview) inleiding L11-17, terugvaloptie L78, pollingcursor L281, hiaten L689,
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (niet-vertrouwde payloads L823-831, autorisatie L837-843
  Skills van leveranciers:).
- Skills gebruiken met Microsoft Foundry-agents
  [preview (Of die functie skills kan gebruiken die via MCP worden aangeboden, is NIET GEVERIFIEERD.)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  SDK-ondersteuning: een zoekopdracht in het geïnstalleerde
- pakket naar de methodenamen `mcp==2.3.0` en hierboven genoemde uitbreidings-ID's leverde geen resultaten op.
  Ga terug naar het

lab [of naar](README.md) Bijdragen van de community [.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->