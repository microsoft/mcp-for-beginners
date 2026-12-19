# Sammenligning av Skills, Server Cards og Events

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards og Events er offisielle MCP-utvidelser. Alle tre er
i **Beta**: "Reell bruk er velkommen. Breaking changes dokumenteres.» Hver
er lette å forveksle med noe de ikke er, og ingen av dem gir tillatelse
til å gjøre noe. Denne siden forteller deg hva hver av dem standardiserer, hvordan flyten
fungerer, og hva den ikke beviser.

Se for deg et hotell. En Skill er en trykt fremgangsmåte som resepsjonen gir
deg, stemplet med resepsjonen som ga den til deg. Et Server Card er skiltet utenfor.
En Event er resepsjonen som ringer rommet ditt når en pakke ankommer. Du ville
lest fremgangsmåten før du fulgte den, sjekket skiltet opp mot personen i
resepsjonen og likevel selv avgjort om du skulle gå ned for å hente pakken.

Utvidelser er deaktivert som standard. En server annonserer en utvidelse i
`server/discover`, og en klient bruker den bare etter at den har valgt å bruke den og sett denne
Python-SDK-en som dette labmiljøet låser til en bestemt versjon, `mcp==2.3.0`, har ingen innebygd
støtte for noen av de tre: Et søk i kildekoden finner ingen `skills/list`,
`skills/get`, `events/list`, `events/poll`, eller `server-card`. Derfor er
den eneste kjørbare delen av denne siden det valgfrie Server Card-eksempelet, som labmiljøet
implementerer manuelt.

## Kort oversikt

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Utvidelse** | `io.modelcontextprotocol/skills` | MCP Server Card, medietype `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Status** | Beta, målstatus ennå ikke angitt | Beta, målstatus ennå ikke angitt | Beta, målstatus ennå ikke angitt |
| **Beta-merket i oversikten over utvidelser siden** | 2026-10-29 (spesifikasjonen også ble flyttet til `specification/beta/` den dagen) | 2026-10-29 | 2026-11-20 (spesifikasjonen ble lagt til med Beta-status 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), endelig. Opprettet 2026-04-23, slått sammen 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), endelig. Opprettet 2026-01-21, slått sammen 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), endelig. Opprettet 2026-10-05, slått sammen 2026-11-19. |
| **Hva den standardiserer** | Tilbyr Agent Skills over MCP: `skills/list`, `skills/get`, valgfri `resources/directory/read`, og en skill-oppføring med frontmatter pluss et manifest med filenes kontrollsummer. Filer leses med `resources/read`. | Et JSON-dokument som beskriver identiteten og tilkoblingsdetaljene til én server før du kobler til, funnet via en AI-katalog på `/.well-known/ai-catalog.json` | Abonnerer på oppstrømshendelser med argumenter: `events/list`, deretter polling (`events/poll`), push (`events/stream`)eller webhook (`events/subscribe`) -levering med en gjenopptakbar markør |
| **Hvem som tilbyr den** | En tilkoblet MCP-server, over MCP-tilkoblingen din | Serveroperatøren, på en HTTP-opprinnelse. En katalog kan peke på kort på andre domener. | En tilkoblet MCP-server som kobler til et oppstrømssystem, for eksempel e-post eller hendelser |
| **Når du leser den** | Etter at `server/discover` annonserer utvidelsen, når verten bygger listen over skills eller modellen eller brukeren velger en skill | Før du kobler til en ekstern HTTP-server, for eksempel for å konfigurere tilkoblingen | Etter at `server/discover` annonserer utvidelsen, når du abonnerer og hver gang en hendelse ankommer |
| **Hva den ikke beviser** | At skillen er trygg eller skrevet av den du tror. Kontrollsummer beviser at filen samsvarer med oppføringen, ikke at noen av dem er til å stole på. Et skill-navn sier ingenting om opphav eller godkjenning. | Noe autoritativt. Klienter MÅ IKKE behandle kortinnhold som autoritativt ved sikkerhets- eller tilgangskontrollbeslutninger. Støtte for utvidelser kan variere fra bruker til bruker. Et kort lister ikke opp verktøy. | At innholdet er sant eller trygt. Innhold er ikke til å stole på, på samme måte som verktøyresultater. Å motta en hendelse gir aldri agenten tillatelse til å handle. |
| **Ikke det samme som** | Leverandørskills, for eksempel [skills i Microsoft Foundry-agenter (forhåndsversjon)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), som du oppretter og versjonerer i det produktet. Skills i det lokale filsystemet, som verter MÅ IKKE la en MCP-levert skill etterligne. Et verktøy, som kjøres på serveren i stedet for å instruere modellen. | Et register `server.json`, der en utgiver sender inn en oppføring til MCP Registry under et autentisert navnerom. `server/discover`, som er aktivt og gjelder per tilkobling. En katalog per bruker over verktøyene du har tillatelse til å kalle. | `notifications/tools/list_changed` og resten av `list_changed` -familien, som bare sier at en liste er endret, og ikke inneholder argumenter, innhold eller markør. `notifications/resources/updated`. Tasks, som sporer en operasjon klienten selv startet. |
| **Støtte i `mcp==2.3.0`** | Ingen | Ingen. Dette labmiljøet henter og validerer kort med egen kode. | Ingen |
| **I dette labmiljøet** | Sammenlignes her, kjøres ikke | Det [valgfrie Beta-eksempelet](README.md#elective-check-a-server-card-against-serverdiscover) | Sammenlignes her, kjøres ikke |

Se `server/discover`og `tools/list`
ved siden av hverandre for registeroppføringen, Server Card,
[Fire måter å lære om en server på](README.md#four-ways-to-learn-about-a-server).

## Opprinnelsesbundet oppdagelse av Skills

En skills identitet er paret av vertens navn på serveren som leverte
den, og skillens URI. To servere kan begge levere
`skill://refunds/SKILL.md`, og dette er to helt urelaterte skills.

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

1. Serveren erklærer `resources` og `io.modelcontextprotocol/skills` i
   `server/discover`Klienter kaller `skills/list` og `skills/get` først etter at
   de har sett denne erklæringen.
2. `skills/list` returnerer hver skills frontmatter og et fullstendig manifest over
   filene med SHA-256-kontrollsummer og størrelser. Når verten bare har en URI,
   `skills/get` returnerer den ene oppføringen. En ukjent URI gir `-32602`.
3. Når verten leser en oppført fil, MÅ den verifisere størrelsen og kontrollsummen, og
   MÅ IKKE bruke innhold som ikke samsvarer. Den MÅ også sammenligne
   `SKILL.md` frontmatter med oppføringen.
4. Verter MÅ merke skill-innhold med serveren det kommer fra, når det
   legges inn i modellkonteksten, og MÅ identifisere servere med et vertsbestemt navn,
   ikke med `serverInfo.name`.
5. Hvis en vert lagrer en godkjenning, MÅ den knytte den til hver enkelt `uri` og
   `digest` i oppføringen. Et annet sett betyr at godkjenningen trekkes tilbake, og
   verten MÅ be om godkjenning på nytt før innlasting eller kjøring.

Oppdagelse er ikke tillatelse. Verter MÅ behandle skill-innhold som upålitne inndata
og MÅ IKKE tillegge det høyere autoritet enn annen kontekst. Kjøring av kode på verten
og feltet `allowed-tools` krever uttrykkelig godkjenning for hver skill. Spesifikasjonen
lar verter kreve godkjenning før selve innlastingen; praksisen i dette labmiljøet er å
gjøre det og be om godkjenning på nytt når manifestet endres.

Valgfritt [Skills-eksempel](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
tester hvert nummererte trinn mot lagrede øyeblikksbilder i
`SkillsElectiveTests` i
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Det finnes ingen aktiv `skills/list` server i dette labmiljøet.

## Henting av offentlige Server Cards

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

1. Klienter som gjør oppdagelse på domenenivå, BØR prøve
   `/.well-known/ai-catalog.json`.
2. En Server Card-oppføring har en `identifier`, en `type` av
   `application/mcp-server-card+json`, og nøyaktig én av `url` eller `data`.
3. En klient BØR sende `Accept: application/mcp-server-card+json` når den
   henter kortet. En server KAN være vert for kortet sitt på
   `<streamable-http-url>/server-card`.
4. Kort som ligger på en vert, MÅ bruke HTTPS i produksjon. HTTP er bare for lokal utvikling,
   og det er derfor eksempelet begrenser seg til `127.0.0.1`.
5. Klienter BØR kontrollere kortets påstander mot den aktive tilkoblingen og
   foretrekke verdiene fra kjøretiden når de er ulike. Klienter MÅ IKKE behandle kortinnhold
   som autoritativt ved sikkerhets- eller tilgangskontrollbeslutninger.

Oppdagelse er ikke tillatelse. Et kort er en offentlig beskrivelse på forhånd. Det
viser ikke verktøy, er ikke brukerspesifikt, og støtte for utvidelser
forhandles i `server/discover`.

## Levering av oppstrømshendelser

Denne sekvensen viser levering ved polling. Push og webhook leverer samme
hendelsesformat.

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

1. En klient MÅ IKKE sende `events/*` forespørsler til en server som ikke har
   annonsert utvidelsen.
2. `events/list` beskriver hver hendelsestype. Klienten abonnerer med et navn
   og argumenter, og en `null` markør betyr «start herfra».
3. Hver forekomst er `{eventId, name, timestamp, data, cursor}`. Klienten
   lagrer markøren og fortsetter derfra.
4. `truncated: true` betyr at hendelser kan ha blitt hoppet over. Klienter BØR behandle
   det som et avbrudd og lagre den nye markøren.
5. Innhold MÅ behandles med samme forsiktighet som verktøyresultater, og
   klienter BØR rense eller isolere det før det når en modell.

Oppdagelse er ikke tillatelse. Å motta en hendelse gir ikke agenten tillatelse til å
handle. Oppfølgende verktøykall går gjennom vanlig MCP-autorisering, og i en
vert som dette labmiljøet, gjennom samme godkjenningskontroll for verktøy.

> [!NOTE]
> Disse tre flytene er i Beta og valgfrie. Du trenger dem ikke for å fullføre
> labmiljøet. Se [oversikten over utvidelser](https://modelcontextprotocol.io/extensions/overview)
> for gjeldende status før du bygger videre på noen av dem.

## Kildegrunnlag

Status og datoer for statusendringer:

- [Oversikt over utvidelser](https://modelcontextprotocol.io/extensions/overview),
  er kilden til hver statusmerking og Beta-beskrivelsen. Historikken der
  `modelcontextprotocol/modelcontextprotocol` viser når merkingen ble endret:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills og Server
  Cards) og `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Flytt Skills-spesifikasjonen til specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Legg til Events-utvidelsesspesifikasjonen med Beta-status», 2026-11-19.
- Datoene for SEP-pull requests er hentet fra GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  og [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flyter og regler:

- Skills:
  [oversikt](https://modelcontextprotocol.io/extensions/skills/overview) og
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (forhandling av funksjoner L35-67, skill-URI-er L196-205, integritet L476-512,
  sikkerhetshensyn L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) og
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known-URI L20-31, katalogoppføringer L33-43, klientflyt L102-126,
  konsistens L146-179, vertsbasert plassering L181-200, transportsikkerhet
  L287-290).
- Events:
  [oversikt](https://modelcontextprotocol.io/extensions/events/overview) og
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (innledning L11-17, reservealternativ L78, pollingmarkør L281, avbrudd L689,
  upålitelig innhold L823-831, autorisering L837-843).
- Leverandørskills:
  [Bruk skills med Microsoft Foundry-agenter (forhåndsversjon)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Det er IKKE VERIFISERT om denne funksjonen kan bruke MCP-leverte skills.
- SDK-støtte: Et søk i den installerte `mcp==2.3.0` pakken etter metodenavnene
  og utvidelsesidentifikatorene ovenfor ga ingen treff.

Gå tilbake til [labmiljøet](README.md) eller til [bidrag fra fellesskapet](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->