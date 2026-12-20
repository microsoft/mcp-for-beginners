# TypeScript మైగ్రేషన్ కార్డు

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP సర్వర్ మరియు క్లయింట్‌ను v1 నుంచి తరలించడానికి ఈ కార్డును ఉపయోగించండి
`@modelcontextprotocol/sdk` ప్యాకేజీ (2025-11-25 మరియు అంతకుముందు) v2.4.0
మాడ్యులర్ ప్యాకేజీలకు (2026-07-28). ఇక్కడి ప్రతి API పేరు
[v2.4.0 ట్యాగ్‌లో](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK సోర్స్‌తో ధృవీకరించబడింది.

> [!IMPORTANT]
> దశ 5ను Node.js 26.14.0 మరియు Python 3.13.14తో అమలు చేశాం (2026-12-04).
> ఇతర స్నిప్పెట్‌లను విడిగా అమలు చేయలేదు. వాటి API పేర్లు, ఉదహరించిన ప్రవర్తన
> ప్రతి విభాగంలో లింక్ చేసిన ట్యాగ్‌ చేసిన సోర్స్ మరియు డాక్యుమెంటేషన్ నుంచి తీసుకున్నవి.

అధికారిక గైడ్‌లు రెండూ ఇవి:

- [v1.x నుంచి v2కు అప్‌గ్రేడ్ చేయడం](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  ప్యాకేజీ మార్పు.
- [2026-07-28 సవరణకు మద్దతు ఇవ్వడం](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  ప్రోటోకాల్ మార్పు. క్రిందివి వేరేలా పేర్కొనకపోతే, లైన్ నంబర్లు ఈ ఫైల్‌ను సూచిస్తాయి.

## దశ 1: v1 మోనోలిత్‌ను వదిలేయండి

v1లో అన్నీ `@modelcontextprotocol/sdk`లో చేర్చబడ్డాయి. v2 వాటిని విడగొడుతుంది:

| ప్యాకేజీ | వెర్షన్ | దాని నుంచి మీరు దిగుమతి చేసుకునేవి |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio ఇక్కడ ఉంది `./stdio` సబ్‌పాత్‌లో: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio ఇక్కడ ఉంది `./stdio` సబ్‌పాత్‌లో: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` స్థిరాంకాలు. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node అడాప్టర్‌కు దాని స్వంత వెర్షన్ క్రమం ఉంది. |

కోడెమోడ్‌ను ప్యాకేజీ రూట్‌లో అమలు చేయండి, `./src`లో కాదు, ఎందుకంటే అది
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

కోడెమోడ్ చాలా పేరుమార్పులను నిర్వహిస్తుంది. మీరు గమనించే మార్పులు:

- **Stdio దిగుమతులు సబ్‌పాత్‌కు మారతాయి**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` గా మారుతుంది
  `@modelcontextprotocol/client/stdio`.
- **వేరియాడిక్ `server.tool()` తొలగించబడింది**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). ఉపయోగించండి `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ఇప్పుడు ఇది `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). స్థానిక వైఫల్యాలు `SdkError`గా ఉంటాయి, HTTP వైఫల్యాలు
  `SdkHttpError` టైప్ చేసిన `.status`.

## దశ 2: అప్‌గ్రేడ్ మాత్రమే చేస్తే ఇంకా 2025-11-25 ప్రోటోకాల్‌నే ఉపయోగిస్తుంది

ప్యాకేజీలను మార్చడం వల్ల వైర్ ప్రోటోకాల్ మారదు. అప్‌గ్రేడ్ గైడ్‌లోని 7వ దశ ఇదే చెబుతుంది
(`SKILL.md` L38-44): ఇప్పటికీ పిలిచే సర్వర్
`server.connect(new StdioServerTransport())` 2025 నాటి క్లయింట్‌లకే సేవలు అందిస్తుంది, అలాగే
“2026-07-28కు పిన్ చేసిన క్లయింట్ దానికి కనెక్ట్ కాలేదు.” క్లయింట్ వైపు,
“డిఫాల్ట్‌గా `Client.connect()` అదే 2025 నాటి `initialize` హ్యాండ్‌షేక్‌ను
v1.x మాదిరిగానే, బైట్‌కు బైట్ నిర్వహిస్తుంది” (L43-44).

కాబట్టి చేతితో రూపొందించిన డిఫాల్ట్ క్లయింట్ ఇప్పటికీ లెగసీ క్లయింటే:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## దశ 3: క్లయింట్‌లో ఆప్ట్ ఇన్ చేయండి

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

| `mode` | 2025-మాత్రమే మద్దతిచ్చే పీర్‌తో ఏమి జరుగుతుంది |
| --- | --- |
| లేకపోతే `'legacy'` (డిఫాల్ట్) | ప్రోబ్ లేదు. `initialize`, v1లో మాదిరిగానే. |
| `'auto'` | ప్రోబ్ చేస్తుంది `server/discover`, ఆపై తిరిగి మారుతుంది `initialize`. `getProtocolEra()` తిరిగి ఇస్తుంది `'legacy'`. |
| `{ pin: '2026-07-28' }` | తిరిగి మారడం లేదు. `connect()` దీనితో తిరస్కరిస్తుంది `SdkError(EraNegotiationFailed)` (L57-58; “పిన్ మోడ్‌లో తిరిగి మారడం లేదు” అనేది `versionNegotiation.ts` L528-530లో). |

పిన్ వరుస ఈ ల్యాబ్‌లోని “నిశ్శబ్ద డౌన్‌గ్రేడ్ విఫలమవుతుంది” నియమం; ఇది SDKలో అంతర్నిర్మితంగా ఉంది.

### ఏమిని `'auto'` యుగానికి సంబంధించిన ఆధారంగా పరిగణిస్తుంది

గైడ్‌లోని ప్రోబ్ విధానం (L68-89) స్పెక్‌లోని
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
మరియు
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
వెనుకటి అనుకూలత నియమాలకు సరిపోతుంది; ఆథ్ విషయంలో ఇది Python SDK 2.3.0 కంటే కఠినమైనది:

- **ఆథ్ ఎప్పుడూ యుగాన్ని నిర్ణయించదు.** “ఒక HTTP `401` లేదా `403` ప్రోబ్‌ను తిరస్కరించడం
  ఎప్పుడూ యుగానికి ఆధారం కాదు.” `connect()` దీన్ని దీనితో తిరస్కరిస్తుంది `SdkHttpError` దీని కోడ్
  `ClientHttpAuthentication` లేదా `ClientHttpForbidden`, అలాగే తిరిగి మారదు
  (L75-82). సోర్స్‌లో, ప్రోబ్ దీనిని ఇలా వర్గీకరిస్తుంది `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx కూడా యుగానికి ఆధారం కాదు.** దీనితో తిరస్కరిస్తుంది
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **టైమ్‌అవుట్‌లు ట్రాన్స్‌పోర్ట్‌పై ఆధారపడతాయి.** లో, సమాధానం రాకపోతే `timeoutMs`
  లెగసీగా పరిగణించి క్లయింట్ తిరిగి మారుతుంది. HTTPలో, ఇది దీనితో తిరస్కరిస్తుంది
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` ఇక్కడ ఉంది
  `versionNegotiation.ts` L53.
- **stdio ప్రోబ్ పక్క ప్రాసెస్‌లో నడుస్తుంది.** లో `StdioClientTransport`,
  SDK తక్కువసేపు మాత్రమే ఉండే రెండో ప్రాసెస్ నుంచి ప్రోబ్ చేస్తుంది. మీ సెషన్‌కు చెందిన ప్రాసెస్
  ఎప్పుడూ చూడదు `server/discover` (L91-98). rmcp సర్వర్‌లు
  కంటే ముందుగా వచ్చే ఏ అభ్యర్థనపైనైనా నిష్క్రమిస్తాయని గైడ్ కారణం చెబుతుంది `initialize`. అందువల్ల, TypeScript వైర్
  ఫాల్‌బ్యాక్ రికార్డింగ్‌లో ఈ ల్యాబ్‌లోని Python ట్రేస్‌లో కనిపించినట్టుగా ప్రోబ్ కనిపించదు
  . పక్క ప్రాసెస్‌ను రికార్డ్ చేయండి లేదా చూడండి `getProtocolEra()`.

స్పాన్-పర్-ఇన్వొకేషన్ CLIలకు, `'auto'`కు
డిఫాల్ట్‌గా ఉపయోగించకూడదని కూడా గైడ్ చెబుతుంది; ప్రోబ్ రికార్డ్ చేసిన ట్రాన్స్‌క్రిప్ట్‌లను మార్చుతుంది (L118-123).

## దశ 4: సర్వర్‌లో రెండు యుగాలకూ సేవలు అందించండి

పై నిర్మించిన `McpServer` మారదు. దాని ఎంట్రీ పాయింట్ మారుతుంది.

**Stdio.** దీన్ని భర్తీ చేయండి `await server.connect(new StdioServerTransport())` దీనితో
`serveStdio(() => buildServer())` నుంచి `@modelcontextprotocol/server/stdio`
(L197-213). పాస్ చేయండి `{ legacy: 'reject' }` 2025 నాటి కనెక్షన్ ప్రారంభాలను తిరస్కరించడానికి. ఈ
ఎంపిక ఇలా ప్రకటించబడింది `legacy?: 'serve' | 'reject'` వద్ద
`packages/server/src/server/serveStdio.ts` L98, మరియు `serveStdio` L375 వద్ద ఉంది.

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
(L138-155; `createMcpHandler.ts` L682). దాని డిఫాల్ట్ `legacy: 'stateless'`
సెషన్‌లు లేకుండా 2025 నాటి అభ్యర్థనలకు సేవలు అందిస్తుంది, అలాగే `'reject'` వాటిని తిరస్కరిస్తుంది
(`createMcpHandler.ts` L168). Nodeలో, దీన్ని ఒకసారి ఇలా చుట్టండి `toNodeHandler(handler)`
నుంచి `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). మీ వద్ద సెషన్‌లతో కూడిన v1 HTTP సర్వర్ ఉంటే, 2025 ట్రాఫిక్‌ను దానికి మళ్లించండి; ముందు
`isLegacyRequest(request)` ను ఉంచి `{ legacy: 'reject' }` హ్యాండ్లర్
(L157-174).

SDK యొక్క స్వంత
[రెండు యుగాల ఉదాహరణ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
రెండింటినీ చూపుతుంది: `serveStdio(buildServer)` (`server.ts` L47) మరియు
`createMcpHandler(buildServer)` (`server.ts` L50), కనెక్ట్ అయ్యే క్లయింట్‌తో
ఒకసారి `mode: 'legacy'` మరొకసారి `mode: 'auto'` (`client.ts` L24-43).

## దశ 5: భాగస్వామ్య ట్రాన్స్‌క్రిప్ట్‌ను అమలు చేయండి

ది [స్టేట్‌లెస్ కోర్ పాఠం యొక్క TypeScript పరిష్కారం](../../17-stateless-core/solution/typescript/README.md)
ఇప్పటికే ఉపయోగిస్తుంది `serveStdio(..., { legacy: 'reject' })` మరియు
`createMcpHandler(..., { legacy: 'reject' })` ప్యాకేజీలు 2.4.0కు పిన్ చేయబడ్డాయి
మరియు Node అడాప్టర్ 2.1.2కు పిన్ చేయబడింది. Node.js 26.14.0 మరియు Python 3.13.17 ఉపయోగించండి. ఇక్కడి నుంచి
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

ఇలా ఆశించండి `Ran 1 test` మరియు `OK`. `npm test` ఈ ట్రాన్స్‌క్రిప్ట్‌ను పాఠంలోని స్వంత
తర్వాత నడుపుతుంది `test_protocol.py`, అలాగే నమూనా CI రన్‌లు `npm test`. పరీక్ష
భాగస్వామ్య
[వైర్ ట్రాన్స్‌క్రిప్ట్‌ను](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)మళ్లీ నడుపుతుంది; అదే ట్రాన్స్‌క్రిప్ట్‌ను
మిగతా ప్రతి భాష కూడా మళ్లీ నడుపుతుంది.

### తెలిసిన సమస్య: SDK 2.4.0 stdio, కనెక్షన్ తెరిచేటప్పుడు మాత్రమే వెర్షన్‌ను తనిఖీ చేస్తుంది

స్పెక్ ప్రకారం, సర్వర్ అభ్యర్థించిన వెర్షన్‌ను అమలు చేయకపోతే, అది
**తప్పనిసరిగా** దీనితో స్పందించాలి `UnsupportedProtocolVersionError`, అలాగే “సర్వర్
ప్రతి అభ్యర్థనను స్వతంత్రంగా అంగీకరిస్తుంది లేదా తిరస్కరిస్తుంది”
([ప్రోటోకాల్ వెర్షన్ చర్చలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0లో, `serveStdio` ప్రారంభ సందేశాలను మాత్రమే వర్గీకరిస్తుంది. మొదటి ఆధునిక అభ్యర్థన
కాని మరేదైనా వచ్చిన తర్వాత, కనెక్షన్ పిన్ చేయబడుతుంది `server/discover`మరియు తదుపరి అభ్యర్థనలు వెర్షన్ తనిఖీ లేకుండా నేరుగా సర్వర్‌కు వెళ్తాయి. ఈ
ట్రాన్స్‌క్రిప్ట్‌లోని
దశలో ఇది బయటపడింది: `unsupported-version` తర్వాత `tools/list` వద్ద
`2026-07-28`, ఒక `tools/list` అని పేర్కొన్నది `1900-01-01` ఫలితాన్ని తిరిగి ఇచ్చింది;
బదులుగా `-32022`. ప్రతి అభ్యర్థనను తనిఖీ చేస్తుంది కాబట్టి HTTP హ్యాండ్లర్‌పై దీని ప్రభావం లేదు.

పాఠంలోని సర్వర్ చిన్న `VersionCheckedStdio`
ట్రాన్స్‌పోర్ట్‌తో దీనికి పరిష్కారం చూపుతుంది; దాన్ని ఇలా అందిస్తారు `serveStdio`యొక్క `transport` ఎంపిక ద్వారా. ట్రాన్స్‌పోర్ట్
మద్దతు లేని వెర్షన్‌ను పేర్కొనే ఏ అభ్యర్థనకైనా దీనితో సమాధానం ఇస్తుంది `-32022` మరియు
`supported` మరియు `requested` విలువలను, మిగతా అన్నింటినీ ముందుకు పంపుతుంది. తీసివేయండి
ఒక SDK విడుదలలో ప్రతి stdio అభ్యర్థనను తనిఖీ చేయడం ప్రారంభించిన తర్వాత. **ధృవీకరించబడలేదు:** ఏదైనా
తర్వాతి SDK విడుదలలో దీన్ని సరిచేస్తుందో లేదో. ఈ కోర్సు నుంచి అప్‌స్ట్రీమ్ ఇష్యూ ఏదీ నమోదు చేయలేదు.
కోర్సు.

## దశ 6: పాత-పీర్ అభ్యాసాన్ని అమలు చేయండి

ది [TypeScript పాత-పీర్ పరిష్కారం](../solution/typescript/README.md) నడుపుతుంది
`@modelcontextprotocol/client` అదే స్థిరపరచిన Python పీర్‌లకు వ్యతిరేకంగా 2.4.0ను
Python పరిష్కారం మాదిరిగా, వైర్‌లోని ప్రతి సందేశాన్ని రికార్డ్ చేస్తుంది. Node.js
26.14.0 మరియు Python 3.10 లేదా అంతకంటే తర్వాతి వెర్షన్ ఉపయోగించండి. ఇక్కడి నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

ఇలా ఆశించండి `tests 30` మరియు `pass 30`. పరీక్షలు దశ 3లోని మోడ్ పట్టికను ధృవీకరిస్తాయి:
`'auto'` 2026-07-28 పీర్‌తో ఆధునికంగానే ఉంటుంది, ప్రతి లెగసీ ప్రోబ్ సమాధానానికి `initialize`
కు తిరిగి మారుతుంది, మరియు `{ pin: '2026-07-28' }` దీనితో తిరస్కరిస్తుంది
`EraNegotiationFailed` కు ముందు `initialize`. అవి ఈ వివరాలనూ గమనించాయి;
దశ 3లోని బుల్లెట్‌లలో వీటిని వివరించలేదు:

- **పక్క ప్రోబ్ మీ స్వంత ట్రేస్‌లో యుగాన్ని చూపించదు.** తో
  `StdioClientTransport`, సెషన్ ట్రేస్‌లో `server/discover`ఉండదు, కాబట్టి అది
  నిరూపించలేదు `2026-07-28` దీనికి చెందిన ఖాళీ సబ్‌క్లాస్
  `StdioClientTransport` సెషన్‌కు చెందిన ప్రాసెస్‌లో ప్రోబ్ చేస్తుంది; అక్కడ మీరు
  దాన్ని రికార్డ్ చేయవచ్చు.
- **403, `InsufficientScopeError`.** గా బయటపడవచ్చు
  `SdkHttpError(ClientHttpForbidden)`సాదా 403 ఇస్తుంది
  `error="insufficient_scope"` , కానీ
  `InsufficientScopeError`మరియు OAuth ప్రొవైడర్ లేని 403 ఇస్తుంది `SdkError`, ఇది ఒకటి కాదు
  `initialize`.
- **stdioలో, ప్రోబ్‌పై అనుమతి లోపం ఒక యుగాన్ని నిజంగానే ఎంచుకుంటుంది.** ఒకవేళ
  ప్రోబ్‌కు `-32010`, `'auto'` దానిని లెగసీగా పరిగణించి పంపుతుంది `initialize`.
  పిన్ మోడ్‌ను ఉపయోగించండి, లేదా పరిష్కారం యొక్క
  `refusePermissionFallback()` చేసినట్లుగా ఫాల్‌బ్యాక్‌ను మీరే నిరాకరించండి. ఆ రక్షణ ఈ ల్యాబ్‌ అభ్యాసం, ఇది కాదు
  స్పెక్ నియమం.
- **అవుట్‌పుట్ ధృవీకరణకు `listTools()` ముందుగా.** `callTool()` తిరస్కరిస్తుంది
  టూల్ యొక్క నియమాలను ఉల్లంఘించే నిర్మిత కంటెంట్‌ను `outputSchema`రెండు యుగాల్లోనూ, అయితే
  మునుపటి `listTools()` స్కీమాను క్యాష్ చేసినప్పుడు మాత్రమే.

తిరిగి వెళ్ళండి [పాఠం అవలోకనం](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->