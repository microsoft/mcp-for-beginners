# Test av äldre peer i TypeScript

> Den här lektionen gäller [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här är TypeScript-versionen av lektionens övning med äldre peer och/modern peer.
Du ansluter den officiella TypeScript-klienten till samma frysta peers som
[Python-lösningen](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) använder och visar sedan med bevis från nätverkstrafiken vilken protokoll-
revision som kördes. Testerna visar var SDK 2.4.0 faller tillbaka till 2025-11-25, var
den vägrar och hur du får en tyst nedgradering att misslyckas.

Läs [lektionen](../../README.md) och
[migreringskortet för TypeScript](../../cards/typescript.md) först. De förklarar
reglerna som den här testsviten kontrollerar.

## Det här behöver du

- Node.js 26.14.0.
- Python 3.10 eller senare i din `PATH` as `python`. Peers använder bara
  Pythons standardbibliotek, så du behöver inte installera något för dem. Om din
  tolk heter `python3`, ange `PYTHON=python3` innan du kör
  testerna.

Klienten är `@modelcontextprotocol/client` låst till 2.4.0. TypeScript är
låst till 6.0.3 och `@types/node` till 26.0.0. Åsidosättningen `cross-spawn` låser
den uppströmsliggande utgåvans commit 7.1.1 till `f408280b07671b1c24d22c7282259016da80403a`,
samma konvention som lagret för [den tillståndslösa kärnlösningen](../../../17-stateless-core/solution/typescript/README.md)
använder. npm verifierar låsfilens arkivintegritet.

## Kör testerna

Från den här mappen:

```powershell
npm ci
npm run build
npm test
```

Räkna med `tests 30`, `pass 30` och `fail 0` på under 15 sekunder. Varje test
startar en egen peer-process och stoppar den när testet avslutas.

## Så fungerar testsviten

Testerna innehåller ingen MCP-server. De startar Python-peers från
`../python` med `python <peer>.py`:

| Peer | Vad den är |
| --- | --- |
| `auth_error_peer.py` | En strikt stdio-server för 2026-07-28. `get_forecast` kräver `WEATHER_TOKEN=let-me-in`, annars returnerar den `-32010`. Den svarar `initialize` med `-32022`. |
| `legacy_peer.py` | En fryst stdio-server för 2025-11-25. `--discover-error` väljer hur den svarar `server/discover`. |
| `broken_peer.py` | En död peer som är tyst eller skriver skräp. |
| `http_peer.py` | En fryst Streamable HTTP-server för 2025-11-25 som svarar `server/discover` med 400, 401 eller 403. |

Hjälpfunktionerna i `src` sköter labbarbetet:

- `trace.ts` registrerar alla JSON-RPC-meddelanden, över stdio (`recordTransport`) eller
  HTTP (`recordingFetch`). `proveRevision()` avgör enbart utifrån spårningen
  vilken revision som kördes. `requireModern()` kastar ett fel `SilentDowngradeError` om inte
  spårningen visar en lyckad `server/discover` och varje efterföljande begäran
  innehöll `2026-07-28` i `_meta`. Använd den som CI-skydd.
- `peers.ts` startar peers. `InPlaceStdioClientTransport` är en tom
  underklass till `StdioClientTransport`. SDK 2.4.0 kör stdio-sonderingen i en
  kortlivad syskonprocess endast för basklassen, så underklassen håller
  sonderingen i sessionens process, där spårningen kan se den.
- `outcomes.ts` rapporterar `unsupported` när peeren inte annonserar en
  funktion eller listar ett verktyg, utan att skicka begäran. Den rapporterar
  `failed` när en begäran skickades och misslyckades.
- `policy.ts` innehåller labbets behörighetsregel, som beskrivs i
  [Observerat SDK-beteende](#observed-sdk-behavior).

## Vad varje test visar

Testnamn visas som `suite > test`.

| Test | Vad det visar | Regel |
| --- | --- | --- |
| en peer för 2026-07-28 i automatiskt läge > identifierar 2026-07-28, skickar aldrig initialize och får schema-giltigt strukturerat innehåll | `mode: 'auto'` ger `getProtocolEra() === 'modern'` och `2026-07-28`. Spårningen är `server/discover`, `tools/list`, `tools/call`, varje begäran innehåller `2026-07-28` i `_meta`, och `requireModern()` godkänns. | stdio: en klient för två protokollversioner "**BÖR** sondera med `server/discover` innan någon annan begäran skickas” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| en peer för 2026-07-28 i automatiskt läge > sonderar i en syskonprocess med basklassens StdioClientTransport, så sessionsspårningen kan inte bevisa protokollversionen | Med basklassens `StdioClientTransport`börjar sessionsspårningen vid `tools/list`, så `proveRevision()` säger `unproven` och `requireModern()` kastar ett fel, trots att `getProtocolEra()` säger `modern`. | Övning: bevisa protokollversionen med en inspelad nätverksspårning |
| en peer för 2025-11-25 i automatiskt läge > faller tillbaka till initialize när serverns/discover ger method-not-found, invalid-params, ett implementeringsdefinierat eller tomt resultat (4 tester) | `-32601`, `-32602`, `-32000` och ett tomt resultat faller alla tillbaka till `initialize` vid `2025-11-25`. Anropet fungerar ändå, och `requireModern()` kastar ett fel. | stdio: ”Återgången **FÅR INTE** baseras på en enda specifik felkod” |
| en peer för 2025-11-25 i automatiskt läge > visar initialize men inte sonderingen när basklassens StdioClientTransport sonderar i en syskonprocess | Med sysk sonderingen visar sessionsspårningen `initialize` och `notifications/initialized` men inte `server/discover`. | Övning, som ovan |
| en tyst nedgradering misslyckas > låst läge vägrar en peer för 2025-11-25 före initialize | `{ pin: '2026-07-28' }` avvisar med `SdkError` koden `EraNegotiationFailed`. Endast `server/discover` skickades. | [Versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): modern klient mot äldre server: ”På stdio **BÖR** skicka `server/discover` först, så att felet blir deterministiskt” |
| en tyst nedgradering misslyckas > låst läge med en sysk sondering startar aldrig sessionens egen process | Med sysk sonderingen misslyckas låst läge innan sessionsprocessen skickar något. | Versionshantering, som ovan |
| en tyst nedgradering misslyckas > standardläget använder 2025-11-25 utan sondering, och spårningsvakten fångar det | Standardläget (`'legacy'`) skickar `initialize` först, ansluter med `2025-11-25`, och anropet fungerar. Endast `requireModern()` märker det. | Övning: labbets spårningsvakt |
| en tyst nedgradering misslyckas > standardläget misslyckas tydligt mot en peer som endast stöder 2026-07-28 | Den strikta peeren vägrar `initialize` med `UnsupportedProtocolVersionError` (`-32022`) och `supported: ['2026-07-28']`, så `connect()` avvisar. | [Versionshantering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): äldre klient mot modern server misslyckas, och felkoden är implementeringsdefinierad. En server som endast stöder moderna versioner "**BÖR** ange vilka protokollversioner den stöder i eventuella felmeddelanden som returneras till en `initialize` begäran” |
| en peer som aldrig svarar på sonderingen > räknas som äldre på stdio efter sonderingens tidsgräns på 500 ms i automatiskt läge | Om inget svar kommer inom `probe.timeoutMs` faller den tillbaka till `initialize`. | stdio: ”svarar inte inom en rimlig tidsgräns: servern är äldre” |
| en peer som aldrig svarar på sonderingen > misslyckas i låst läge i stället för att falla tillbaka | Samma tystnad leder till avvisning med `EraNegotiationFailed` i låst läge. | Versionshantering, som ovan: misslyckas deterministiskt |
| en peer som aldrig svarar på sonderingen > misslyckas inom tidsgränsen när peeren är död (tyst eller skickar skräp) | En död peer avvisas med `SdkError` koden `RequestTimeout` inom sonderingens och begärans tidsgränser. Spårningen förblir `unproven`. | Övning: sätt en tidsgräns för varje väntan |
| autentisering väljer aldrig protokollversion över Streamable HTTP > en 401 på sonderingen avvisar anslutningen() och skickar aldrig initialize | En 401 avvisas med `SdkHttpError` koden `ClientHttpAuthentication`, status 401. Den enda HTTP-kommunikationen är sonderingen. | Övning: 401 och 403 kommer från [auktorisering](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), inte versionshantering |
| autentisering väljer aldrig protokollversion över Streamable HTTP > en 403 med insufficient_scope ger InsufficientScopeError och skickar aldrig initialize | En 403 med `WWW-Authenticate: Bearer error="insufficient_scope"` avvisas med `InsufficientScopeError`, vilket inte är en `SdkError`. Ingen `initialize`. | Samma som ovan |
| autentisering väljer aldrig protokollversion över Streamable HTTP > en 403 utan ytterligare uppgifter på sonderingen avvisas med ClientHttpForbidden | En 403 utan den headern avvisas med `SdkHttpError` koden `ClientHttpForbidden`. Testet svarar på sonderingen med en lokal `fetch` stub. | Samma som ovan |
| ett avbrott är inte bevis på protokollversion över Streamable HTTP > en 500 på sonderingen avvisas med EraNegotiationFailed | En 500 avvisas med `SdkHttpError` koden `EraNegotiationFailed`, status 500. Använder en stub. | Övning: ett avbrott är inte bevis på protokollversion |
| ett avbrott är inte bevis på protokollversion över Streamable HTTP > inget svar inom sonderingens tidsgräns avvisas med RequestTimeout | En sondering som hänger sig avvisas med `SdkError` koden `RequestTimeout` över HTTP. Den faller inte tillbaka. Använder en stub. | Samma som ovan |
| en tom 400 på sonderingen > faller tillbaka till 2025-11-25 i automatiskt läge | En tom 400 faller tillbaka till `initialize`, sedan fungerar `tools/list` och `tools/call` . | Streamable HTTP: vid 400 "**BÖR** klienten granska svarskroppen”; en tom kropp betyder ”falla tillbaka till `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| en tom 400 på sonderingen > misslyckas i låst läge i stället för att falla tillbaka | Samma 400 avvisas med `EraNegotiationFailed` i låst läge. | Samma som ovan |
| ej stödd är inte samma sak som misslyckad > rapporterar en saknad funktion och ett saknat verktyg som ej stödda utan att skicka dem | `resources` och `get_alerts` är `unsupported`. Varken `resources/list` eller `tools/call` skickas. | Övning: ej stödd och misslyckad kräver olika åtgärder |
| ett behörighetsfel är ett misslyckande, aldrig en nedgradering > ett nekat tools/anrop misslyckas, och sessionen behåller 2026-07-28 | `-32010` med `tools/call` är `failed`, och protokollversionen förblir `modern`, och inget `initialize` skickas. Med tokenen lyckas anropet `ok`. | Övning: åtgärda autentiseringsuppgifter, nedgradera aldrig |
| ett behörighetsfel är ett misslyckande, aldrig en nedgradering > SDK 2.4.0:s automatiska läge tolkar en nekad stdio-sondering som en äldre server och skickar initialize | Med `--guard-discover`får sonderingen `-32010`, och `'auto'` skickar `initialize` ändå. Registrerar SDK-beteendet. | stdio, enligt ordalydelsen: ”alla andra fel ... servern är äldre” |
| ett behörighetsfel är ett misslyckande, aldrig en nedgradering > labbets skydd stoppar en nekad stdio-sondering innan initialize | `refusePermissionFallback()` avvisar `connect()` med `PermissionDeniedError` innan `initialize` skickas. | Övning: labbets avsiktliga avsteg från ordalydelsen |
| ett behörighetsfel är ett misslyckande, aldrig en nedgradering > även låst läge stoppar en nekad stdio-sondering innan initialize | Låst läge avvisar med `EraNegotiationFailed`, och endast `server/discover` skickades. | Versionshantering, som ovan: misslyckas deterministiskt |
| strukturerat innehåll som bryter mot utdataschemat > avvisas av klienten och rapporteras som misslyckat (modern, äldre) | Med `--bad-output`, `callTool()` kastar `ProtocolError` `-32602` "Strukturerat innehåll matchar inte verktygets utdataschema", i båda generationerna. Det felaktiga innehållet finns på tråden, så verktyget kördes. | [Verktyg](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Servrar **MÅSTE** tillhandahålla strukturerade resultat som följer detta schema" och "Klienter **BÖR** validera strukturerade resultat mot detta schema" |
| strukturerat innehåll som bryter mot utdataschemat > kontrolleras inte av SDK 2.4.0 när callTool() körs före listTools() | Utan ett tidigare `listTools()`, `callTool()` returnerar det felaktiga innehållet utan fel. Dokumenterar SDK-beteendet. | Samma som ovan |

## Observerat SDK-beteende

Dessa kommer från testkörningarna den 2026-12-05 med SDK 2.4.0, Node.js 26.14.0
och Python 3.13.14 i Windows.

- **stdio-sonden körs i en separat process.** Basen
  `StdioClientTransport` sonderar i en kortlivad andra process, så din
  sessionsspårning visar aldrig `server/discover`. Använd en underklass, till exempel
  `InPlaceStdioClientTransport`, om du behöver sonden i samma spårning.
- **Autentisering via HTTP väljer aldrig en protokollgeneration.** En 401 ger
  `SdkHttpError(ClientHttpAuthentication)` och en 403 utan innehåll ger
  `SdkHttpError(ClientHttpForbidden)`. En 403 med
  `error="insufficient_scope"` ger `InsufficientScopeError` i stället: transportens steg-upp-flöde för scope kastar det när du inte har konfigurerat en
  OAuth-leverantör, och felet når
  oförändrat. Fånga båda om `connect()` du hanterar 403. Python SDK 2.3.0 faller tillbaka vid en 401 utan innehåll; TypeScript SDK
  2.4.0 gör det inte.
  En behörighetsmiss på stdio-sonden väljer en protokollgeneration
- **behandlar.** `'auto'`
  som vilket annat okänt fel som helst och skickar `-32010` Det följer stdio-regeln ordagrant, men döljer det verkliga problemet. `initialize`.
  Använd pin-läge eller en kontroll som
  Validering av utdata kräver en uppvärmd cache `refusePermissionFallback()`.
- **kontrollerar.** `callTool()` mot den
  `structuredContent` som cachats av ett tidigare `outputSchema` , i båda generationerna. Utan det anropet valideras inget. Därför
  `listTools()`därför
  listar `tryTool()` verktygen först.
- **En avliden stdio-motpart leder till `initialize`.** Tystnad från stdio-sonden
  betyder äldre, så `'auto'` skickar `initialize` och får sedan timeout med
  `RequestTimeout`. Skicka `{ timeout }` till `connect()` för att begränsa väntetiden.

## Täcks inte

**OBEVERIFIERAT:**

- **Linux och macOS.** Testsviten kördes endast i Windows. Exempel-CI kör den i
  Linux, men ingen CI-körning har kört den ännu.
- **Den `-32022` korrigerande återförsöket.** kontrollerar att en klient
  försöker igen en gång med en gemensam version efter `-32022`. Den här portningen gör inte det, eftersom
  den skulle kräva en klient som först erbjuder en okänd version. SDK:ns
  `supportedProtocolVersions` alternativ kanske möjliggör det, men det testades inte.
- **`-32020` och `-32021` på sonden.** Ingen fryst motpart skickar dem, så
  SDK:ns hantering av dem kördes inte.
- **Offentligt `npm ci`.** Låsfilen anger den interna npm-proxyn som de
  andra incheckade låsfilerna använder. `npm ci` från det offentliga registret kördes inte
  kördes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->