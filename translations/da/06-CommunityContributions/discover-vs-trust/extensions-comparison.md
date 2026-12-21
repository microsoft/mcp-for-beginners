# Sammenligning af Skills, Server Cards og Events

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards og Events er officielle MCP-udvidelser. Alle tre er
i **beta**: "Reel brug er velkommen. Breaking changes dokumenteres." Hver
af dem er let at forveksle med noget, den ikke er, og ingen af dem giver tilladelse
til at gøre noget. Denne side fortæller, hvad hver af dem standardiserer, hvordan forløbet
fungerer, og hvad den ikke dokumenterer.

Forestil dig et hotel. En Skill er en trykt procedure, som receptionen giver
dig, stemplet med navnet på den reception, der gav dig den. Et Server Card er skiltet udenfor.
En Event er receptionen, der ringer til dit værelse, når en pakke ankommer. Du ville
læse proceduren, før du følger den, kontrollere skiltet op mod personen ved
receptionen og stadig selv beslutte, om du vil gå ned efter pakken.

Udvidelser er som standard deaktiverede. En server annoncerer en udvidelse i
`server/discover`, og en klient bruger den kun, når den har tilvalgt den og ser den
Python-SDK'et, som dette lab fastlåser til version `mcp==2.3.0`, har ingen indbygget
understøttelse af nogen af de tre: en søgning i kildekoden finder hverken `skills/list`,
`skills/get`, `events/list`, `events/poll`eller `server-card`. Derfor er den
eneste del af denne side, der kan køres, det valgfrie Server Card-forløb, som labbet
implementerer manuelt.

## Kort fortalt

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Udvidelse** | `io.modelcontextprotocol/skills` | MCP Server Card, medietype `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Status** | Beta, destination endnu ikke angivet | Beta, destination endnu ikke angivet | Beta, destination endnu ikke angivet |
| **Beta-mærkat på oversigten over udvidelser siden** | 2026-10-29 (specifikationen også blev flyttet til `specification/beta/` den dag) | 2026-10-29 | 2026-11-20 (specifikationen blev tilføjet som Beta den 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), endelig. Oprettet 2026-04-23, flettet 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), endelig. Oprettet 2026-01-21, flettet 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), endelig. Oprettet 2026-10-05, flettet 2026-11-19. |
| **Hvad den standardiserer** | Udlevering af Agent Skills via MCP: `skills/list`, `skills/get`, valgfri `resources/directory/read`, og en skill-post med frontmatter samt et manifest over filernes digests. Filer læses med `resources/read`. | Et JSON-dokument, der beskriver én servers identitet og forbindelsesoplysninger, før du opretter forbindelse. Findes via et AI-katalog på `/.well-known/ai-catalog.json` | Abonnement på upstream-hændelser med argumenter: `events/list`, derefter polling (`events/poll`), push (`events/stream`)eller webhook (`events/subscribe`) levering med en genoptagelig markør |
| **Hvem der udbyder den** | En tilsluttet MCP-server via din MCP-forbindelse | Serveroperatøren på en HTTP-origin. Et katalog kan pege på kort på andre domæner. | En tilsluttet MCP-server, der bygger bro til et upstream-system, f.eks. e-mail eller hændelser |
| **Hvornår du læser den** | Når `server/discover` har annonceret udvidelsen, når værten opbygger sin liste over skills, eller når modellen eller brugeren vælger en skill | Før du opretter forbindelse til en ekstern HTTP-server, f.eks. for at konfigurere forbindelsen | Når `server/discover` har annonceret udvidelsen, når du abonnerer, og hver gang en hændelse ankommer |
| **Hvad den ikke dokumenterer** | At skillen er sikker eller skrevet af den, du tror. Digests beviser, at filen svarer til posten, ikke at nogen af delene er troværdige. Et skill-navn angiver hverken ophav eller anbefaling. | Noget autoritativt. Klienter MÅ IKKE behandle kortets indhold som autoritativt ved sikkerheds- eller adgangskontrolbeslutninger. Understøttelse af udvidelsen kan variere fra bruger til bruger. Et kort opfører ingen værktøjer. | At nyttelasten er sand eller sikker. Nyttelaster er ikke betroede, ligesom værktøjsresultater. Modtagelse af en hændelse giver aldrig agenten tilladelse til at handle. |
| **Ikke det samme som** | Leverandørspecifikke skills, såsom [skills i Microsoft Foundry-agenter (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), som du opretter og versionsstyrer i det pågældende produkt. Skills fra det lokale filsystem, som værter IKKE MÅ lade en MCP-udbudt skill efterligne. Et værktøj, der køres på serveren i stedet for at instruere modellen. | Et register `server.json`, hvor en udgiver indsender under et godkendt navnerum til MCP Registry. `server/discover`, som er aktuel og pr. forbindelse. Et katalog pr. bruger over værktøjer, du har tilladelse til at kalde. | `notifications/tools/list_changed` og resten af `list_changed` familien, der kun angiver, at en liste er ændret, og som ikke indeholder argumenter, nyttelast eller markør. `notifications/resources/updated`. Tasks, der følger en handling, som klienten selv har startet. |
| **Understøttelse i `mcp==2.3.0`** | Ingen | Ingen. Dette lab henter og validerer kort med sin egen kode. | Ingen |
| **I dette lab** | Sammenlignes her, køres ikke | Det [valgfrie Beta-forløb](README.md#elective-check-a-server-card-against-serverdiscover) | Sammenlignes her, køres ikke |

Se `server/discover`og `tools/list`
side om side for registerposten, Server Card
[Fire måder at lære om en server på](README.md#four-ways-to-learn-about-a-server).

## Skills-opdagelse bundet til origin

En skills identitet er kombinationen af værtens betegnelse for den server, der udbyder
den, og skillens URI. To servere kan begge udbyde
`skill://refunds/SKILL.md`, og de er to uafhængige skills.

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
   `server/discover`Klienter kalder `skills/list` og `skills/get` først, når
   de har set erklæringen.
2. `skills/list` returnerer frontmatter for hver skill og et fuldstændigt manifest over
   dens filer med SHA-256-digests og størrelser. Når værten kun har en URI,
   `skills/get` returnerer den pågældende post. En ukendt URI returnerer `-32602`.
3. Når værten læser en fil fra listen, SKAL den kontrollere størrelsen og digesten og
   MÅ IKKE bruge indhold, der ikke stemmer overens. Den SKAL også sammenligne
   `SKILL.md` frontmatter med posten.
4. Værter SKAL mærke skill-indhold med den oprindelige server, når det
   føjes til modellens kontekst, og SKAL identificere servere med en værttildelt betegnelse,
   ikke med `serverInfo.name`.
5. Hvis en vært gemmer en godkendelse, SKAL den knytte den til alle `uri` og
   `digest` i posten. Et andet sæt betyder, at godkendelsen tilbagekaldes, og
   værten SKAL spørge igen, før den indlæser eller kører noget.

Opdagelse er ikke tilladelse. Værter SKAL behandle skill-indhold som ikke-betroet input
og MÅ IKKE give det højere autoritet end anden kontekst. Kodekørsel på værtssiden
og feltet `allowed-tools` kræver udtrykkelig godkendelse for hver skill. Specifikationen
tillader, at værter kræver godkendelse, før selve indlæsningen sker; dette labs praksis er at
gøre det og spørge igen, når manifestet ændres.

Det valgfrie [Skills-forløb](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
tester hvert nummereret trin op mod registrerede snapshots i
`SkillsElectiveTests` i
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Der er ingen aktiv `skills/list` server i dette lab.

## Offentlig hentning af Server Cards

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

1. Klienter, der udfører opdagelse på domæneniveau, BØR prøve
   `/.well-known/ai-catalog.json`.
2. En Server Card-post har en `identifier`, en `type` af
   `application/mcp-server-card+json`, og præcis én af `url` eller `data`.
3. En klient BØR sende `Accept: application/mcp-server-card+json` når den
   modtager kortet. En server KAN være vært for sit kort på
   `<streamable-http-url>/server-card`.
4. Kort på værter SKAL bruge HTTPS i produktion. HTTP er kun til lokal udvikling,
   og derfor holder det valgfrie forløb sig til `127.0.0.1`.
5. Klienter BØR kontrollere kortets påstande mod den aktive forbindelse og
   foretrække runtime-værdierne, hvis de er forskellige. Klienter MÅ IKKE behandle kortets
   indhold som autoritativt ved sikkerheds- eller adgangskontrolbeslutninger.

Opdagelse er ikke tilladelse. Et kort er en offentlig beskrivelse på forhånd. Det
opregner ikke værktøjer, gælder ikke pr. bruger, og understøttelse af udvidelsen
forhandles i `server/discover`.

## Levering af upstream-hændelser

Denne sekvens viser levering via polling. Push og webhook leverer samme
hændelsesformat.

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

1. En klient MÅ IKKE sende `events/*` anmodninger til en server, der ikke har
   annonceret udvidelsen.
2. `events/list` beskriver hver hændelsestype. Klienten abonnerer med et navn
   og argumenter, og en `null` markør betyder "start fra nu".
3. Hver hændelse er `{eventId, name, timestamp, data, cursor}`. Klienten
   gemmer markøren og fortsætter derfra.
4. `truncated: true` betyder, at hændelser kan være sprunget over. Klienter BØR behandle
   det som et hul og gemme den nye markør.
5. Nyttelaster SKAL behandles med samme forsigtighed som værktøjsresultater, og
   klienter BØR rense eller isolere dem, før de når frem til en model.

Opdagelse er ikke tilladelse. Modtagelse af en hændelse giver ikke agenten tilladelse til at
handle. Opfølgende værktøjskald går gennem den normale MCP-godkendelse og, i en
vært som denne i labbet, gennem den samme godkendelsesmekanisme for værktøjer.

> [!NOTE]
> Disse tre forløb er i Beta og valgfrie. Du behøver dem ikke for at gennemføre
> labbet. Se [oversigten over udvidelser](https://modelcontextprotocol.io/extensions/overview)
> for den aktuelle status, før du bygger videre på nogen af dem.

## Kildegrundlag

Statusser og datoer for statusændringer:

- [Oversigt over udvidelser](https://modelcontextprotocol.io/extensions/overview),
  er kilden til hver statusbetegnelse og Beta-beskrivelsen. Dens historik i
  `modelcontextprotocol/modelcontextprotocol` angiver datoerne for betegnelserne:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills og Server
  Cards) og `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Flyt Skills-specifikationen til specifikation/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Tilføj Events-udvidelsesspecifikation som Beta", 2026-11-19.
- Datoerne for SEP-pull requests kommer fra GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  og [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Forløb og regler:

- Skills:
  [oversigt](https://modelcontextprotocol.io/extensions/skills/overview) og
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (forhandling af capabilities L35-67, skill-URI'er L196-205, integritet L476-512,
  sikkerhedsovervejelser L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) og
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known-URI L20-31, katalogposter L33-43, klientforløb L102-126,
  konsistens L146-179, placering af kort på værter L181-200, transportsikkerhed
  L287-290).
- Events:
  [oversigt](https://modelcontextprotocol.io/extensions/events/overview) og
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introduktion L11-17, fallback L78, polling-markør L281, huller L689,
  ikke-betroede nyttelaster L823-831, godkendelse L837-843).
- Leverandørspecifikke skills:
  [Brug skills med Microsoft Foundry-agenter (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Det er IKKE BEKRÆFTET, om funktionen kan bruge MCP-udbudte skills.
- SDK-understøttelse: en søgning i den installerede `mcp==2.3.0` pakke efter metodenavnene
  og udvidelsesidentifikatorerne ovenfor gav ingen resultater.

Gå tilbage til [labbet](README.md) eller til [fællesskabsbidrag](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->