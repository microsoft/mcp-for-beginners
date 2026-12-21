# TypeScript माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP सर्वर और क्लाइंट को v1 से स्थानांतरित करने के लिए इस कार्ड का उपयोग करें
`@modelcontextprotocol/sdk` पैकेज (2025-11-25 और उससे पहले) से v2.4.0 के
मॉड्यूलर पैकेजों (2026-07-28)तक। यहाँ दिए गए हर API नाम को SDK स्रोत के
[v2.4.0 टैग](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
के विरुद्ध जाँचा गया है।

> [!IMPORTANT]
> चरण 5 Node.js 26.14.0 और Python 3.13.14 के साथ चलाया गया था (2026-12-04)।
> अन्य स्निपेट अलग से नहीं चलाए गए। उनके API नाम और उद्धृत व्यवहार
> हर अनुभाग में लिंक किए गए टैग किए हुए स्रोत और दस्तावेज़ों से लिए गए हैं।

दो आधिकारिक गाइड ये हैं:

- [v1.x से v2 में अपग्रेड करना](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  पैकेजों में बदलाव।
- [2026-07-28 संशोधन का समर्थन करना](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  प्रोटोकॉल में बदलाव। नीचे दी गई पंक्ति संख्याएँ, जब तक अन्यथा न कहा गया हो, इसी फ़ाइल के लिए हैं।

## चरण 1: v1 मोनोलिथ को छोड़ें

v1 में सब कुछ शामिल था `@modelcontextprotocol/sdk`। v2 इसे विभाजित करता है:

| पैकेज | संस्करण | इससे आप क्या इम्पोर्ट करते हैं |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`। Stdio इस `./stdio` उपपथ पर है: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`। Stdio इस `./stdio` उपपथ पर है: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` कॉन्स्टेंट। |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`। Node adapter का अपना अलग संस्करण क्रम है। |

codemod को पैकेज की रूट डायरेक्टरी में चलाएँ, `./src`में नहीं, क्योंकि यह
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

को भी फिर से लिखता है। codemod अधिकांश नाम बदलने का काम संभाल लेता है। जिन बदलावों पर आपका ध्यान जाएगा:

- **Stdio इम्पोर्ट अब एक उपपथ में जाते हैं**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` बन जाता है
  `@modelcontextprotocol/client/stdio`.
- **वैरिएडिक `server.tool()` हटा दिया गया है**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)। उपयोग करें `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` अब है `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)। स्थानीय विफलताएँ `SdkError`हैं, और HTTP विफलताएँ
  `SdkHttpError` टाइप किए हुए `.status`.

## चरण 2: केवल अपग्रेड करने से अब भी 2025-11-25 प्रोटोकॉल ही चलता है

पैकेज बदलने से वायर प्रोटोकॉल नहीं बदलता। अपग्रेड गाइड के चरण 7 में यह स्पष्ट कहा गया है
(`SKILL.md` L38-44): ऐसा सर्वर जो अब भी कॉल करता है
`server.connect(new StdioServerTransport())` केवल 2025-युग के क्लाइंट को सेवा देता है, और
"2026-07-28 पर पिन किया हुआ क्लाइंट इससे कनेक्ट नहीं कर सकता"। क्लाइंट की ओर,
"डिफ़ॉल्ट रूप से `Client.connect()` वही 2025 वाला `initialize` हैंडशेक करता है
जो v1.x करता था, बाइट-दर-बाइट" (L43-44).

इसलिए हाथ से बनाया गया डिफ़ॉल्ट क्लाइंट अब भी एक लेगेसी क्लाइंट है:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## चरण 3: क्लाइंट पर इसे चालू करें

जोड़ें `versionNegotiation` क्लाइंट विकल्पों में (L47-58;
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

`VersionNegotiationMode` है `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
और `getNegotiatedProtocolVersion()` L1397 और L1386 पर हैं। `client.ts` 2025-तक सीमित पीयर के साथ क्या होता है

| `mode` | क्या होता है |
| --- | --- |
| अनुपस्थित या `'legacy'` (डिफ़ॉल्ट) | कोई प्रोब नहीं। `initialize`जैसा v1 में था। |
| `'auto'` | प्रोब करता है `server/discover`, फिर वापस `initialize`. `getProtocolEra()` लौटाता है `'legacy'`. |
| `{ pin: '2026-07-28' }` | कोई फ़ॉलबैक नहीं। `connect()` इसके साथ अस्वीकार करता है `SdkError(EraNegotiationFailed)` (L57-58; "पिन मोड में कोई फ़ॉलबैक नहीं" यहाँ `versionNegotiation.ts` L528-530). |

पिन वाली पंक्ति इस लैब का "साइलेंट डाउनग्रेड विफल होता है" नियम है, जो SDK में शामिल है।

### किसे `'auto'` युग के प्रमाण के रूप में मानता है

गाइड की प्रोब नीति (L68-89) विनिर्देश के
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
और
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
की बैकवर्ड-कम्पैटिबिलिटी के नियमों से मेल खाती है, और प्रमाणीकरण के मामले में Python SDK 2.3.0 से अधिक सख्त है:

- **प्रमाणीकरण कभी भी युग का चयन नहीं करता.** "कोई HTTP `401` या `403` प्रोब को अस्वीकार करना
  कभी भी युग का प्रमाण नहीं होता।" `connect()` एक `SdkHttpError` के साथ अस्वीकार करता है, जिसका कोड
  `ClientHttpAuthentication` या `ClientHttpForbidden`है, और फ़ॉलबैक नहीं करता
  (L75-82)। स्रोत में, प्रोब इसे इस रूप में वर्गीकृत करता है `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx भी युग का प्रमाण नहीं है.** इसके साथ अस्वीकार करता है
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **टाइमआउट ट्रांसपोर्ट पर निर्भर करते हैं.** stdio पर, यदि `timeoutMs`
  तक कोई जवाब न मिले, तो इसे लेगेसी माना जाता है और क्लाइंट फ़ॉलबैक करता है। HTTP पर, यह इसके साथ अस्वीकार करता है
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` यहाँ है
  `versionNegotiation.ts` L53.
- **stdio प्रोब एक सहायक प्रक्रिया में चलता है.** पर `StdioClientTransport`,
  SDK एक अल्पकालिक दूसरी प्रक्रिया से प्रोब करता है। आपके सत्र की अपनी प्रक्रिया
  कभी नहीं देखती `server/discover` (L91-98)। गाइड का कारण: rmcp सर्वर बाहर निकल जाते हैं
  इससे पहले आने वाले किसी भी अनुरोध पर `initialize`। इसलिए TypeScript वायर
  में फ़ॉलबैक की रिकॉर्डिंग प्रोब को उस तरह नहीं दिखाएगी जैसा इस लैब का Python ट्रेस
  दिखाता है। सहायक प्रक्रिया को रिकॉर्ड करें, या जाँचें `getProtocolEra()`.

गाइड यह भी बताती है कि किन्हें डिफ़ॉल्ट रूप से `'auto'`नहीं चुनना चाहिए: हर बार चलाए जाने वाले CLI
और डीबगिंग टूल, क्योंकि प्रोब रिकॉर्ड किए गए ट्रांसक्रिप्ट बदल देता है (L118-123).

## चरण 4: सर्वर पर दोनों युगों को सेवा दें

पर बनाया गया सर्वर `McpServer` नहीं बदलता। उसका एंट्री पॉइंट बदलता है।

**Stdio.** को बदलें `await server.connect(new StdioServerTransport())` से
`serveStdio(() => buildServer())` का उपयोग करके `@modelcontextprotocol/server/stdio`
(L197-213)। `{ legacy: 'reject' }` का उपयोग करके 2025-युग के कनेक्शन अनुरोधों को अस्वीकार करें।
विकल्प इस रूप में घोषित है `legacy?: 'serve' | 'reject'` पर
`packages/server/src/server/serveStdio.ts` L98, और `serveStdio` L375 पर है।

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

**HTTP.** उपयोग करें `createMcpHandler(factory)` से `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682)। इसका डिफ़ॉल्ट `legacy: 'stateless'`
बिना सत्रों के 2025-युग के अनुरोधों को सेवा देता है, और `'reject'` उन्हें अस्वीकार करता है
(`createMcpHandler.ts` L168)। Node पर, इसे एक बार इसके साथ रैप करें `toNodeHandler(handler)`
से `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129)। यदि आपके पास सत्र वाला v1 HTTP सर्वर है, तो 2025 ट्रैफ़िक को इसके साथ वहाँ भेजें
`isLegacyRequest(request)` एक `{ legacy: 'reject' }` हैंडलर के आगे
(L157-174).

SDK का अपना
[दोनों युगों वाला उदाहरण](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
दोनों दिखाता है: `serveStdio(buildServer)` (`server.ts` L47) और
`createMcpHandler(buildServer)` (`server.ts` L50), ऐसे क्लाइंट के साथ जो कनेक्ट करता है
एक बार इसके साथ `mode: 'legacy'` और एक बार इसके साथ `mode: 'auto'` (`client.ts` L24-43).

## चरण 5: साझा ट्रांसक्रिप्ट चलाएँ

यह [स्टेटलेस कोर पाठ का TypeScript समाधान](../../17-stateless-core/solution/typescript/README.md)
पहले से उपयोग करता है `serveStdio(..., { legacy: 'reject' })` और
`createMcpHandler(..., { legacy: 'reject' })` जिनके पैकेज 2.4.0 पर पिन किए गए हैं
और Node adapter 2.1.2 पर है। Node.js 26.14.0 और Python 3.13.17 का उपयोग करें। यहाँ से
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

अपेक्षा करें `Ran 1 test` और `OK`. `npm test` यह ट्रांसक्रिप्ट चलाता है
पाठ के अपने `test_protocol.py`के बाद, और नमूना CI रन `npm test`। परीक्षण
साझा
[वायर ट्रांसक्रिप्ट](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)को फिर से चलाता है, वही ट्रांसक्रिप्ट
जिसे हर दूसरी भाषा फिर से चलाती है।

### ज्ञात समस्या: SDK 2.4.0 stdio जाँच केवल कनेक्शन खोलते समय संस्करण जाँचता है

विनिर्देश कहता है कि यदि सर्वर अनुरोधित संस्करण लागू नहीं करता, तो उसे
**अनिवार्य रूप से** के साथ जवाब देना चाहिए `UnsupportedProtocolVersionError`और यह भी कि "सर्वर
हर अनुरोध को स्वतंत्र रूप से स्वीकार या अस्वीकार करता है"
([प्रोटोकॉल संस्करण नेगोशिएशन](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 में, `serveStdio` केवल शुरुआती संदेशों का वर्गीकरण करता है। पहले ऐसे आधुनिक अनुरोध के बाद जो
नहीं है `server/discover`, कनेक्शन पिन हो जाता है
और बाद के अनुरोध बिना किसी संस्करण जाँच के सीधे सर्वर तक पहुँचते हैं।
ट्रांसक्रिप्ट के `unsupported-version` चरण ने यह पकड़ लिया: `tools/list` पर
`2026-07-28`के बाद, `tools/list` का दावा करने वाले `1900-01-01` ने इसके बजाय परिणाम लौटाया
के `-32022`के बजाय। HTTP हैंडलर प्रभावित नहीं होता, क्योंकि वह हर अनुरोध की जाँच करता है।

पाठ का सर्वर एक छोटे `VersionCheckedStdio`
ट्रांसपोर्ट के ज़रिए इस समस्या से बचता है, जिसे पास किया जाता है `serveStdio`के `transport` विकल्प में। ट्रांसपोर्ट
किसी भी ऐसे अनुरोध का जवाब देता है जो असमर्थित संस्करण का दावा करता है, इसके साथ `-32022` और
`supported` तथा `requested` मान, और बाकी सब कुछ आगे भेज देता है।
इसे तब हटा दें जब SDK का कोई रिलीज़ हर stdio अनुरोध की जाँच करने लगे। **असत्यापित:** क्या कोई
बाद का SDK रिलीज़ इसे ठीक करता है। इस
कोर्स की ओर से कोई अपस्ट्रीम समस्या दर्ज नहीं की गई है।

## चरण 6: पुराने पीयर वाला अभ्यास चलाएँ

यह [TypeScript का पुराने पीयर वाला समाधान](../solution/typescript/README.md) चलाता है
`@modelcontextprotocol/client` उसी स्थिर Python पीयर के विरुद्ध 2.4.0
जिनका उपयोग Python समाधान करता है, और वायर पर हर संदेश रिकॉर्ड करता है। Node.js
26.14.0 और Python 3.10 या उसके बाद के संस्करण का उपयोग करें। यहाँ से
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

अपेक्षा करें `tests 30` और `pass 30`। परीक्षण चरण 3 की मोड तालिका की पुष्टि करते हैं:
`'auto'` 2026-07-28 पीयर के साथ आधुनिक बना रहता है, हर लेगेसी प्रोब जवाब पर फ़ॉलबैक करके `initialize`
हो जाता है, और `{ pin: '2026-07-28' }` के साथ अस्वीकार करता है
`EraNegotiationFailed` से पहले `initialize`। उन्होंने ये विवरण भी देखे,
जो चरण 3 के बुलेट में स्पष्ट रूप से नहीं बताए गए हैं:

- **सहायक प्रोब आपके अपने ट्रेस से युग छिपाता है.** के साथ
  `StdioClientTransport`, सत्र के ट्रेस में `server/discover`नहीं होता, इसलिए वह
  साबित नहीं कर सकता `2026-07-28` भी।
  `StdioClientTransport` का खाली उपवर्ग सत्र की अपनी प्रक्रिया में प्रोब करता है, जहाँ आप
  इसे रिकॉर्ड कर सकते हैं।
- **403, `InsufficientScopeError`.** के रूप में बाहर आ सकता है
  `SdkHttpError(ClientHttpForbidden)`साधारण 403 से
  `error="insufficient_scope"` मिलता है, लेकिन
  `InsufficientScopeError`और कोई OAuth प्रदाता न होने पर 403 से `SdkError`मिलता है, जो कि कोई
  `initialize`.
- **stdio पर, probe में permission error आने पर एक era चुना जाता है.** यदि
  probe को `-32010`, `'auto'` इसे legacy मानता है और भेजता है `initialize`.
  pin mode का उपयोग करें, या स्वयं fallback अस्वीकार करें, जैसा solution का
  `refusePermissionFallback()` करता है। यह guard इस lab का अभ्यास है, न कि
  spec का नियम।
- **आउटपुट validation के लिए `listTools()` पहले.** `callTool()` अस्वीकार करता है
  ऐसी संरचित सामग्री जो tool के `outputSchema`को, दोनों eras में, लेकिन
  केवल तभी जब पहले के `listTools()` ने schema कैश किया हो।

वापस जाएँ: [पाठ का अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->