# TypeScript இடம்பெயர்வு வழிகாட்டி அட்டை

> இந்தப் பாடம் இலக்கிடுவது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த அட்டையைப் பயன்படுத்தி TypeScript MCP சேவையகத்தையும் கிளையன்டையும் v1
`@modelcontextprotocol/sdk` தொகுப்பிலிருந்து (2025-11-25 மற்றும் அதற்கு முந்தைய பதிப்புகள்) v2.4.0
மாடுலர் தொகுப்புகளுக்கு (2026-07-28). இங்குள்ள ஒவ்வொரு API பெயரும்
[v2.4.0 குறிச்சொல்லுடன்](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK மூலத்துடன் ஒப்பிட்டுச் சரிபார்க்கப்பட்டது.

> [!IMPORTANT]
> படி 5, Node.js 26.14.0 மற்றும் Python 3.13.14 மூலம் இயக்கப்பட்டது (2026-12-04).
> மற்ற குறியீட்டுத் துணுக்குகள் தனித்தனியாக இயக்கப்படவில்லை. அவற்றின் API பெயர்களும் மேற்கோள் காட்டப்பட்ட செயல்பாடுகளும்
> ஒவ்வொரு பகுதியிலும் இணைக்கப்பட்ட குறிச்சொல் மூலத்திலிருந்தும் ஆவணங்களிலிருந்தும் பெறப்பட்டவை.

அதிகாரப்பூர்வமான இரண்டு வழிகாட்டிகள்:

- [v1.x இலிருந்து v2-க்கு மேம்படுத்துதல்](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  தொகுப்பு மாற்றம்.
- [2026-07-28 திருத்தத்தை ஆதரித்தல்](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  நெறிமுறை மாற்றம். கீழே உள்ள வரி எண்கள் வேறு குறிப்பிடப்படாவிட்டால் இந்தக் கோப்பையே குறிக்கின்றன.

## படி 1: v1 ஒருங்கிணைந்த தொகுப்பிலிருந்து விலகுங்கள்

v1 அனைத்தையும் இதில் வழங்கியது `@modelcontextprotocol/sdk`. v2 அவற்றைப் பிரிக்கிறது:

| தொகுப்பு | பதிப்பு | அதிலிருந்து இறக்குமதி செய்வது |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio இதில் உள்ளது `./stdio` துணைப்பாதை: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio இதில் உள்ளது `./stdio` துணைப்பாதை: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` மாறிலிகள். |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node அடாப்டருக்குத் தனியான பதிப்புத் தொடர் உள்ளது. |

codemod-ஐ தொகுப்பின் மூலக் கோப்பகத்தில் இயக்குங்கள்; `./src`இல் அல்ல; ஏனெனில் அது இதையும் மீண்டும் எழுதுகிறது
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod பெரும்பாலான பெயர் மாற்றங்களைக் கையாளும். நீங்கள் கவனிக்கக்கூடியவை:

- **Stdio இறக்குமதிகள் துணைப்பாதைக்கு மாறும்**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` ஆக மாறும்
  `@modelcontextprotocol/client/stdio`.
- **மாறக்கூடிய அளவுருக்களைக் கொண்ட `server.tool()` நீக்கப்பட்டுள்ளது**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). இதைப் பயன்படுத்துங்கள் `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` இப்போது `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). உள்ளூர் தோல்விகள் `SdkError`ஆகவும், HTTP தோல்விகள்
  `SdkHttpError` வகை வரையறுக்கப்பட்ட `.status`.

## படி 2: மேம்படுத்தல் மட்டும் இன்னும் 2025-11-25 நெறிமுறையையே பேசுகிறது

தொகுப்புகளை மாற்றுவது தகவல் பரிமாற்றத்தை மாற்றாது. மேம்படுத்தல் வழிகாட்டியின் படி 7 இதைத் தெளிவாகக் கூறுகிறது
(`SKILL.md` L38-44): இன்னும் இதை அழைக்கும் சேவையகம்
`server.connect(new StdioServerTransport())` 2025-ஆம் ஆண்டுக் காலக் கிளையன்ட்களுக்கு மட்டுமே சேவை செய்கிறது; மேலும்
“2026-07-28 பதிப்பில் நிலைநிறுத்தப்பட்ட கிளையன்ட் இதனுடன் இணைக்க முடியாது”. கிளையன்ட் தரப்பில்,
“இயல்பாக `Client.connect()` அதே 2025-ஆம் ஆண்டுக் கால `initialize` கைகுலுக்கலை
v1.x போலவே, பைட்-டு-பைட் செய்கிறது” (L43-44).

ஆகவே, கையால் உருவாக்கப்பட்ட இயல்புநிலை கிளையன்ட் இன்னும் பழைய கிளையன்ட்தான்:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## படி 3: கிளையன்டில் இதை இயக்குங்கள்

சேர்க்கவும் `versionNegotiation` கிளையன்ட் விருப்பங்களில் (L47-58;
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

`VersionNegotiationMode` உள்ளது `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
மற்றும் `getNegotiatedProtocolVersion()` இல் உள்ளன `client.ts` L1397 மற்றும் L1386.

| `mode` | 2025-ஐ மட்டுமே ஆதரிக்கும் இணைப்பக்கத்துடன் என்ன நிகழும் |
| --- | --- |
| இல்லாதது அல்லது `'legacy'` (இயல்புநிலை) | ஆய்வு இல்லை. `initialize`, v1-இல் உள்ளதைப் போல. |
| `'auto'` | ஆய்வு செய்கிறது `server/discover`, பின்னர் இதற்குத் திரும்புகிறது `initialize`. `getProtocolEra()` திருப்பி அளிக்கிறது `'legacy'`. |
| `{ pin: '2026-07-28' }` | மாற்று வழி இல்லை. `connect()` இதனுடன் நிராகரிக்கிறது `SdkError(EraNegotiationFailed)` (L57-58; “pin mode-இல் மாற்று வழி இல்லை” என்பது `versionNegotiation.ts` L528-530). |

இந்தச் சோதனையின் “அமைதியான தரமிறக்கம் தோல்வியடையும்” விதி, SDK-யில் உள்ளமைக்கப்பட்டுள்ளது.

### எதை `'auto'` காலகட்டத்திற்கான சான்றாகக் கருதுகிறது

வழிகாட்டியின் ஆய்வுக் கொள்கை (L68-89) விவரக்குறிப்பின் விதிகளுடன் ஒத்துப்போகிறது:
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
மற்றும்
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
பின்தங்கிய இணக்கத்தன்மை விதிகள்; மேலும் அங்கீகாரத்தில் Python SDK 2.3.0-ஐவிடக் கண்டிப்பானது:

- **அங்கீகாரம் காலகட்டத்தைத் தேர்ந்தெடுக்காது.** “ஒரு HTTP `401` அல்லது `403` ஆய்வை நிராகரிப்பது
  காலகட்டத்திற்கான சான்றாகாது.” `connect()` இதனுடன் நிராகரிக்கிறது `SdkHttpError` அதன் குறியீடு
  `ClientHttpAuthentication` அல்லது `ClientHttpForbidden`; மேலும் மாற்று வழிக்குத் திரும்பாது
  (L75-82). மூலத்தில், ஆய்வு இதை இவ்வாறு வகைப்படுத்துகிறது `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx பதிலும் காலகட்டத்திற்கான சான்றல்ல.** இதனுடன் நிராகரிக்கிறது
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **காலக்கெடு முடிவதன் விளைவு போக்குவரத்து முறையைப் பொறுத்தது.** க்குள் பதில் வராவிட்டால், அது பழைய பதிப்பாகக் கருதப்படும்; எனவே கிளையன்ட் மாற்று வழிக்குத் திரும்பும். HTTP-இல், இது இதனுடன் நிராகரிக்கிறது `timeoutMs`
  ; ஆகவே கிளையன்ட் மாற்று வழிக்குத் திரும்பும். HTTP-இல், இது இதனுடன் நிராகரிக்கிறது
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` இல் உள்ளது
  `versionNegotiation.ts` L53.
- **stdio ஆய்வு உடன்பிறப்புச் செயல்முறையில் இயங்குகிறது.** இல் `StdioClientTransport`,
  SDK குறுகிய காலம் மட்டுமே இயங்கும் இரண்டாவது செயல்முறையிலிருந்து ஆய்வு செய்கிறது. உங்கள் அமர்வின் சொந்த செயல்முறை
  ஒருபோதும் காணாது `server/discover` (L91-98). rmcp சேவையகங்கள் ஏன் வெளியேறுகின்றன என்பதற்கான வழிகாட்டியின் விளக்கம்
  வருவதற்கு முன் வரும் எந்தக் கோரிக்கைக்கும் `initialize`. ஆகவே, TypeScript-இல் கம்பி-தகவல்
  பதிவுசெய்தால், இந்த ஆய்வகத்தின் Python தடம் காட்டுவது போல மாற்று வழிக்கான ஆய்வைக் காட்டாது
  உடன்பிறப்புச் செயல்முறையைப் பதிவுசெய்யுங்கள் அல்லது சரிபாருங்கள் `getProtocolEra()`.

வழிகாட்டி, யார் இயல்புநிலையாக இதைப் பயன்படுத்தக் கூடாது என்றும் கூறுகிறது `'auto'`: ஒவ்வொரு அழைப்பிற்கும் புதிய செயல்முறையை உருவாக்கும் CLI
மற்றும் பிழைத்திருத்தக் கருவிகள்; ஏனெனில் ஆய்வு பதிவுசெய்யப்பட்ட உரையாடல் பதிவுகளை மாற்றுகிறது (L118-123).

## படி 4: சேவையகத்தில் இரு காலகட்டங்களுக்கும் சேவை செய்யுங்கள்

இல் உருவாக்கப்பட்ட சேவையகம் `McpServer` மாறாது. அதன் நுழைவுப் புள்ளிதான் மாறும்.

**Stdio.** இதற்குப் பதிலாகப் பயன்படுத்துங்கள் `await server.connect(new StdioServerTransport())` இதை
`serveStdio(() => buildServer())` இலிருந்து `@modelcontextprotocol/server/stdio`
(L197-213). 2025-ஆம் ஆண்டுக் கால இணைப்புகளை நிராகரிக்க இதைப் பயன்படுத்துங்கள் `{ legacy: 'reject' }` விருப்பம்
என அறிவிக்கப்பட்டுள்ளது `legacy?: 'serve' | 'reject'` இல்
`packages/server/src/server/serveStdio.ts` L98; மேலும் `serveStdio` L375-இல் உள்ளது.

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

**HTTP.** பயன்படுத்துங்கள் `createMcpHandler(factory)` இலிருந்து `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). இதன் இயல்புநிலை `legacy: 'stateless'`
அமர்வுகள் இல்லாமல் 2025-ஆம் ஆண்டுக் காலக் கோரிக்கைகளுக்குச் சேவை செய்கிறது; மேலும் `'reject'` அவற்றை நிராகரிக்கிறது
(`createMcpHandler.ts` L168). Node-இல், இதை ஒருமுறை இதனுடன் இணைக்கவும் `toNodeHandler(handler)`
இலிருந்து `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). அமர்வு கொண்ட v1 HTTP சேவையகம் இருந்தால், 2025 போக்குவரத்தை இதன் வழியாக அதற்குத் திருப்பிவிடுங்கள்
`isLegacyRequest(request)` இதற்கு முன்னால் `{ legacy: 'reject' }` கையாளி
(L157-174).

SDK-யின் சொந்த
[இரு காலகட்டங்களுக்கான எடுத்துக்காட்டு](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
இரண்டையும் காட்டுகிறது: `serveStdio(buildServer)` (`server.ts` L47) மற்றும்
`createMcpHandler(buildServer)` (`server.ts` L50), இணைக்கும் கிளையன்டுடன்
ஒருமுறை `mode: 'legacy'` மற்றொரு முறை `mode: 'auto'` (`client.ts` L24-43).

## படி 5: பகிரப்பட்ட உரையாடல் பதிவை இயக்குங்கள்

இந்த [நிலையற்ற மையப் பாடத்தின் TypeScript தீர்வு](../../17-stateless-core/solution/typescript/README.md)
ஏற்கனவே பயன்படுத்துகிறது `serveStdio(..., { legacy: 'reject' })` மற்றும்
`createMcpHandler(..., { legacy: 'reject' })` தொகுப்புகள் 2.4.0-இல் நிலைநிறுத்தப்பட்டுள்ளன
மேலும் Node அடாப்டர் 2.1.2-இல் உள்ளது. Node.js 26.14.0 மற்றும் Python 3.13.17-ஐப் பயன்படுத்துங்கள். இதிலிருந்து
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

எதிர்பார்க்கப்படுவது `Ran 1 test` மற்றும் `OK`. `npm test` இந்த உரையாடல் பதிவை இயக்குகிறது; இதற்குப் பிறகு
பாடத்தின் சொந்த `test_protocol.py`, மேலும் மாதிரி CI இயக்கங்களும் `npm test`. சோதனை
பகிரப்பட்ட
[கம்பி உரையாடல் பதிவை](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)மீண்டும் இயக்குகிறது; அதே பதிவை
மற்ற எல்லா மொழிகளும் மீண்டும் இயக்குகின்றன.

### அறியப்பட்ட சிக்கல்: SDK 2.4.0 stdio, திறக்கும்போது மட்டுமே பதிப்பைச் சரிபார்க்கிறது

கோரப்பட்ட பதிப்பைச் சேவையகம் செயல்படுத்தவில்லை என்றால், அது
**கண்டிப்பாக** பதிலளிக்க வேண்டும் என விவரக்குறிப்பு கூறுகிறது `UnsupportedProtocolVersionError`, மேலும் “சேவையகம்
ஒவ்வொரு கோரிக்கையையும் தனித்தனியாக ஏற்கிறது அல்லது நிராகரிக்கிறது”
([நெறிமுறைப் பதிப்பு பேச்சுவார்த்தை](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0-இல், `serveStdio` தொடக்கச் செய்திகளை மட்டுமே வகைப்படுத்துகிறது. அதன் பிறகு வரும்
முதல் நவீனக் கோரிக்கை `server/discover`என்பதாக இல்லாவிட்டால், இணைப்பு நிலைநிறுத்தப்படும்
; பின்னர் வரும் கோரிக்கைகள் பதிப்புச் சரிபார்ப்பின்றி நேரடியாகச் சேவையகத்திற்குச் செல்லும். உரையாடல் பதிவின்
படி `unsupported-version` க்குப் பிறகு `tools/list` இல்
`2026-07-28`, ஒரு `tools/list` என்று கூறியபோதும் `1900-01-01` முடிவைத் திருப்பி அளித்தது;
என்பதற்குப் பதிலாக `-32022`. ஒவ்வொரு கோரிக்கையையும் சரிபார்ப்பதால் HTTP கையாளி பாதிக்கப்படாது.

பாடத்தின் சேவையகம் இதைச் சிறியதொரு `VersionCheckedStdio`
போக்குவரத்து அடுக்கைப் பயன்படுத்தி தவிர்க்கிறது; அது இதன் வழியாக அனுப்பப்படுகிறது `serveStdio`இன் `transport` விருப்பம். இந்தப் போக்குவரத்து அடுக்கு
ஆதரிக்கப்படாத பதிப்பைக் கோரும் எந்தக் கோரிக்கைக்கும் `-32022` மற்றும்
`supported` மதிப்புகளுடன் பதிலளித்து, மற்ற அனைத்தையும் அப்படியே அனுப்பிவிடுகிறது. `requested` இதை நீக்குங்கள்
SDK வெளியீடு ஒன்று ஒவ்வொரு stdio கோரிக்கையையும் சரிபார்க்கத் தொடங்கியதும். **சரிபார்க்கப்படவில்லை:** என்பதை
பின்னர் வரும் SDK வெளியீடு சரிசெய்கிறதா என்பது. இந்தப்
பாடத்திலிருந்து மேல்நிலைப் பிரச்சினை எதுவும் பதிவுசெய்யப்படவில்லை.

## படி 6: பழைய இணைப்பக்கப் பயிற்சியை இயக்குங்கள்

இந்த [பழைய இணைப்பக்கத்திற்கான TypeScript தீர்வு](../solution/typescript/README.md) இயக்குகிறது
`@modelcontextprotocol/client` அதே உறையவைக்கப்பட்ட Python இணைப்பக்கங்களுடன் 2.4.0-ஐ
Python தீர்வைப் போலவே, கம்பியில் செல்லும் ஒவ்வொரு செய்தியையும் பதிவுசெய்கிறது. Node.js
26.14.0 மற்றும் Python 3.10 அல்லது அதற்குப் பிந்தைய பதிப்பைப் பயன்படுத்துங்கள். இதிலிருந்து
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

எதிர்பார்க்கப்படுவது `tests 30` மற்றும் `pass 30`. சோதனைகள் படி 3-இல் உள்ள பயன்முறை அட்டவணையை உறுதிப்படுத்துகின்றன:
`'auto'` 2026-07-28 இணைப்பக்கத்துடன் நவீன முறையிலேயே இருக்கும்; ஒவ்வொரு பழைய ஆய்வுப் பதிலுக்கும் `initialize`
எனத் திரும்பும்; மேலும் `{ pin: '2026-07-28' }` இதனுடன் நிராகரிக்கும்
`EraNegotiationFailed` க்கு முன்பே `initialize`. அவை மேலும் பின்வரும் விவரங்களையும் கவனித்தன;
படி 3-இன் குறிப்புகளில் இவை விளக்கப்படவில்லை:

- **உடன்பிறப்புச் செயல்முறை ஆய்வு, உங்கள் சொந்தத் தடத்தில் காலகட்டத்தைக் காட்டாது.** உடன்
  `StdioClientTransport`, அமர்வின் தடத்தில் `server/discover`இல்லாததால், அதை
  நிரூபிக்க முடியாது `2026-07-28` இன் வெற்று துணைவகுப்பு
  `StdioClientTransport` அமர்வின் சொந்தச் செயல்முறையிலேயே ஆய்வு செய்கிறது; அங்கு நீங்கள்
  அதைப் பதிவு செய்யலாம்.
- **403, `InsufficientScopeError`.** என வெளிப்படலாம்
  `SdkHttpError(ClientHttpForbidden)`உடனான 403
  `error="insufficient_scope"` மேலும் OAuth வழங்குநர் இல்லாதபோது,
  `InsufficientScopeError`என வெளிப்படும்; இது `SdkError`அல்ல. இரண்டுமே அனுப்புவதில்லை
  `initialize`.
- **stdio-வில், probe-இல் ஏற்படும் அனுமதிப் பிழை ஒரு protocol era-வைத் தேர்ந்தெடுக்கிறது.** ஒருவேளை அந்த
  probe-க்கு வந்தால் `-32010`, `'auto'` அதை legacy எனக் கருதி அனுப்புகிறது `initialize`.
  pin mode-ஐப் பயன்படுத்துங்கள், அல்லது fallback-ஐ நீங்களே மறுத்து, தீர்வின்
  `refusePermissionFallback()` அவ்வாறே செய்கிறது. இந்தக் காவல் இந்த ஆய்வகத்தின் நடைமுறை; இது
  விவரக்குறிப்பு விதி அல்ல.
- **வெளியீட்டுச் சரிபார்ப்புக்கு `listTools()` முதலில்.** `callTool()` நிராகரிக்கிறது
  கருவியின் ஒப்பந்தத்தை மீறும் கட்டமைக்கப்பட்ட உள்ளடக்கத்தை `outputSchema`, இரு காலகட்டங்களிலும், ஆனால்
  முந்தைய `listTools()` schema-ஐ cache செய்திருந்தால் மட்டுமே.

மீண்டும் செல்லுங்கள் [பாடத்தின் மேலோட்டம்](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->