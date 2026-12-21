# TypeScript स्थलांतर कार्ड

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

v1 मधील TypeScript MCP सर्व्हर आणि क्लायंटचे v2.4.0 मधील
`@modelcontextprotocol/sdk` पॅकेज (2025-11-25 आणि त्यापूर्वीच्या आवृत्त्यांमधून) याकडे स्थलांतर करण्यासाठी हे कार्ड वापरा
मॉड्युलर पॅकेजेस (2026-07-28). येथील प्रत्येक API नाव SDK स्रोताच्या
[v2.4.0 टॅग](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
शी पडताळले आहे.

> [!IMPORTANT]
> पायरी 5 Node.js 26.14.0 आणि Python 3.13.14 वापरून चालवली (2026-12-04).
> इतर स्निपेट्स स्वतंत्रपणे चालवलेले नाहीत. त्यांमधील API नावे आणि उद्धृत वर्तन
> प्रत्येक विभागात लिंक केलेल्या टॅग केलेल्या स्रोतावर आणि दस्तऐवजांवर आधारित आहे.

दोन अधिकृत मार्गदर्शिका या आहेत:

- [v1.x वरून v2 मध्ये अपग्रेड करणे](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  पॅकेज बदल.
- [2026-07-28 आवृत्तीला समर्थन देणे](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  प्रोटोकॉल बदल. खालील ओळींचे क्रमांक, नमूद नसल्यास, या फाइलचे आहेत.

## पायरी 1: v1 मोनोलिथ सोडा

v1 मध्ये सर्व काही `@modelcontextprotocol/sdk`मध्ये समाविष्ट होते. v2 मध्ये त्याचे विभाजन केले आहे:

| पॅकेज | आवृत्ती | त्यातून काय इम्पोर्ट करता |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio हे `./stdio` सबपाथमध्ये आहे: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio हे `./stdio` सबपाथमध्ये आहे: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` कॉन्स्टंट्स. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Node अ‍ॅडॅप्टरची आवृत्ती-मालिका स्वतंत्र आहे. |

कोडमॉड पॅकेजच्या रूटमध्ये चालवा, `./src`मध्ये नाही, कारण तो
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

कोडमॉड बहुतांश नामबदल हाताळतो. तुमच्या लक्षात येतील असे बदल:

- **Stdio इम्पोर्ट्स सबपाथमध्ये हलतात**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` असे होते
  `@modelcontextprotocol/client/stdio`.
- **व्हेरिएडिक `server.tool()` काढून टाकले आहे**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). वापरा `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` आता असे आहे `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). स्थानिक त्रुटी `SdkError`असतात, तर HTTP त्रुटी
  `SdkHttpError` टाइप केलेल्या `.status`.

## पायरी 2: फक्त अपग्रेड केल्याने अजूनही 2025-11-25 प्रोटोकॉलच वापरला जातो

पॅकेज बदलल्याने वायरवरील व्यवहार बदलत नाही. अपग्रेड मार्गदर्शिकेतील पायरी 7 मध्ये हे स्पष्ट केले आहे
(`SKILL.md` L38-44): अजूनही कॉल करणारा सर्व्हर
`server.connect(new StdioServerTransport())` फक्त 2025-युगातील क्लायंटना सेवा देतो, आणि
“2026-07-28 ला निश्चित केलेला क्लायंट त्याच्याशी कनेक्ट होऊ शकत नाही.” क्लायंटच्या बाजूला,
“डीफॉल्टनुसार `Client.connect()` तोच 2025 मधील `initialize` हँडशेक करतो
जो v1.x प्रमाणेच, बाइट-टू-बाइट सारखा असतो” (L43-44).

म्हणून स्वतः तयार केलेला डीफॉल्ट क्लायंट अजूनही जुना क्लायंटच असतो:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## पायरी 3: क्लायंटवर पर्याय सुरू करा

जोडा `versionNegotiation` क्लायंटच्या पर्यायांमध्ये (L47-58;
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

`VersionNegotiationMode` हे `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
आणि `getNegotiatedProtocolVersion()` येथे आहेत `client.ts` L1397 आणि L1386.

| `mode` | फक्त 2025 समर्थित असलेल्या पीअरशी संपर्क झाल्यावर काय होते |
| --- | --- |
| अनुपस्थित किंवा `'legacy'` (डीफॉल्ट) | तपासणी नाही. `initialize`, v1 प्रमाणे. |
| `'auto'` | तपासणी करते `server/discover`, त्यानंतर फॉलबॅक करते `initialize`. `getProtocolEra()` परत करते `'legacy'`. |
| `{ pin: '2026-07-28' }` | फॉलबॅक नाही. `connect()` यासह नाकारते `SdkError(EraNegotiationFailed)` (L57-58; “पिन मोडमध्ये फॉलबॅक नाही” हे `versionNegotiation.ts` L528-530 येथे). |

पिन असलेली ओळ हा या प्रयोगशाळेचा “शांतपणे डाउनग्रेड होणे अयशस्वी ठरते” हा नियम आहे; तो SDK मध्येच समाविष्ट आहे.

### काय `'auto'` युगाचा पुरावा मानते

मार्गदर्शिकेतील तपासणी धोरण (L68-89) स्पेसिफिकेशनमधील
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
आणि
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
मागील आवृत्त्यांशी सुसंगततेच्या नियमांशी जुळते; आणि प्रमाणीकरणाबाबत ते Python SDK 2.3.0 पेक्षा अधिक कडक आहे:

- **प्रमाणीकरणामुळे युगाची निवड कधीच होत नाही.** “HTTP `401` किंवा `403` तपासणी नाकारणे हा
  कधीही युगाचा पुरावा नसतो.” `connect()` यासह नाकारते `SdkHttpError` ज्याचा कोड
  `ClientHttpAuthentication` किंवा `ClientHttpForbidden`असतो, आणि फॉलबॅक करत नाही
  (L75-82). स्रोतामध्ये, तपासणी त्याचे वर्गीकरण `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx हा देखील युगाचा पुरावा नाही.** यासह नाकारते
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **टाइमआउट्स ट्रान्सपोर्टवर अवलंबून असतात.** वेळेत उत्तर न मिळाल्यास stdio मध्ये जुनी आवृत्ती मानली जाते, त्यामुळे क्लायंट फॉलबॅक करतो. HTTP मध्ये, ते नकार देते `timeoutMs`
  L83-87
  `SdkError(RequestTimeout)` (येथे आहे). `timeoutMs` L53.
  `versionNegotiation.ts` stdio तपासणी सहप्रक्रियेत चालते
- **येथे.** , `StdioClientTransport`SDK अल्पकाळ चालणाऱ्या दुसऱ्या प्रक्रियेतून तपासणी करतो. तुमच्या सत्राची स्वतःची प्रक्रिया
  कधीही पाहत नाही
  L91-98 `server/discover` (. मार्गदर्शिकेतील कारण: विनंती येण्यापूर्वीच rmcp सर्व्हर बंद होतात). त्यामुळे TypeScript मधील वायर
  रेकॉर्डिंगमध्ये फॉलबॅकची तपासणी या प्रयोगशाळेतील Python ट्रेसप्रमाणे दिसणार `initialize`नाही. सहप्रक्रिया रेकॉर्ड करा, किंवा तपासा
  मार्गदर्शिका असेही सांगते की कोणासाठी डीफॉल्ट म्हणून
  वापरू नये: प्रत्येक इन्व्होकेशनसाठी नवीन प्रक्रिया सुरू करणारे CLI `getProtocolEra()`.

आणि डीबगिंग टूल्स, कारण तपासणीमुळे रेकॉर्ड केलेले ट्रान्सक्रिप्ट बदलतात `'auto'`L118-123
पायरी 4: सर्व्हरवर दोन्ही युगांना सेवा द्या (यावर तयार केलेला सर्व्हर).

## बदलत नाही. त्याचा एंट्री पॉइंट बदलतो.

Stdio `McpServer` याऐवजी वापरा

**यासह.** मधून `await server.connect(new StdioServerTransport())` L197-213
`serveStdio(() => buildServer())` . 2025-युगातील कनेक्शन नाकारण्यासाठी `@modelcontextprotocol/server/stdio`
(पास करा. हा)पर्याय येथे घोषित केला आहे `{ legacy: 'reject' }` L98 येथे, आणि
L375 येथे आहे. `legacy?: 'serve' | 'reject'` HTTP
`packages/server/src/server/serveStdio.ts` वापरा `serveStdio` मधून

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

**L138-155;.** L682 `createMcpHandler(factory)` . त्याची डीफॉल्ट सेटिंग `@modelcontextprotocol/server`
(सत्रांशिवाय 2025-युगातील विनंत्या स्वीकारते, आणि `createMcpHandler.ts` त्या नाकारते)L168 `legacy: 'stateless'`
. Node वर, एकदाच याला रॅप करा `'reject'` मधून
(`createMcpHandler.ts` L176;)L129 `toNodeHandler(handler)`
. तुमच्याकडे सत्राधारित v1 HTTP सर्व्हर असल्यास, त्याच्या पुढे `@modelcontextprotocol/node` (ठेवून 2025 ट्रॅफिक त्याच्याकडे पाठवा `packages/middleware/node/src/toNodeHandler.ts`
हँडलर)L157-174
`isLegacyRequest(request)` SDK चे स्वतःचे `{ legacy: 'reject' }` दोन्ही युगांचे उदाहरण
(दोन्ही दाखवते:).

L47
[आणि](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L50 `serveStdio(buildServer)` (`server.ts` , अशा क्लायंटसह जो कनेक्ट होतो) एकदा
`createMcpHandler(buildServer)` (`server.ts` आणि एकदा)L24-43
पायरी 5: सामायिक ट्रान्सक्रिप्ट चालवा `mode: 'legacy'` ही `mode: 'auto'` (`client.ts` स्टेटलेस कोअर धड्याची TypeScript सोल्यूशन).

## आधीच वापरते

आणि [पॅकेजेस 2.4.0 वर निश्चित करून](../../17-stateless-core/solution/typescript/README.md)
तसेच Node अ‍ॅडॅप्टर 2.1.2 वर ठेवते. Node.js 26.14.0 आणि Python 3.13.17 वापरा. येथून `serveStdio(..., { legacy: 'reject' })` अपेक्षा करा
`createMcpHandler(..., { legacy: 'reject' })` आणि
धड्याच्या
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

नंतर हा ट्रान्सक्रिप्ट चालवते `Ran 1 test` स्वतःच्या `OK`. `npm test` , आणि नमुना CI चालवते
. ही चाचणी `test_protocol.py`सामायिक `npm test`वायर ट्रान्सक्रिप्ट
पुन्हा चालवते
[, तोच ट्रान्सक्रिप्ट](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)इतर प्रत्येक भाषा पुन्हा चालवते.
ज्ञात समस्या: SDK 2.4.0 stdio आवृत्ती फक्त उघडताना तपासते

### स्पेसिफिकेशननुसार, सर्व्हरने विनंती केलेली आवृत्ती लागू केली नसेल, तर त्याने

अनिवार्यपणे
**यासह उत्तर द्यावे** , आणि “सर्व्हर `UnsupportedProtocolVersionError`प्रत्येक विनंती स्वतंत्रपणे स्वीकारतो किंवा नाकारतो”
प्रोटोकॉल आवृत्तीचे वाटाघाटीकरण
([SDK 2.4.0 मध्ये,](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

फक्त सुरुवातीच्या संदेशांचे वर्गीकरण करते. पहिल्या आधुनिक विनंतीनंतर, जी `serveStdio` नसते
, कनेक्शन निश्चित होते `server/discover`आणि त्यानंतरच्या विनंत्या आवृत्ती तपासणीशिवाय थेट सर्व्हरकडे जातात. ट्रान्सक्रिप्टमधील
पायरीने हे पकडले: येथे
नंतर `unsupported-version` असा दावा करणाऱ्या `tools/list` ने
`2026-07-28`ऐवजी परिणाम परत केला `tools/list` चा `1900-01-01` . HTTP हँडलरवर याचा परिणाम होत नाही, कारण तो प्रत्येक विनंती तपासतो.
धड्याचा सर्व्हर एका छोट्या `-32022`ट्रान्सपोर्टचा वापर करून यावर उपाय करतो; तो

च्या `VersionCheckedStdio`
पर्यायातून दिला जातो. ट्रान्सपोर्ट `serveStdio`असमर्थित आवृत्तीचा दावा करणाऱ्या कोणत्याही विनंतीला `transport` असे उत्तर देतो, आणि
तसेच `-32022` मूल्ये देतो; बाकी सर्व विनंत्या पुढे पाठवतो. प्रत्येक stdio विनंती तपासणारी SDK आवृत्ती प्रसिद्ध झाल्यावर
`supported` हे काढून टाका. `requested` पडताळलेले नाही
SDK ची पुढील आवृत्ती ही समस्या सोडवते का. या **अभ्यासक्रमातून अपस्ट्रीममध्ये कोणतीही समस्या नोंदवलेली नाही.:** पायरी 6: जुन्या पीअरचा सराव चालवा
ही
TypeScript जुन्या-पीअरची सोल्यूशन

## चालवते

2.4.0 ला त्याच गोठवलेल्या Python पीअर्सविरुद्ध, जे [Python सोल्यूशन वापरते; आणि वायरवरील प्रत्येक संदेशाची नोंद करते. Node.js](../solution/typescript/README.md) 26.14.0 आणि Python 3.10 किंवा नंतरची आवृत्ती वापरा. येथून
`@modelcontextprotocol/client` अपेक्षा करा
आणि
. चाचण्या पायरी 3 मधील मोड टेबलची पुष्टी करतात:
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

2026-07-28 पीअरविरुद्ध आधुनिकच राहते, प्रत्येक जुन्या तपासणीच्या उत्तरासाठी `tests 30` कडे फॉलबॅक करते, आणि `pass 30`यासह नाकारते
`'auto'` आधी `initialize`
. त्यांनी हे तपशीलही नोंदवले, `{ pin: '2026-07-28' }` जे पायरी 3 मधील बुलेटमध्ये स्पष्ट केलेले नाहीत:
`EraNegotiationFailed` सहप्रक्रियेतील तपासणी तुमच्या स्वतःच्या ट्रेसमध्ये युग लपवते `initialize`यासह
, सत्राच्या ट्रेसमध्ये

- **नसते, त्यामुळे ते.** सिद्ध करू शकत नाही
  `StdioClientTransport`यापैकी कोणतेही. याचे रिकामे सबक्लास `server/discover`सत्राच्या स्वतःच्या प्रक्रियेत तपासणी करते, जिथे तुम्ही
  त्याची नोंद करू शकता. `2026-07-28` 403 प्रतिसाद
  `StdioClientTransport` म्हणून बाहेर पडू शकतो
  साधा 403 प्रतिसाद
- **देतो, पण `InsufficientScopeError`.** असलेला आणि OAuth प्रदाता नसलेला 403 प्रतिसाद
  `SdkHttpError(ClientHttpForbidden)`देतो; आणि तो
  `error="insufficient_scope"` नसतो
  `InsufficientScopeError`. यांपैकी कोणताही संदेश पाठवत नाही `SdkError`.
  `initialize`.
- **stdio मध्ये, probe वरील permission error मुळे एक युग निश्चितपणे निवडले जाते.** जर
  probe ला `-32010`, `'auto'` त्याला legacy समजते आणि पाठवते `initialize`.
  pin mode वापरा, किंवा fallback स्वतः नाकारा, जसे solution चा
  `refusePermissionFallback()` प्रमाणेच करा. हा guard या lab मधील पद्धत आहे, spec मधील
  नियम नाही.
- **आउटपुट प्रमाणीकरणाला `listTools()` प्रथम.** `callTool()` नाकारते
  साधनाच्या नियमांचे उल्लंघन करणारा संरचित आशय `outputSchema`दोन्ही युगांमध्ये, पण
  फक्त तेव्हाच, जेव्हा आधीच्या `listTools()` ने schema कॅश केले होते.

परत जा [धड्याच्या आढाव्याकडे](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->