# TypeScript మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP సర్వర్ మరియు క్లయింట్‌ను v1 నుంచి తరలించడానికి ఈ కార్డ్‌ను ఉపయోగించండి
`@modelcontextprotocol/sdk` ప్యాకేజీ (2025-11-25 మరియు అంతకు ముందు) v2.4.0కి సంబంధించిన
మాడ్యులర్ ప్యాకేజీలు (2026-07-28). ఇక్కడి ప్రతి API పేరు దీనితో సరిపోల్చి తనిఖీ చేయబడింది
[v2.4.0 ట్యాగ్](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK సోర్స్‌లోనిది.

> [!IMPORTANT]
> దశ 5ను Node.js 26.14.0 మరియు Python 3.13.14తో అమలు చేశాం (2026-12-04).
> ఇతర కోడ్ స్నిపెట్‌లను విడిగా అమలు చేయలేదు. వాటిలోని API పేర్లు, ఉటంకించిన ప్రవర్తన
> ప్రతి విభాగంలో లింక్ చేసిన ట్యాగ్ చేయబడిన సోర్స్ మరియు డాక్యుమెంటేషన్ నుంచి తీసుకున్నవి.

అధికారికంగా ఉన్న రెండు గైడ్‌లు:

- [v1.x నుంచి v2కి అప్‌గ్రేడ్ చేయడం](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ప్యాకేజీ మార్పు.
- [2026-07-28 రివిజన్‌కు మద్దతు ఇవ్వడం](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ప్రోటోకాల్ మార్పు. పేర్కొనకపోతే, దిగువ పంక్తి సంఖ్యలు ఈ ఫైల్‌ను సూచిస్తాయి.

## దశ 1: v1 మోనోలిత్‌ను వదిలేయండి

v1లో అన్నీ `@modelcontextprotocol/sdk`లోనే ఉండేవి. v2లో అవి విడిపోయాయి:

| ప్యాకేజీ | వెర్షన్ | దాని నుంచి మీరు దిగుమతి చేసుకునేవి |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio దీనిలో ఉంటుంది `./stdio` సబ్‌పాత్: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio దీనిలో ఉంటుంది `./stdio` సబ్‌పాత్: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` స్థిరాంకాలు. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node అడాప్టర్‌కు దాని స్వంత వెర్షన్ క్రమం ఉంటుంది. |

కోడ్‌మోడ్‌ను ప్యాకేజీ రూట్‌లో అమలు చేయండి, `./src`లో కాదు, ఎందుకంటే ఇది
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

కోడ్‌మోడ్ చాలా పేరుమార్పులను నిర్వహిస్తుంది. మీకు కనిపించే మార్పులు ఇవి:

- **Stdio దిగుమతులు సబ్‌పాత్‌కు మారతాయి**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` గా మారుతుంది
  `@modelcontextprotocol/client/stdio`.
- **వేరియాడిక్ `server.tool()` తొలగించబడింది**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ఉపయోగించండి `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ఇప్పుడు ఇలా ఉంది `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). స్థానిక వైఫల్యాలు `SdkError`గా ఉంటాయి, HTTP వైఫల్యాలు
  `SdkHttpError` టైప్ చేసిన `.status`.

## దశ 2: అప్‌గ్రేడ్ మాత్రమే చేస్తే ఇంకా 2025-11-25నే మాట్లాడుతుంది

ప్యాకేజీలను మార్చడం వల్ల వైర్ ప్రోటోకాల్ మారదు. అప్‌గ్రేడ్ గైడ్‌లోని 7వ దశ కూడా అదే చెబుతుంది
(`SKILL.md` L38-44): ఇప్పటికీ కాల్ చేసే సర్వర్
`server.connect(new StdioServerTransport())` 2025 నాటి క్లయింట్‌లకు మాత్రమే సేవలందిస్తుంది, అలాగే
"2026-07-28కు పిన్ చేసిన క్లయింట్ దానికి కనెక్ట్ కాలేదు". క్లయింట్ వైపు,
"డిఫాల్ట్‌గా `Client.connect()` అదే 2025 `initialize` హ్యాండ్‌షేక్‌ను
v1.xలాగే, బైట్‌కు బైట్ చేస్తుంది" (L43-44).

కాబట్టి చేతితో నిర్మించిన డిఫాల్ట్ క్లయింట్ ఇప్పటికీ పాత క్లయింటే:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## దశ 3: క్లయింట్‌లో ఎంపికను ప్రారంభించండి

జోడించండి `versionNegotiation` క్లయింట్ ఎంపికలకు (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` ఉంది `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
మరియు `getNegotiatedProtocolVersion()` ఇక్కడ ఉన్నాయి `client.ts` L1397 మరియు L1386.

| `mode` | 2025-మాత్రమే మద్దతు ఉన్న పీర్‌తో జరిగినప్పుడు |
| --- | --- |
| లేనప్పుడు లేదా `'legacy'` (డిఫాల్ట్) | ఎలాంటి ప్రోబ్ ఉండదు. `initialize`, v1లోలాగే. |
| `'auto'` | ప్రోబ్ చేస్తుంది `server/discover`, ఆపై తిరిగి మారుతుంది `initialize`. `getProtocolEra()` ఇస్తుంది `'legacy'`. |
| `{ pin: '2026-07-28' }` | తిరిగి మారదు. `connect()` దీనితో తిరస్కరిస్తుంది `SdkError(EraNegotiationFailed)` (L57-58; "పిన్ మోడ్‌లో తిరిగి మార్పు లేదు" అని ఇక్కడ ఉంది `versionNegotiation.ts` L528-530). |

పిన్ వరుస ఈ ల్యాబ్‌లోని "నిశ్శబ్ద డౌన్‌గ్రేడ్ విఫలమవుతుంది" అనే నియమం; ఇది SDKలోనే అమలైంది.

### ఏమిని `'auto'` యుగానికి సంబంధించిన ఆధారంగా పరిగణిస్తుంది

గైడ్‌లోని ప్రోబ్ విధానం (L68-89) స్పెసిఫికేషన్‌లోని
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
మరియు
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
వెనుకబడిన అనుకూలత నియమాలకు సరిపోతుంది; ప్రామాణీకరణ విషయంలో ఇది Python SDK 2.3.0 కంటే కఠినమైనది:

- **ప్రామాణీకరణ యుగాన్ని ఎన్నుకోదు.** "ఒక HTTP `401` లేదా `403` ప్రోబ్‌ను తిరస్కరించడం
  యుగానికి సంబంధించిన ఆధారం కాదు". `connect()` దీనితో తిరస్కరిస్తుంది `SdkHttpError` దీని కోడ్
  `ClientHttpAuthentication` లేదా `ClientHttpForbidden`అని ఉంటుంది, తిరిగి మారదు
  (L75-82). సోర్స్‌లో, ప్రోబ్ దాన్ని ఇలా వర్గీకరిస్తుంది `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx కూడా యుగానికి సంబంధించిన ఆధారం కాదు.** దీనితో తిరస్కరిస్తుంది
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **టైమ్‌అవుట్‌లు ట్రాన్స్‌పోర్ట్‌పై ఆధారపడతాయి.** లోపు సమాధానం రాకపోతే, stdio దాన్ని పాతదిగా పరిగణిస్తుంది; కాబట్టి క్లయింట్ తిరిగి మారుతుంది. HTTPలో, ఇది దీనితో తిరస్కరిస్తుంది `timeoutMs`
  దీనితో తిరస్కరిస్తుంది
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ఇక్కడ ఉంది
  `versionNegotiation.ts` L53.
- **stdio ప్రోబ్ సోదర ప్రాసెస్‌లో నడుస్తుంది.** లో `StdioClientTransport`,
  SDK స్వల్పకాలం మాత్రమే ఉండే రెండో ప్రాసెస్ నుంచి ప్రోబ్ చేస్తుంది. మీ సెషన్‌కు చెందిన ప్రాసెస్
  ఎప్పుడూ చూడదు `server/discover` (L91-98). గైడ్‌లో చెప్పిన కారణం:
  కు ముందు వచ్చే ఏ అభ్యర్థనకైనా rmcp సర్వర్‌లు నిష్క్రమిస్తాయి `initialize`. కాబట్టి TypeScript వైర్
  రికార్డింగ్‌లో, ఈ ల్యాబ్‌లోని Python ట్రేస్‌లో కనిపించినట్టుగా ప్రోబ్ కనిపించదు
  . సోదర ప్రాసెస్‌ను రికార్డ్ చేయండి లేదా తనిఖీ చేయండి `getProtocolEra()`.

గైడ్‌లో డిఫాల్ట్‌గా `'auto'`ఉండకూడనివారు ఎవరో కూడా చెబుతుంది: ప్రతి ఆహ్వానానికి కొత్త ప్రాసెస్‌ను సృష్టించే CLI
మరియు డీబగ్గింగ్ సాధనాలు; ఎందుకంటే ప్రోబ్ రికార్డ్ చేసిన ట్రాన్స్‌క్రిప్ట్‌లను మారుస్తుంది (L118-123).

## దశ 4: సర్వర్‌లో రెండు యుగాలకూ సేవలందించండి

పై నిర్మించిన సర్వర్ `McpServer` మారదు. దాని ఎంట్రీ పాయింట్ మాత్రమే మారుతుంది.

**Stdio.** దీని స్థానంలో `await server.connect(new StdioServerTransport())` ఉంచండి
`serveStdio(() => buildServer())` నుంచి `@modelcontextprotocol/server/stdio`
(L197-213). నిరాకరించడానికి `{ legacy: 'reject' }` ను పాస్ చేయండి, తద్వారా 2025 నాటి ప్రారంభాలను తిరస్కరిస్తుంది.
ఎంపిక ఇలా ప్రకటించబడింది `legacy?: 'serve' | 'reject'` వద్ద
`packages/server/src/server/serveStdio.ts` L98లో, మరియు `serveStdio` L375లో ఉంది.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** ఉపయోగించండి `createMcpHandler(factory)` నుంచి `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). దీని డిఫాల్ట్ `legacy: 'stateless'`
2025 నాటి అభ్యర్థనలకు సెషన్‌లు లేకుండా సేవలందిస్తుంది, మరియు `'reject'` వాటిని తిరస్కరిస్తుంది
(`createMcpHandler.ts` L168). Nodeలో, దీన్ని ఒక్కసారి ర్యాప్ చేయండి `toNodeHandler(handler)`
నుంచి `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). మీ వద్ద సెషన్‌లతో కూడిన v1 HTTP సర్వర్ ఉంటే, 2025 ట్రాఫిక్‌ను దానికి మళ్లించండి; దాని ముందు
`isLegacyRequest(request)` ఉంచి `{ legacy: 'reject' }` హ్యాండ్లర్‌ను
(L157-174).

SDKలోని స్వంత
[రెండు యుగాల ఉదాహరణ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
రెండింటినీ చూపిస్తుంది: `serveStdio(buildServer)` (`server.ts` L47) మరియు
`createMcpHandler(buildServer)` (`server.ts` L50), క్లయింట్ ఒకసారి కనెక్ట్ అయ్యేలా
తో `mode: 'legacy'` మరియు `mode: 'auto'` (`client.ts` L24-43).

## దశ 5: ఉమ్మడి ట్రాన్స్‌క్రిప్ట్‌ను అమలు చేయండి

లోని [స్టేట్‌లెస్ కోర్ పాఠం యొక్క TypeScript పరిష్కారం](../../17-stateless-core/solution/typescript/README.md)
ఇప్పటికే ఉపయోగిస్తోంది `serveStdio(..., { legacy: 'reject' })` మరియు
`createMcpHandler(..., { legacy: 'reject' })` ప్యాకేజీలు 2.4.0కు పిన్ చేయబడ్డాయి
మరియు Node అడాప్టర్ 2.1.2కు పిన్ చేయబడింది. Node.js 26.14.0 మరియు Python 3.13.17 ఉపయోగించండి. దీని నుంచి
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ఇలా ఆశించండి `Ran 1 test` మరియు `OK`. `npm test` ఇది ఈ ట్రాన్స్‌క్రిప్ట్‌ను అమలు చేస్తుంది
పాఠం యొక్క స్వంత `test_protocol.py`తర్వాత, నమూనా CI అమలులు `npm test`చేస్తాయి
ఉమ్మడి
[వైర్ ట్రాన్స్‌క్రిప్ట్‌ను మళ్లీ అమలు చేస్తుంది](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), అదే ట్రాన్స్‌క్రిప్ట్‌ను
మిగతా ప్రతి భాష కూడా మళ్లీ అమలు చేస్తుంది.

### తెలిసిన సమస్య: SDK 2.4.0 stdio, తెరిచేటప్పుడు మాత్రమే వెర్షన్‌ను తనిఖీ చేస్తుంది

అభ్యర్థించిన వెర్షన్‌ను సర్వర్ అమలు చేయకపోతే, అది
**తప్పనిసరిగా** దీనితో సమాధానం ఇవ్వాలని స్పెసిఫికేషన్ చెబుతుంది `UnsupportedProtocolVersionError`, అలాగే "సర్వర్
ప్రతి అభ్యర్థనను విడివిడిగా అంగీకరిస్తుంది లేదా తిరస్కరిస్తుంది"
([ప్రోటోకాల్ వెర్షన్ చర్చలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0లో, `serveStdio` ప్రారంభ సందేశాలను మాత్రమే వర్గీకరిస్తుంది. మొదటి
ఆధునిక అభ్యర్థన తర్వాత, అది `server/discover`కాకపోతే, కనెక్షన్ పిన్ చేయబడుతుంది
మరియు ఆ తర్వాతి అభ్యర్థనలు వెర్షన్ తనిఖీ లేకుండా నేరుగా సర్వర్‌కు వెళ్తాయి. ట్రాన్స్‌క్రిప్ట్‌లోని
దశ `unsupported-version` తర్వాత ఈ విషయాన్ని గుర్తించింది `tools/list` వద్ద
`2026-07-28`, `tools/list` అని పేర్కొన్న `1900-01-01` ఫలితాన్ని తిరిగి ఇచ్చింది; బదులుగా
ఇవ్వాల్సింది `-32022`. ప్రతి అభ్యర్థనను తనిఖీ చేస్తుంది కాబట్టి HTTP హ్యాండ్లర్‌పై ఇది ప్రభావం చూపదు.

పాఠంలోని సర్వర్ చిన్నదైన `VersionCheckedStdio`
ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించి ఈ సమస్యను అధిగమిస్తుంది; దాన్ని `serveStdio`యొక్క `transport` ఎంపిక ద్వారా పాస్ చేస్తుంది. ఈ ట్రాన్స్‌పోర్ట్
మద్దతు లేని వెర్షన్‌ను పేర్కొనే ఏ అభ్యర్థనకైనా దీనితో సమాధానం ఇస్తుంది `-32022` మరియు
`supported` విలువలను, మిగతా అన్నింటినీ యథాతథంగా ముందుకు పంపుతుంది. తొలగించండి `requested` ప్రతి stdio అభ్యర్థనను SDK వెర్షన్ తనిఖీ చేయడం ప్రారంభించినప్పుడు.
ప్రతి stdio అభ్యర్థనను SDK వెర్షన్ తనిఖీ చేయడం ప్రారంభించినప్పుడు దాన్ని తొలగించండి. **ధృవీకరించబడలేదు:** ఒక
తర్వాతి SDK విడుదలలో దీన్ని సరిచేస్తుందా అన్నది. ఈ కోర్సు తరఫున అప్‌స్ట్రీమ్ సమస్య ఏదీ నమోదు చేయలేదు.
కోర్సు.

## దశ 6: పాత పీర్ వ్యాయామాన్ని అమలు చేయండి

లోని [TypeScript పాత-పీర్ పరిష్కారం](../solution/typescript/README.md) 2.4.0ను అమలు చేస్తుంది
`@modelcontextprotocol/client` అదే స్థిరపరచిన Python పీర్‌లకు వ్యతిరేకంగా
Python పరిష్కారం, మరియు వైర్‌పైని ప్రతి సందేశాన్ని రికార్డ్ చేస్తుంది. Node.jsను ఉపయోగించండి
26.14.0 మరియు Python 3.10 లేదా తదుపరిది. దీని నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ఇలా ఆశించండి `tests 30` మరియు `pass 30`. పరీక్షలు దశ 3లోని మోడ్ పట్టికను నిర్ధారిస్తాయి:
`'auto'` 2026-07-28 పీర్‌తో ఆధునికంగానే ఉంటుంది; ప్రతి పాత ప్రోబ్ సమాధానానికి `initialize`
కు తిరిగి మారుతుంది; మరియు `{ pin: '2026-07-28' }` దీనితో తిరస్కరిస్తుంది
`EraNegotiationFailed` కు ముందు `initialize`. దశ 3లోని బుల్లెట్‌లు వివరించని ఈ అంశాలనూ అవి గమనించాయి:
దశ 3లోని బుల్లెట్‌లు వివరించని అంశాలు:

- **సోదర ప్రోబ్ మీ స్వంత ట్రేస్‌లో యుగాన్ని చూపించదు.** తో
  `StdioClientTransport`, సెషన్ ట్రేస్‌లో `server/discover`ఉండదు; అందువల్ల అది
  నిరూపించలేదు `2026-07-28` యొక్క ఖాళీ సబ్‌క్లాస్
  `StdioClientTransport` సెషన్‌కి చెందిన ప్రాసెస్‌లోనే ప్రోబ్ చేస్తుంది; అక్కడ మీరు దాన్ని
  రికార్డ్ చేయవచ్చు.
- **403, `InsufficientScopeError`.** గా బయటపడవచ్చు
  `SdkHttpError(ClientHttpForbidden)`ఒక సాధారణ 403 ఇస్తుంది
  `error="insufficient_scope"` మరియు OAuth ప్రొవైడర్ లేకుండా ఉన్న 403 ఇస్తుంది
  `InsufficientScopeError`, ఇది `SdkError`కాదు. ఈ రెండూ పంపవు
  `initialize`.
- **stdioలో, ప్రోబ్‌పై అనుమతి లోపం రావడం ఒక ఎరాను నిజంగానే నిర్ణయిస్తుంది.** ఒకవేళ
  ప్రోబ్‌కు అనుమతి లోపం ఎదురైతే `-32010`, `'auto'` దాన్ని లెగసీగా పరిగణించి పంపుతుంది `initialize`.
  పిన్ మోడ్‌ను ఉపయోగించండి, లేదా పరిష్కారం మాదిరిగా fallback‌ను మీరే తిరస్కరించండి
  `refusePermissionFallback()` కూడా అలాగే చేస్తుంది. ఆ రక్షణ ఈ ల్యాబ్‌లోని అభ్యాసం, స్పెక్ నియమం కాదు
  ఇది స్పెక్ నియమం కాదు.
- **అవుట్‌పుట్ ధృవీకరణకు అవసరం `listTools()` ముందుగా.** `callTool()` తిరస్కరిస్తుంది
  టూల్ యొక్క `outputSchema`, రెండు ఎరాల్లోనూ, అయితే
  కేవలం అంతకుముందు `listTools()` స్కీమాను కాష్ చేసి ఉన్నప్పుడు.

తిరిగి వెళ్లండి [పాఠం అవలోకనానికి](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->