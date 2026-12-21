# Oude-peer-oefening in TypeScript

> Deze les richt zich op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit is de TypeScript-versie van de oude-peer/oefening van de les met moderne peers.
Je verbindt de officiële TypeScript-client met dezelfde vastgezette peers die de
[Python-oplossing](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) gebruikt, en bewijst aan de hand van de wire-data welke protocol
revisie is uitgevoerd. De tests laten zien waar SDK 2.4.0 terugvalt op 2025-11-25, waar
deze weigert, en hoe je een stille downgrade laat mislukken.

Lees eerst de [les](../../README.md) en de
[TypeScript-migratiekaart](../../cards/typescript.md) . Deze leggen de
regels uit die deze testsuite controleert.

## Wat je nodig hebt

- Node.js 26.14.0.
- Python 3.10 of hoger op je `PATH` als `python`. De peers gebruiken alleen de
  Python-standaardbibliotheek, dus je hoeft er niets voor te installeren. Als je
  interpreter `python3`, stel dan `PYTHON=python3` in voordat je de
  tests uitvoert.

De client is `@modelcontextprotocol/client` vastgezet op 2.4.0. TypeScript is
vastgezet op 6.0.3 en `@types/node` op 26.0.0. De `cross-spawn` override zet
de upstream releasecommit van 7.1.1 vast volgens `f408280b07671b1c24d22c7282259016da80403a`,
dezelfde repositoryconventie die de [stateless core-oplossing](../../../17-stateless-core/solution/typescript/README.md)
gebruikt. npm controleert de archiefintegriteit van het lockbestand.

## De tests uitvoeren

Voer vanuit deze map uit:

```powershell
npm ci
npm run build
npm test
```

Verwacht `tests 30`, `pass 30` en `fail 0` binnen 15 seconden. Elke test
start een eigen peerproces en stopt dit wanneer de test is afgelopen.

## Hoe de testsuite werkt

De tests bevatten geen MCP-server. Ze starten de Python-peers vanuit
`../python` met `python <peer>.py`:

| Peer | Wat het is |
| --- | --- |
| `auth_error_peer.py` | Een strikte stdio-server voor 2026-07-28. `get_forecast` vereist `WEATHER_TOKEN=let-me-in`, anders retourneert deze `-32010`. Deze beantwoordt `initialize` met `-32022`. |
| `legacy_peer.py` | Een vastgezette stdio-server voor 2025-11-25. `--discover-error` bepaalt hoe deze antwoordt `server/discover`. |
| `broken_peer.py` | Een niet-actieve peer die stil blijft of onzin schrijft. |
| `http_peer.py` | Een vastgezette Streamable HTTP-server voor 2025-11-25 die antwoordt `server/discover` met 400, 401 of 403. |

De helpers in `src` doen het werk van het lab:

- `trace.ts` registreert elk JSON-RPC-bericht, via stdio (`recordTransport`) of
  HTTP (`recordingFetch`). `proveRevision()` bepaalt uitsluitend op basis van de trace
  welke revisie is uitgevoerd. `requireModern()` geeft een fout `SilentDowngradeError` tenzij
  de trace een geslaagde `server/discover` laat zien en elk later verzoek
  bevatte `2026-07-28` in `_meta`. Gebruik dit als CI-controle.
- `peers.ts` start de peers. `InPlaceStdioClientTransport` is een lege
  subklasse van `StdioClientTransport`. SDK 2.4.0 voert de stdio-probe alleen voor de basisklasse uit in een
  kortlevend siblingproces. De subklasse houdt de probe daarom in het proces van de sessie, zodat de trace deze kan zien.
  de probe in het proces van de sessie, zodat de trace deze kan zien.
- `outcomes.ts` meldt `unsupported` wanneer de peer geen
  mogelijkheid aankondigt of geen tool vermeldt, zonder het verzoek te versturen. Deze meldt
  `failed` wanneer een verzoek is verstuurd en is mislukt.
- `policy.ts` bevat de toestemmingsregel van het lab, beschreven in
  [Waargenomen SDK-gedrag](#observed-sdk-behavior).

## Wat elke test bewijst

Testnamen worden weergegeven als `suite > test`.

| Test | Wat deze bewijst | Regel |
| --- | --- | --- |
| een peer voor 2026-07-28 in de automatische modus > detecteert 2026-07-28, verstuurt nooit initialize en krijgt schema-geldige gestructureerde inhoud | `mode: 'auto'` levert `getProtocolEra() === 'modern'` en `2026-07-28`. De trace is `server/discover`, `tools/list`, `tools/call`, elk verzoek bevat `2026-07-28` in `_meta`, en `requireModern()` slaagt. | stdio: een client voor beide protocolgeneraties "**MOET** met `server/discover` proberen te onderhandelen voordat een ander verzoek wordt verstuurd" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| een peer voor 2026-07-28 in de automatische modus > voert de probe uit in een siblingproces met de basisklasse StdioClientTransport, waardoor de sessietrace de protocolgeneratie niet kan aantonen | Met de basisklasse `StdioClientTransport`begint de sessietrace bij `tools/list`, dus `proveRevision()` zegt `unproven` en `requireModern()` geeft een fout, hoewel `getProtocolEra()` zegt `modern`. | Oefening: bewijs de protocolgeneratie aan de hand van opgenomen wire-data |
| een peer voor 2025-11-25 in de automatische modus > valt terug op initialize wanneer server/discover de fout method-not-found, invalid-params, een implementatiegedefinieerde fout of een leeg resultaat oplevert (4 tests) | `-32601`, `-32602`, `-32000` en een leeg resultaat vallen allemaal terug op `initialize` bij `2025-11-25`. De aanroep werkt nog steeds en `requireModern()` geeft een fout. | stdio: "De terugval **MAG NIET** afhankelijk zijn van één specifieke foutcode" |
| een peer voor 2025-11-25 in de automatische modus > toont initialize, maar niet de probe wanneer de basisklasse StdioClientTransport de probe uitvoert in een siblingproces | Met de probe in het siblingproces toont de sessietrace `initialize` en `notifications/initialized` en geen `server/discover`. | Oefening, zoals hierboven |
| een stille downgrade mislukt > de pinningsmodus weigert een peer voor 2025-11-25 vóór initialize | `{ pin: '2026-07-28' }` weigert met `SdkError` code `EraNegotiationFailed`. Alleen `server/discover` is verstuurd. | [Versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): moderne client tegen een oude server: "Bij stdio **MOETEN** clients `server/discover` eerst versturen om deterministisch te mislukken" |
| een stille downgrade mislukt > de pinningsmodus met een probe in een siblingproces start nooit het eigen proces van de sessie | Met de probe in het siblingproces mislukt de pinningsmodus voordat het sessieproces iets verstuurt. | Versiebeheer, zoals hierboven |
| een stille downgrade mislukt > de standaardmodus gebruikt 2025-11-25 zonder probe, en de tracecontrole vangt dit op | De standaardmodus (`'legacy'`) stuurt `initialize` eerst, maakt verbinding met `2025-11-25`en de aanroep werkt. Alleen `requireModern()` merkt dit op. | Oefening: de tracecontrole van het lab |
| een stille downgrade mislukt > de standaardmodus mislukt luidruchtig bij een peer die alleen 2026-07-28 ondersteunt | De strikte peer weigert `initialize` met `UnsupportedProtocolVersionError` (`-32022`) en `supported: ['2026-07-28']`, dus `connect()` weigert. | [Versiebeheer](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): een oude client tegen een moderne server mislukt, en de foutcode is implementatiegedefinieerd. Een server die alleen moderne versies ondersteunt "**MOET** de protocolversies vermelden die deze ondersteunt in elke foutmelding die deze retourneert voor een `initialize` verzoek" |
| een peer die nooit op de probe antwoordt > wordt bij stdio na de time-out van 500 ms voor de probe in de automatische modus als oud beschouwd | Geen antwoord binnen `probe.timeoutMs` valt terug op `initialize`. | stdio: "reageert niet binnen een redelijke time-out: de server is oud" |
| een peer die nooit op de probe antwoordt > mislukt in de pinningsmodus in plaats van terug te vallen | Dezelfde stilte leidt in de pinningsmodus tot een weigering met `EraNegotiationFailed` . | Versiebeheer, zoals hierboven: deterministisch mislukken |
| een peer die nooit op de probe antwoordt > mislukt binnen de limiet wanneer de peer niet actief is (stil is of onzin stuurt) | Een niet-actieve peer wordt geweigerd met `SdkError` code `RequestTimeout` binnen de time-outs voor de probe en het verzoek. De trace blijft `unproven`. | Oefening: begrens elke wachttijd |
| auth selecteert nooit een protocolgeneratie via Streamable HTTP > een 401 op de probe leidt tot een afwijzing van de verbinding() en verstuurt nooit initialize | Een 401 wordt geweigerd met `SdkHttpError` code `ClientHttpAuthentication`, status 401. De probe is de enige HTTP-uitwisseling. | Oefening: 401 en 403 zijn afkomstig van [autorisatie](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), niet van versiebeheer |
| auth selecteert nooit een protocolgeneratie via Streamable HTTP > een 403 met insufficient_scope wordt doorgegeven als InsufficientScopeError en verstuurt nooit initialize | Een 403 met `WWW-Authenticate: Bearer error="insufficient_scope"` wordt geweigerd met `InsufficientScopeError`, wat geen `SdkError`is. Geen `initialize`. | Hetzelfde als hierboven |
| auth selecteert nooit een protocolgeneratie via Streamable HTTP > een kale 403 op de probe wordt geweigerd met ClientHttpForbidden | Een 403 zonder die header wordt geweigerd met `SdkHttpError` code `ClientHttpForbidden`. De test beantwoordt de probe met een lokale `fetch` stub. | Hetzelfde als hierboven |
| een storing is geen bewijs voor een protocolgeneratie via Streamable HTTP > een 500 op de probe wordt geweigerd met EraNegotiationFailed | Een 500 wordt geweigerd met `SdkHttpError` code `EraNegotiationFailed`, status 500. Gebruikt een stub. | Oefening: een storing is geen bewijs voor een protocolgeneratie |
| een storing is geen bewijs voor een protocolgeneratie via Streamable HTTP > geen antwoord binnen de time-out van de probe wordt geweigerd met RequestTimeout | Een vastgelopen probe wordt geweigerd met `SdkError` code `RequestTimeout` via HTTP. Er wordt niet teruggevallen. Gebruikt een stub. | Hetzelfde als hierboven |
| een lege 400 op de probe > valt in de automatische modus terug op 2025-11-25 | Een lege 400 leidt tot terugval op `initialize`, waarna `tools/list` en `tools/call` werken. | Streamable HTTP: bij een 400 "**MOET** de client de hoofdtekst van het antwoord inspecteren"; een lege hoofdtekst betekent "terugvallen op `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| een lege 400 op de probe > mislukt in de pinningsmodus in plaats van terug te vallen | Dezelfde 400 wordt in de pinningsmodus geweigerd met `EraNegotiationFailed` . | Hetzelfde als hierboven |
| niet-ondersteund is niet hetzelfde als mislukt > meldt een ontbrekende mogelijkheid en een ontbrekende tool als niet-ondersteund, zonder deze te versturen | `resources` en `get_alerts` zijn `unsupported`. Noch `resources/list` noch `tools/call` wordt verstuurd. | Oefening: niet-ondersteund en mislukt vereisen verschillende oplossingen |
| een toestemmingsfout is een mislukking, nooit een downgrade > een geweigerde tools/aanroep is mislukt en de sessie blijft op 2026-07-28 | `-32010` bij `tools/call` is `failed`, de protocolgeneratie blijft `modern`, en er wordt geen `initialize` verstuurd. Met het token is de aanroep `ok`. | Oefening: herstel de inloggegevens, downgrade nooit |
| een toestemmingsfout is een mislukking, nooit een downgrade > de automatische modus van SDK 2.4.0 leest een geweigerde stdio-probe als een oude server en verstuurt initialize | Met `--guard-discover`krijgt de probe `-32010`, en `'auto'` verstuurd `initialize` toch. Legt SDK-gedrag vast. | stdio, letterlijk genomen: "elke andere fout ... betekent dat de server oud is" |
| een toestemmingsfout is een mislukking, nooit een downgrade > de controle van het lab stopt een geweigerde stdio-probe voordat initialize wordt verstuurd | `refusePermissionFallback()` weigert `connect()` met `PermissionDeniedError` voordat `initialize` wordt verstuurd. | Oefening: de bewuste afwijking van het lab van de letterlijke tekst |
| een toestemmingsfout is een mislukking, nooit een downgrade > ook de pinningsmodus stopt een geweigerde stdio-probe voordat initialize wordt verstuurd | De pinningsmodus weigert met `EraNegotiationFailed`, en alleen `server/discover` is verstuurd. | Versiebeheer, zoals hierboven: deterministisch mislukken |
| gestructureerde inhoud die niet voldoet aan het uitvoerschema > wordt door de client afgewezen en als mislukt gerapporteerd (modern, legacy) | Met `--bad-output`, `callTool()` gooit `ProtocolError` `-32602` "Gestructureerde inhoud komt niet overeen met het uitvoerschema van de tool", in beide tijdperken. De ongeldige inhoud staat op de wire, dus de tool is wel uitgevoerd. | [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): Servers **MOETEN** gestructureerde resultaten leveren die aan dit schema voldoen" en "Clients **BEHOREN** gestructureerde resultaten aan dit schema te toetsen" |
| gestructureerde inhoud die niet voldoet aan het uitvoerschema > wordt niet gecontroleerd door SDK 2.4.0 wanneer callTool() wordt aangeroepen vóór listTools() | Zonder een eerdere `listTools()`, `callTool()` retourneert de ongeldige inhoud zonder fout. Beschrijft het gedrag van de SDK. | Hetzelfde als hierboven |

## Waargenomen SDK-gedrag

Deze gegevens zijn afkomstig van testuitvoeringen op 2026-12-05 met SDK 2.4.0, Node.js 26.14.0
en Python 3.13.14 op Windows.

- **De stdio-probe draait in een nevenproces.** De basis
  `StdioClientTransport` probes in een tweede, kortlevend proces, dus je
  sessietrace toont nooit `server/discover`. Gebruik een subklasse, zoals
  `InPlaceStdioClientTransport`, als je de probe in dezelfde trace nodig hebt.
- **Authenticatie via HTTP bepaalt nooit een tijdperk.** Een 401 geeft
  `SdkHttpError(ClientHttpAuthentication)` en een kale 403 geeft
  `SdkHttpError(ClientHttpForbidden)`. Een 403 met
  `error="insufficient_scope"` geeft `InsufficientScopeError` in plaats daarvan: de
  scope-opwaarderingsroute van het transport gooit deze fout als je geen
  OAuth-provider hebt geconfigureerd, en de fout bereikt `connect()` ongewijzigd. Vang beide af als
  je 403 afhandelt. Python SDK 2.3.0 valt terug bij een kale 401; TypeScript SDK
  2.4.0 doet dat niet.
- **Een toestemmingsfout bij de stdio-probe bepaalt wel een tijdperk.** `'auto'`
  behandelt `-32010` net als elke andere niet-herkende fout en verzendt `initialize`.
  Dat volgt de letter van de stdio-regel, maar verbergt het echte probleem.
  Gebruik de vastzetmodus of een controle zoals `refusePermissionFallback()`.
- **Voor validatie van uitvoer is een opgewarmde cache nodig.** `callTool()` controleert
  `structuredContent` tegen de `outputSchema` die in de cache is opgeslagen door een eerdere
  `listTools()`, in beide tijdperken. Zonder die aanroep wordt de inhoud niet gevalideerd. Daarom
  wordt `tryTool()` eerst de lijst met tools opgehaald.
- **Een niet-werkende stdio-peer bereikt `initialize`.** Stilte bij de stdio-probe
  betekent legacy, dus `'auto'` verzendt `initialize` en loopt vervolgens vast met een time-out van
  `RequestTimeout`. Geef `{ timeout }` door aan `connect()` om die wachttijd te begrenzen.

## Niet behandeld

**NIET GEVERIFIEERD:**

- **Linux en macOS.** De testsuite is alleen op Windows uitgevoerd. De voorbeeld-CI voert deze uit op
  Linux, maar geen enkele CI-run heeft deze tot nu toe uitgevoerd.
- **De `-32022` corrigerende nieuwe poging.** controleert of een client
  het eenmaal opnieuw probeert met een gemeenschappelijke versie na `-32022`. Deze port doet dat niet, omdat
  hiervoor eerst een client nodig zou zijn die een onbekende versie aanbiedt. De optie van de SDK
  `supportedProtocolVersions` zou dit mogelijk kunnen maken, maar dat is niet getest.
- **`-32020` en `-32021` bij de probe.** Geen enkele vaste peer stuurt ze, dus de
  afhandeling ervan door de SDK is niet uitgevoerd.
- **Openbaar `npm ci`.** Het lockbestand vermeldt de interne npm-proxy die de
  andere vastgelegde lockbestanden gebruiken. `npm ci` van het openbare register is niet
  uitgevoerd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->