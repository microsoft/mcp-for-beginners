# Jämför Skills, Server Cards och Events

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards och Events är officiella MCP-tillägg. Alla tre är
i **Beta**: "Verklig användning välkomnas. Brytande ändringar dokumenteras." Det är lätt att förväxla
var och en med något den inte är, och ingen av dem ger tillstånd
att göra något. Den här sidan berättar vad var och en standardiserar, hur flödet
fungerar och vad det inte bevisar.

Föreställ dig ett hotell. En Skill är en tryckt instruktion som receptionen ger
dig, märkt med receptionen som lämnade ut den. Ett Server Card är skylten utanför.
En Event är receptionen som ringer till ditt rum när ett paket anländer. Du skulle
läsa instruktionen innan du följer den, kontrollera skylten mot personen i
receptionen och ändå själv bestämma om du ska gå ner och hämta paketet.

Tillägg är inaktiverade som standard. En server annonserar ett tillägg i
`server/discover`, och en klient använder det först efter att den valt att aktivera det och sett den
Python-SDK som det här labbet låser till, `mcp==2.3.0`, har inget inbyggt stöd för
något av de tre: en sökning i källkoden hittar varken `skills/list`,
`skills/get`, `events/list`, `events/poll`, eller `server-card`. Därför är
den enda körbara delen på den här sidan det valfria Server Card, som labbet
implementerar för hand.

## Kort översikt

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Tillägg** | `io.modelcontextprotocol/skills` | MCP Server Card, mediatyp `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Status** | Beta, destination ännu inte angiven | Beta, destination ännu inte angiven | Beta, destination ännu inte angiven |
| **Betamärkning i översikten över tillägg sedan** | 2026-10-29 (specifikationen också flyttades till `specification/beta/` samma dag) | 2026-10-29 | 2026-11-20 (specifikationen lades till som Beta den 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), slutlig. Öppnad 2026-04-23, sammanslagen 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), slutlig. Öppnad 2026-01-21, sammanslagen 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), slutlig. Öppnad 2026-10-05, sammanslagen 2026-11-19. |
| **Vad det standardiserar** | Att tillhandahålla Agent Skills via MCP: `skills/list`, `skills/get`, valfritt `resources/directory/read`, och en skill-post med frontmatter plus ett manifest över filernas digestvärden. Filer läses med `resources/read`. | Ett JSON-dokument som beskriver en servers identitet och anslutningsuppgifter innan du ansluter, hittas via en AI Catalog på `/.well-known/ai-catalog.json` | Att prenumerera på uppströmshändelser med argument: `events/list`, följt av avläsning via (`events/poll`), push (`events/stream`)eller webhook (`events/subscribe`) leverans med en återupptagningsbar markör |
| **Vem som tillhandahåller det** | En ansluten MCP-server via din MCP-anslutning | Serveroperatören på en HTTP-origin. En katalog kan hänvisa till kort på andra domäner. | En ansluten MCP-server som kopplar samman ett uppströmssystem, till exempel e-post eller incidenter |
| **När du läser det** | Efter att `server/discover` har annonserat tillägget, när värden bygger sin lista över skills eller modellen eller användaren väljer en skill | Innan du ansluter till en fjärrserver via HTTP, till exempel för att konfigurera anslutningen | Efter att `server/discover` har annonserat tillägget, när du prenumererar och varje gång en händelse anländer |
| **Vad det inte bevisar** | Att skillen är säker eller skriven av den du tror. Digestvärden bevisar att filen stämmer med posten, inte att någon av dem är pålitlig. Ett skillnamn anger varken upphovsperson eller rekommendation. | Något auktoritativt. Klienter FÅR INTE behandla kortinnehåll som auktoritativt för säkerhets- eller åtkomstkontrollbeslut. Stöd för tillägget kan variera mellan användare. Ett kort listar inga verktyg. | Att nyttolasten är sann eller säker. Nyttolaster är obetrodda, precis som verktygsresultat. Att ta emot en händelse ger aldrig agenten tillstånd att agera. |
| **Inte samma sak som** | Leverantörsskills, till exempel [skills i Microsoft Foundry-agenter (förhandsversion)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), som du skapar och versionshanterar i produkten. Skills i det lokala filsystemet, som värdar INTE FÅR låta en MCP-tillhandahållen skill efterlikna. Ett verktyg, som körs på servern i stället för att instruera modellen. | Ett register `server.json`, där en publicerare skickar in under ett autentiserat namnrymd till MCP Registry. `server/discover`, som är aktivt och gäller per anslutning. En katalog med de verktyg en viss användare får anropa. | `notifications/tools/list_changed` och resten av `list_changed` familjen, som bara anger att en lista har ändrats och inte innehåller argument, nyttolast eller markör. `notifications/resources/updated`. Tasks, som spårar en åtgärd som klienten själv har startat. |
| **Stöd i `mcp==2.3.0`** | Inget | Inget. Det här labbet hämtar och validerar kort med egen kod. | Inget |
| **I det här labbet** | Jämförs här, körs inte | Det [valfria Beta-alternativet](README.md#elective-check-a-server-card-against-serverdiscover) | Jämförs här, körs inte |

För att se registerposten, Server Card, `server/discover`och `tools/list`
sida vid sida, se
[Fyra sätt att lära känna en server](README.md#four-ways-to-learn-about-a-server).

## Upptäckt av Skills bundet till ursprung

En skills identitet utgörs av paret bestående av värdens beteckning för servern som tillhandahöll
den och skillens URI. Två servrar kan båda tillhandahålla
`skill://refunds/SKILL.md`, och då handlar det om två orelaterade skills.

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

1. Servern deklarerar `resources` och `io.modelcontextprotocol/skills` i
   `server/discover`. Klienter anropar `skills/list` och `skills/get` först efter att
   de har sett deklarationen.
2. `skills/list` returnerar varje skills frontmatter och ett fullständigt manifest över
   dess filer med SHA-256-digestvärden och storlekar. När värden bara har en URI
   `skills/get` returnerar den posten. En okänd URI returnerar `-32602`.
3. När värden läser en listad fil MÅSTE den verifiera storlek och digestvärde och
   FÅR INTE använda innehåll som inte stämmer. Den MÅSTE också jämföra
   `SKILL.md` frontmatter med posten.
4. Värdar MÅSTE märka skillinnehåll med ursprungsservern när det
   förs in i modellkontexten och MÅSTE identifiera servrar med en värdtilldelad beteckning,
   inte med `serverInfo.name`.
5. Om en värd sparar ett godkännande MÅSTE det knytas till varje `uri` och
   `digest` i posten. En annan uppsättning innebär att godkännandet återkallas, och
   värden MÅSTE fråga igen innan innehållet läses in eller körs.

Upptäckt är inte tillstånd. Värdar MÅSTE behandla skillinnehåll som obetrodd indata
och FÅR INTE ge det högre auktoritet än annan kontext. Kodkörning på värdsidan
och fältet `allowed-tools` kräver uttryckligt godkännande för varje skill. Specifikationen
tillåter att värdar kräver godkännande redan för inläsning; i det här labbet
är praxis att göra det och fråga igen när manifestet ändras.

Det valfria [Skills-alternativet](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
testar varje numrerat steg mot registrerade ögonblicksbilder i
`SkillsElectiveTests` i
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Det finns ingen aktiv `skills/list` server i det här labbet.

## Hämtning av publika Server Cards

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

1. Klienter som gör upptäckt på domännivå BÖR prova
   `/.well-known/ai-catalog.json`.
2. En Server Card-post har en `identifier`, en `type` av
   `application/mcp-server-card+json`, och exakt en av `url` eller `data`.
3. En klient BÖR skicka `Accept: application/mcp-server-card+json` när den
   hämtar kortet. En server FÅR vara värd för sitt kort på
   `<streamable-http-url>/server-card`.
4. Kort som tillhandahålls från en värd MÅSTE använda HTTPS i produktion. HTTP är endast för lokal utveckling,
   vilket är anledningen till att det valfria momentet bara använder `127.0.0.1`.
5. Klienter BÖR verifiera kortets uppgifter mot den aktiva anslutningen och
   föredra värden från körningen om de skiljer sig åt. Klienter FÅR INTE behandla kortets
   innehåll som auktoritativt för säkerhets- eller åtkomstkontrollbeslut.

Upptäckt är inte tillstånd. Ett kort är en offentlig beskrivning i förväg. Det
räknar inte upp verktyg, gäller inte per användare och stöd för tillägget
förhandlas via `server/discover`.

## Leverans av uppströmshändelser

Den här sekvensen visar leverans genom avläsning. Push och webhook levererar samma
händelseformat.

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

1. En klient FÅR INTE skicka `events/*` begäranden till en server som inte har
   annonserat tillägget.
2. `events/list` beskriver varje händelsetyp. Klienten prenumererar med ett namn
   och argument, och en `null` markör betyder "börja från nu".
3. Varje förekomst är `{eventId, name, timestamp, data, cursor}`. Klienten
   sparar markören och återupptar därifrån.
4. `truncated: true` betyder att händelser kan ha hoppats över. Klienter BÖR behandla
   det som en lucka och spara den nya markören.
5. Nyttolaster MÅSTE hanteras med samma försiktighet som verktygsresultat, och
   klienter BÖR sanera eller isolera dem innan de når en modell.

Upptäckt är inte tillstånd. Att ta emot en händelse ger inte agenten tillstånd att
agera. Uppföljande verktygsanrop går genom den vanliga MCP-auktoriseringen och, i en
värd som det här labbet, genom samma godkännandekontroll för verktyg.

> [!NOTE]
> De här tre flödena är i Beta och valfria. Du behöver dem inte för att slutföra
> labbet. Se [översikten över tillägg](https://modelcontextprotocol.io/extensions/overview)
> för aktuell status innan du bygger vidare på något av dem.

## Källor och ursprung

Statusar och datum för statusändringar:

- [Översikt över tillägg](https://modelcontextprotocol.io/extensions/overview),
  är källan till respektive statusbeteckning och beskrivningen av Beta. Historiken i
  `modelcontextprotocol/modelcontextprotocol` anger datumen för beteckningarna:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills och Server
  Cards) samt `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Flytta Skills-specifikationen till specifikations-/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Lägg till Events-tilläggsspecifikationen i Beta", 2026-11-19.
- Datum för SEP-pullförfrågningar hämtas från GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  och [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Flöden och regler:

- Skills:
  [översikt](https://modelcontextprotocol.io/extensions/skills/overview) och
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (kapabilitetsförhandling L35-67, skill-URI:er L196-205, integritet L476-512,
  säkerhetsöverväganden L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) och
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known-URI L20-31, katalogposter L33-43, klientflöde L102-126,
  konsekvens L146-179, värdplats L181-200, transportsäkerhet
  L287-290).
- Events:
  [översikt](https://modelcontextprotocol.io/extensions/events/overview) och
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introduktion L11-17, reservlösning L78, avläsningsmarkör L281, luckor L689,
  obetrodda nyttolaster L823-831, auktorisering L837-843).
- Leverantörsskills:
  [Använda skills med Microsoft Foundry-agenter (förhandsversion)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Om den funktionen kan använda MCP-tillhandahållna skills är OBEKRÄFTAT.
- SDK-stöd: en sökning i det installerade `mcp==2.3.0` paketet efter metod-
  namnen och tilläggsidentifierarna ovan gav inga träffar.

Gå tillbaka till [labbet](README.md) eller till [bidrag från communityn](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->