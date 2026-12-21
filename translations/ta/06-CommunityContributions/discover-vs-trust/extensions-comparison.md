# Skills, Server Cards மற்றும் Events ஆகியவற்றை ஒப்பிடுதல்

> இந்தப் பாடம் இலக்காகக் கொண்டது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards மற்றும் Events ஆகியவை அதிகாரப்பூர்வ MCP நீட்டிப்புகள். இம்மூன்றும்
இல் **பீட்டா**: "உண்மையான பயன்பாட்டை வரவேற்கிறோம். முறிவை ஏற்படுத்தும் மாற்றங்கள் ஆவணப்படுத்தப்படும்.” இவற்றில் ஒவ்வொன்றையும்
அது அல்லாத ஒன்றாக எளிதில் தவறாகக் கருதலாம்; இவற்றில் எதுவும்
எதையும் செய்ய அனுமதி அளிப்பதில்லை. ஒவ்வொன்றும் எதைத் தரப்படுத்துகிறது, அதன் செயல்முறை
எவ்வாறு செயல்படுகிறது, அது எதை நிரூபிக்காது என்பதை இந்தப் பக்கம் விளக்குகிறது.

ஒரு விடுதியை நினைத்துப் பாருங்கள். வரவேற்பறை உங்களிடம் கொடுக்கும், அந்த
வரவேற்பறையின் முத்திரையைக் கொண்ட அச்சிடப்பட்ட நடைமுறைதான் Skill. Server Card என்பது
வெளியே இருக்கும் அறிவிப்புப் பலகை. பொட்டலம் வந்ததும் உங்கள் அறைக்கு வரவேற்பறை அழைக்கும் தொலைபேசி அழைப்புதான் Event. அந்த
நடைமுறையைப் பின்பற்றும் முன் நீங்கள் படிப்பீர்கள்; அறிவிப்புப் பலகையையும் வரவேற்பறையில்
இருப்பவரையும் ஒப்பிட்டுப் பார்ப்பீர்கள்; பொட்டலத்தைப் பெறக் கீழே செல்வதா என்பதை இன்னும் நீங்களே முடிவு செய்வீர்கள்.

நீட்டிப்புகள் இயல்பாகவே முடக்கப்பட்டிருக்கும். ஒரு server நீட்டிப்பை
`server/discover`இல் விளம்பரப்படுத்துகிறது; வாடிக்கையாளர் அதற்குத் தேர்வுசெய்து ஒப்புதல் அளித்துப் அந்த
விளம்பரத்தைப் பார்த்த பிறகே அதைப் பயன்படுத்துகிறார். இந்த ஆய்வகம் பயன்படுத்தும் Python SDK-இல், `mcp==2.3.0`உள்ளமைக்கப்பட்ட
இந்த மூன்றில் எதற்கும் ஆதரவு இல்லை: அதன் மூலக் குறியீட்டைத் தேடினால் `skills/list`,
`skills/get`, `events/list`, `events/poll`அல்லது `server-card`எதுவும் கிடைக்காது. அதனால்தான்
இந்தப் பக்கத்தின் இயக்கக்கூடிய ஒரே பகுதி Server Card-க்கான விருப்பப் பயிற்சி; அதை ஆய்வகம்
கைமுறையாகச் செயல்படுத்துகிறது.

## ஒரு பார்வையில்

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **நீட்டிப்பு** | `io.modelcontextprotocol/skills` | MCP Server Card, ஊடக வகை `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **நிலை** | பீட்டா, இலக்கு இன்னும் அறிவிக்கப்படவில்லை | பீட்டா, இலக்கு இன்னும் அறிவிக்கப்படவில்லை | பீட்டா, இலக்கு இன்னும் அறிவிக்கப்படவில்லை |
| **நீட்டிப்புகளின் மேலோட்டப் பக்கத்தில் பீட்டா குறிப்பு,** | 2026-10-29 (விவரக்குறிப்பும் அன்று `specification/beta/` அந்த நாளுக்கு மாற்றப்பட்டதால்) | 2026-10-29 | 2026-11-20 (விவரக்குறிப்பு 2026-11-19 அன்று பீட்டா நிலையில் சேர்க்கப்பட்டது) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), இறுதியானது. 2026-04-23 அன்று திறக்கப்பட்டு, 2026-09-13 அன்று இணைக்கப்பட்டது. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), இறுதியானது. 2026-01-21 அன்று திறக்கப்பட்டு, 2026-10-06 அன்று இணைக்கப்பட்டது. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), இறுதியானது. 2026-10-05 அன்று திறக்கப்பட்டு, 2026-11-19 அன்று இணைக்கப்பட்டது. |
| **இது தரப்படுத்துவது** | MCP வழியாக Agent Skills வழங்குதல்: `skills/list`, `skills/get`, விருப்பமான `resources/directory/read`மற்றும் frontmatter உடன் கூடிய skill பதிவு, அத்துடன் கோப்புகளின் digest-களைக் கொண்ட manifest. கோப்புகள் இதைப் பயன்படுத்திப் படிக்கப்படுகின்றன `resources/read`. | இணைப்பதற்கு முன் ஒரு server-இன் அடையாளம் மற்றும் இணைப்பு விவரங்களை விளக்கும் JSON ஆவணம்; AI Catalog மூலம் இதைக் கண்டறியலாம் `/.well-known/ai-catalog.json` | மேல்நிலை நிகழ்வுகளுக்கான சந்தா, வாதங்களுடன்: `events/list`, பின்னர் poll (`events/poll`), push (`events/stream`)அல்லது webhook (`events/subscribe`) மீண்டும் தொடரக்கூடிய cursor உடன் வழங்குதல் |
| **யார் வழங்குகிறார்கள்** | உங்கள் MCP இணைப்பு வழியாக இணைக்கப்பட்ட MCP server | ஒரு HTTP origin-இல் server-ஐ இயக்குபவர். ஒரு catalog, பிற domain-களில் உள்ள cards-ஐச் சுட்டிக்காட்டலாம். | அஞ்சல் அல்லது சம்பவங்கள் போன்ற மேல்நிலை அமைப்புடன் இணைப்பை ஏற்படுத்தும் MCP server |
| **நீங்கள் எப்போது படிப்பீர்கள்** | பிறகு `server/discover` நீட்டிப்பை விளம்பரப்படுத்துகிறது; host அதன் skill பட்டியலை உருவாக்கும்போது அல்லது model அல்லது பயனர் ஒரு skill-ஐத் தேர்ந்தெடுக்கும்போது | தொலைநிலை HTTP server-உடன் இணைவதற்கு முன்; எடுத்துக்காட்டாக, இணைப்பை அமைப்பதற்காக | பிறகு `server/discover` நீட்டிப்பை விளம்பரப்படுத்துகிறது; நீங்கள் சந்தா செலுத்தும்போதும் ஒவ்வொரு நிகழ்வும் வரும்போதும் |
| **இது எதை நிரூபிக்காது** | அந்த skill பாதுகாப்பானது அல்லது நீங்கள் நினைக்கும் நபரால் எழுதப்பட்டது என்பதை இது நிரூபிக்காது. கோப்பு பதிவுடன் பொருந்துகிறது என்பதை digest-கள் நிரூபிக்கின்றன; ஆனால் அவற்றில் எதுவும் நம்பகமானது என்பதை அல்ல. Skill பெயர் ஆசிரியர் உரிமையையோ அங்கீகாரத்தையோ குறிக்காது. | அதிகாரபூர்வமான எதையும் இது நிரூபிக்காது. பாதுகாப்பு அல்லது அணுகல்-கட்டுப்பாட்டு முடிவுகளுக்கு card உள்ளடக்கத்தை அதிகாரபூர்வமானதாக வாடிக்கையாளர்கள் கருதக்கூடாது. ஒவ்வொரு பயனருக்கும் நீட்டிப்பு ஆதரவு மாறுபடலாம். ஒரு card கருவிகளின் பட்டியலைக் கொண்டிருக்காது. | தரவு உண்மையானது அல்லது பாதுகாப்பானது என்பதை இது நிரூபிக்காது. கருவி முடிவுகளைப் போலவே தரவும் நம்பத்தகாதது. ஒரு நிகழ்வைப் பெறுவது agent செயல்படுவதற்கு ஒருபோதும் அனுமதி அளிக்காது. |
| **இதற்கு இணையானதல்ல** | போன்ற விற்பனையாளர் Skills, [Microsoft Foundry agents-இல் உள்ள (முன்னோட்டம்)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), அவற்றை அந்தத் தயாரிப்புக்குள் நீங்களே எழுதி பதிப்பிடுகிறீர்கள். MCP வழங்கும் skill-ஐப் போல நடிக்க host-கள் அனுமதிக்கக்கூடாத உள்ளூர் கோப்பு முறைமை Skills. Model-க்கு அறிவுறுத்துவதற்குப் பதிலாக server-இல் இயங்கும் கருவி. | ஒரு registry `server.json`, அங்கீகரிக்கப்பட்ட namespace-இன் கீழ் வெளியீட்டாளர் MCP Registry-க்கு சமர்ப்பிப்பது. `server/discover`, இது நேரடியாகவும் ஒவ்வொரு இணைப்புக்கும் உரியதாகவும் இருக்கும். நீங்கள் அழைக்க அனுமதிக்கப்பட்ட கருவிகளின் ஒவ்வொரு பயனருக்குமான catalog. | `notifications/tools/list_changed` மேலும் மற்ற `list_changed` குடும்பத்தைச் சேர்ந்தவை; அவை பட்டியல் மாறியதை மட்டுமே தெரிவிக்கும், வாதங்கள், தரவு அல்லது cursor எதையும் கொண்டிருக்காது. `notifications/resources/updated`. வாடிக்கையாளர் தானாகத் தொடங்கிய செயல்பாட்டைக் கண்காணிக்கும் Tasks. |
| **இந்த ஆய்வகத்தில் ஆதரவு `mcp==2.3.0`** | எதுவுமில்லை | எதுவுமில்லை. இந்த ஆய்வகம் தனிப்பயன் குறியீட்டைப் பயன்படுத்தி cards-ஐப் பெற்று சரிபார்க்கிறது. | எதுவுமில்லை |
| **இந்த ஆய்வகத்தில்** | இங்கே ஒப்பிடப்படுகிறது; இயக்கப்படவில்லை | இது [பீட்டா விருப்பப் பயிற்சி](README.md#elective-check-a-server-card-against-serverdiscover) | இங்கே ஒப்பிடப்படுகிறது; இயக்கப்படவில்லை |

registry பட்டியல், Server Card, `server/discover`மற்றும் `tools/list`
ஆகியவற்றை அருகருகே பார்க்க, இதைப் பாருங்கள்:
[server-ஐ அறிந்துகொள்வதற்கான நான்கு வழிகள்](README.md#four-ways-to-learn-about-a-server).

## Origin-க்கு கட்டுப்பட்ட Skills கண்டறிதல்

ஒரு skill-இன் அடையாளம் என்பது, அதை வழங்கிய server-க்கு host கொடுத்த பெயரும் அதன் URI-யும் சேர்ந்த
இணையாகும். இரண்டு server-களும்
`skill://refunds/SKILL.md`ஐ வழங்கலாம்; அவை ஒன்றுக்கொன்று தொடர்பில்லாத இரண்டு Skills ஆகும்.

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

1. server அறிவிக்கிறது `resources` மற்றும் `io.modelcontextprotocol/skills` இல்
   `server/discover`எனவும் `skills/list` எனவும் வாடிக்கையாளர்கள் அழைப்பது `skills/get` அந்த அறிவிப்பைப்
   பார்த்த பிறகே.
2. `skills/list` ஒவ்வொரு skill-இன் frontmatter-ஐயும், அதன் கோப்புகள் அனைத்தையும் SHA-256 digest-கள் மற்றும் அளவுகளுடன் கொண்ட முழுமையான manifest-ஐயும் வழங்குகிறது. host-இடம் URI மட்டுமே இருக்கும்போது,
   அந்த ஒரு பதிவை வழங்குகிறது. தெரியாத URI ஒன்று
   `skills/get` ஐ வழங்கும். `-32602`.
3. host பட்டியலிடப்பட்ட கோப்பைப் படிக்கும்போது, அதன் அளவையும் digest-ஐயும் கட்டாயம் சரிபார்க்க வேண்டும்; பொருந்தாத உள்ளடக்கத்தைப்
   பயன்படுத்தக்கூடாது. மேலும் frontmatter-ஐப் பதிவுடன் ஒப்பிட்டுப் பார்க்க வேண்டும்.
   `SKILL.md` பதிவுடன்
4. பொருந்தாத உள்ளடக்கத்தைப் பயன்படுத்தக்கூடாது. மேலும் frontmatter-ஐப் பதிவுடன் ஒப்பிட்டுப் பார்க்க வேண்டும்.
   மாதிரியின் சூழலுக்குள் skill உள்ளடக்கம் நுழையும் இடத்திலேயே, அது வந்த server-ஐ host-கள் கட்டாயம் குறிக்க வேண்டும்; server-களை host ஒதுக்கிய பெயரால் அடையாளம் காண வேண்டும்,
   இதனால் அல்ல `serverInfo.name`.
5. ஒரு ஒப்புதலை host சேமித்தால், பதிவிலுள்ள ஒவ்வொரு `uri` மற்றும்
   `digest` உடனும் அதை இணைக்க வேண்டும். தொகுப்பு வேறுபட்டால் அந்த ஒப்புதல் ரத்தாகும்; மேலும் ஏற்றுவதற்கு அல்லது செயல்படுத்துவதற்கு முன்
   host மீண்டும் கேட்க வேண்டும்.

கண்டறிதல் என்பது அனுமதி அல்ல. Skill உள்ளடக்கத்தை நம்பத்தகாத உள்ளீடாக host-கள் கருத வேண்டும்;
அதை மற்ற சூழல் தகவல்களைவிட உயர்ந்த அதிகாரமாகக் கருதக்கூடாது. Host பக்கக் குறியீடு
செயல்படுத்துவதற்கும், `allowed-tools` புலத்துக்கும் ஒவ்வொரு skill-க்குமான வெளிப்படையான ஒப்புதல் தேவை. இந்த
விவரக்குறிப்பு, ஒப்புதல் கிடைக்கும் வரை ஏற்றுதலையே host-கள் தடுக்க அனுமதிக்கிறது; இந்த ஆய்வகத்தின் நடைமுறை
அவ்வாறு செய்வதும், manifest மாறும் ஒவ்வொரு முறையும் மீண்டும் கேட்பதுமாகும்.

இந்த [Skills விருப்பப் பயிற்சி](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ஒவ்வொரு எண்ணிடப்பட்ட படியையும் பதிவு செய்யப்பட்ட snapshot-களுடன் சோதிக்கிறது
`SkillsElectiveTests` இல்
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
இந்த ஆய்வகத்தில் இயங்கும் `skills/list` server இல்லை.

## பொதுவில் கிடைக்கும் Server Card-ஐப் பெறுதல்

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

1. domain மட்டத்திலான கண்டறிதலைச் செய்யும் வாடிக்கையாளர்கள் இதை முயற்சிக்க வேண்டும்:
   `/.well-known/ai-catalog.json`.
2. ஒரு Server Card பதிவில் கட்டாயம் ஒரு `identifier`இருக்க வேண்டும்; ஒரு `type` இன்
   `application/mcp-server-card+json`இரண்டும் இருக்கக்கூடாது; இவற்றில் சரியாக ஒன்று இருக்க வேண்டும்: `url` அல்லது `data`.
3. வாடிக்கையாளர் அனுப்ப வேண்டும் `Accept: application/mcp-server-card+json` அது
   card-ஐப் பெறும்போது. ஒரு server தனது card-ஐ இங்கு வைத்திருக்கலாம்:
   `<streamable-http-url>/server-card`.
4. உற்பத்திச் சூழலில் hosted card-கள் HTTPS-ஐப் பயன்படுத்த வேண்டும். HTTP என்பது உள்ளூர் உருவாக்கத்திற்கானது
   மட்டுமே; அதனால்தான் இந்த விருப்பப் பயிற்சி `127.0.0.1`.
5. இல் தொடர்கிறது. வாடிக்கையாளர்கள் card-இன் கூற்றுகளை நேரடி இணைப்புடன் சரிபார்த்து, அவை
   வேறுபடும்போது இயக்கநேர மதிப்புகளுக்கு முன்னுரிமை அளிக்க வேண்டும். பாதுகாப்பு அல்லது அணுகல்-கட்டுப்பாட்டு முடிவுகளுக்கு card
   உள்ளடக்கத்தை அதிகாரபூர்வமானதாக வாடிக்கையாளர்கள் கருதக்கூடாது.

கண்டறிதல் என்பது அனுமதி அல்ல. ஒரு card என்பது பொதுவில் கிடைக்கும் முன்கூட்டிய விளக்கம். அது
கருவிகளின் பட்டியலைத் தருவதில்லை, ஒவ்வொரு பயனருக்கும் உரியதல்ல; நீட்டிப்பு ஆதரவு
இல் பேச்சுவார்த்தை மூலம் ஒப்புக்கொள்ளப்படுகிறது `server/discover`.

## மேல்நிலை Events வழங்குதல்

இந்த வரிசை poll வழி வழங்கலைக் காட்டுகிறது. Push மற்றும் webhook-ம் அதே
நிகழ்வு வடிவத்தை வழங்குகின்றன.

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

1. வாடிக்கையாளர் அனுப்பக்கூடாது `events/*` நீட்டிப்பை
   விளம்பரப்படுத்தாத server-க்கு கோரிக்கைகள்.
2. `events/list` ஒவ்வொரு நிகழ்வு வகையையும் விவரிக்கிறது. வாடிக்கையாளர் பெயர்
   மற்றும் வாதங்களுடன் சந்தா செலுத்துகிறார்; ஒரு `null` cursor என்பது “இப்போதிலிருந்து தொடங்கு” என்பதைக் குறிக்கிறது.
3. ஒவ்வொரு நிகழ்வும் `{eventId, name, timestamp, data, cursor}`ஆகும். வாடிக்கையாளர்
   cursor-ஐச் சேமித்து, அதிலிருந்து மீண்டும் தொடர்கிறார்.
4. `truncated: true` என்பது நிகழ்வுகள் தவறவிடப்பட்டிருக்கலாம் என்பதைக் குறிக்கிறது. வாடிக்கையாளர்கள்
   அதை இடைவெளியாகக் கருதி, புதிய cursor-ஐச் சேமிக்க வேண்டும்.
5. தரவு, கருவி முடிவுகளைப் போலவே எச்சரிக்கையுடன் கையாளப்பட வேண்டும்; மேலும்
   மாதிரியை அடைவதற்கு முன் வாடிக்கையாளர்கள் அதைச் சுத்திகரிக்கவோ sandbox-இல் இயக்கவோ வேண்டும்.

கண்டறிதல் என்பது அனுமதி அல்ல. ஒரு நிகழ்வைப் பெறுவது agent
செயல்படுவதற்கு அனுமதி அளிக்காது. அதன் தொடர்ச்சியான கருவி அழைப்புகள் வழக்கமான MCP அங்கீகார முறையைக் கடைப்பிடிக்கும்; இந்த ஆய்வகத்தைப் போன்ற
host-இல், அதே கருவி ஒப்புதல் தடையையும் கடைப்பிடிக்கும்.

> [!NOTE]
> இந்த மூன்று செயல்முறைகளும் பீட்டா நிலையிலும் விருப்பமானவையும் ஆகும். ஆய்வகத்தை முடிக்க இவை தேவையில்லை. எதையும் உருவாக்குவதற்கு முன், தற்போதைய நிலையை
> பார்க்கவும்: [நீட்டிப்புகளின் மேலோட்டப் பக்கம்](https://modelcontextprotocol.io/extensions/overview)
> .

## மூல ஆதாரத் தகவல்

நிலைகளும் அவற்றின் தேதிகளும்:

- [நீட்டிப்புகளின் மேலோட்டப் பக்கம்](https://modelcontextprotocol.io/extensions/overview),
  ஒவ்வொரு நிலைக் குறிப்புக்கும் பீட்டா விளக்கத்திற்குமான ஆதாரம். அதன் வரலாற்றில்
  `modelcontextprotocol/modelcontextprotocol` குறிப்பிடப்பட்டுள்ள தேதிகள்:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills மற்றும் Server
  Cards) மற்றும் `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Skills விவரக்குறிப்பை specification/பீட்டா/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Events நீட்டிப்பு விவரக்குறிப்பை பீட்டா நிலையில் சேர்த்தல்”, 2026-11-19.
- SEP pull request தேதிகள் GitHub-இலிருந்து பெறப்பட்டவை:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  மற்றும் [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

செயல்முறைகளும் விதிகளும்:

- Skills:
  [மேலோட்டம்](https://modelcontextprotocol.io/extensions/skills/overview) மற்றும்
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (திறன் பேச்சுவார்த்தை L35-67, skill URI-கள் L196-205, ஒருமைப்பாடு L476-512,
  பாதுகாப்பு சார்ந்த பரிசீலனைகள் L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) மற்றும்
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31, catalog பதிவுகள் L33-43, வாடிக்கையாளர் செயல்முறை L102-126,
  ஒத்திசைவு L146-179, hosted இடம் L181-200, போக்குவரத்துப் பாதுகாப்பு
  L287-290).
- Events:
  [மேலோட்டம்](https://modelcontextprotocol.io/extensions/events/overview) மற்றும்
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (அறிமுகம் L11-17, மாற்று வழி L78, poll cursor L281, இடைவெளிகள் L689,
  நம்பத்தகாத தரவுகள் L823-831, அங்கீகாரம் L837-843).
- விற்பனையாளர் Skills:
  [Microsoft Foundry agents உடன் Skills-ஐப் பயன்படுத்துதல் (முன்னோட்டம்)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  அந்த அம்சம் MCP வழங்கும் Skills-ஐப் பயன்படுத்த முடியுமா என்பது சரிபார்க்கப்படவில்லை.
- SDK ஆதரவு: நிறுவப்பட்ட `mcp==2.3.0` தொகுப்பில் மேலே உள்ள method
  பெயர்களையும் நீட்டிப்பு அடையாளங்களையும் தேடியதில் பொருத்தங்கள் எதுவும் கிடைக்கவில்லை.

திரும்பிச் செல்லவும்: [ஆய்வகம்](README.md) அல்லது [சமூகப் பங்களிப்புகள்](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->