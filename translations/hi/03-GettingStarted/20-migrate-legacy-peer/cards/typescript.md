# TypeScript माइग्रेशन कार्ड

> यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस कार्ड का उपयोग TypeScript MCP सर्वर और क्लाइंट को v1 से स्थानांतरित करने के लिए करें
`@modelcontextprotocol/sdk` पैकेज (2025-11-25 और उससे पहले) से v2.4.0 के
मॉड्यूलर पैकेजों (2026-07-28)। यहाँ हर API नाम की जाँच
[v2.4.0 टैग](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
SDK स्रोत से की गई थी।

> [!IMPORTANT]
> चरण 5 Node.js 26.14.0 और Python 3.13.14 के साथ चलाया गया (2026-12-04)।
> अन्य स्निपेट अलग से नहीं चलाए गए। उनके API नाम और उद्धृत व्यवहार
> हर अनुभाग में लिंक किए गए टैग किए गए स्रोत और दस्तावेज़ों से लिए गए हैं।

दो आधिकारिक गाइड हैं:

- [v1.x से v2 में अपग्रेड करना](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  पैकेज का स्थानांतरण।
- [2026-07-28 संशोधन का समर्थन करना](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  प्रोटोकॉल का स्थानांतरण। नीचे दी गई पंक्ति संख्याएँ, जब तक अन्यथा न कहा जाए, इसी फ़ाइल के लिए हैं।

## चरण 1: v1 के मोनोलिथ को छोड़ें

v1 में सब कुछ शामिल था `@modelcontextprotocol/sdk`। v2 इसे विभाजित करता है:

| पैकेज | संस्करण | इससे क्या आयात करते हैं |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`। Stdio यहाँ है `./stdio` सबपाथ: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`। Stdio यहाँ है `./stdio` सबपाथ: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` कॉन्स्टेंट। |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`। Node अडैप्टर का अपना अलग संस्करण क्रम है। |

कोडमॉड पैकेज रूट पर चलाएँ, न कि `./src`पर, क्योंकि यह
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

कोडमॉड अधिकांश नाम बदलने का काम करता है। आपको ये बदलाव नज़र आएँगे:

- **Stdio इंपोर्ट अब सबपाथ से आते हैं**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` बन जाता है
  `@modelcontextprotocol/client/stdio`.
- **वेरिएडिक `server.tool()` हटा दिया गया है**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)। उपयोग करें `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` अब है `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)। स्थानीय विफलताएँ `SdkError`और HTTP विफलताएँ
  `SdkHttpError` टाइप किए गए `.status`.

## चरण 2: केवल अपग्रेड करने से अब भी 2025-11-25 ही इस्तेमाल होता है

पैकेज स्थानांतरित करने से वायर प्रोटोकॉल नहीं बदलता। अपग्रेड गाइड के चरण 7 में यही कहा गया है
(`SKILL.md` L38-44): ऐसा सर्वर जो अब भी कॉल करता है
`server.connect(new StdioServerTransport())` केवल 2025-युग के क्लाइंटों को सेवा देता है, और
"2026-07-28 पर पिन किया गया क्लाइंट इससे कनेक्ट नहीं हो सकता"। क्लाइंट की ओर,
"डिफ़ॉल्ट रूप से `Client.connect()` वही 2025 वाला `initialize` हैंडशेक करता है
जैसा v1.x करता है, बाइट-दर-बाइट" (L43-44).

इसलिए हाथ से बनाया गया डिफ़ॉल्ट क्लाइंट अब भी पुराना क्लाइंट है:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## चरण 3: क्लाइंट पर इसे सक्षम करें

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
और `getNegotiatedProtocolVersion()` यहाँ हैं `client.ts` L1397 और L1386।

| `mode` | केवल 2025 का समर्थन करने वाले पीयर के साथ क्या होता है |
| --- | --- |
| अनुपस्थित या `'legacy'` (डिफ़ॉल्ट) | कोई जाँच नहीं। `initialize`जैसा v1 में। |
| `'auto'` | जाँच करता है `server/discover`और फिर वापस जाता है `initialize`. `getProtocolEra()` लौटाता है `'legacy'`. |
| `{ pin: '2026-07-28' }` | कोई फ़ॉलबैक नहीं। `connect()` इसके साथ अस्वीकार करता है `SdkError(EraNegotiationFailed)` (L57-58; "पिन मोड में फ़ॉलबैक नहीं" यहाँ `versionNegotiation.ts` L528-530). |

पिन वाली पंक्ति इस प्रयोगशाला का "बिना सूचना के डाउनग्रेड विफल होता है" नियम है, जो SDK में बनाया गया है।

### क्या `'auto'` युग के साक्ष्य के रूप में मानता है

गाइड की जाँच नीति (L68-89) विनिर्देश के
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
और
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
पिछली-संगतता के नियमों से मेल खाती है, और प्रमाणीकरण के मामले में Python SDK 2.3.0 से अधिक सख्त है:

- **प्रमाणीकरण कभी भी युग का चयन नहीं करता.** "HTTP `401` या `403` जाँच को अस्वीकार करना
  कभी भी युग का साक्ष्य नहीं है"। `connect()` एक `SdkHttpError` जिसका कोड है
  `ClientHttpAuthentication` या `ClientHttpForbidden`के साथ अस्वीकार करता है, और फ़ॉलबैक नहीं करता
  (L75-82)। स्रोत में, जाँच इसे इस रूप में वर्गीकृत करती है `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx भी युग का साक्ष्य नहीं है.** इसके साथ अस्वीकार करता है
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **टाइमआउट ट्रांसपोर्ट पर निर्भर करते हैं.** stdio पर, यदि `timeoutMs`
  तक कोई जवाब न मिले, तो इसका अर्थ पुराना संस्करण है, इसलिए क्लाइंट फ़ॉलबैक करता है। HTTP पर, यह इसके साथ अस्वीकार करता है
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` यहाँ है
  `versionNegotiation.ts` L53।
- **stdio जाँच एक सहायक प्रक्रिया में चलती है.** पर `StdioClientTransport`SDK एक अल्पकालिक दूसरी प्रक्रिया से जाँच करता है। आपके सत्र की अपनी प्रक्रिया
  कभी नहीं देखती
  L91-98 `server/discover` (। गाइड का कारण: rmcp सर्वर)किसी भी ऐसे अनुरोध पर बाहर निकल जाते हैं जो
  से पहले आता है। इसलिए TypeScript वायर `initialize`फ़ॉलबैक की रिकॉर्डिंग में जाँच वैसी नहीं दिखेगी जैसी इस प्रयोगशाला के Python ट्रेस में
  दिखती है। सहायक प्रक्रिया को रिकॉर्ड करें, या जाँचें
  । गाइड यह भी बताती है कि किन्हें डिफ़ॉल्ट रूप से `getProtocolEra()`.

नहीं चुनना चाहिए: हर आह्वान पर शुरू होने वाले CLI `'auto'`और डिबगिंग टूल, क्योंकि जाँच रिकॉर्ड किए गए ट्रांसक्रिप्ट बदल देती है
L118-123 (चरण 4: सर्वर पर दोनों युगों को सेवा दें).

## इस पर बनाया गया सर्वर

बदलता नहीं है। उसका एंट्री पॉइंट बदलता है। `McpServer` Stdio

**को इससे बदलें.** से `await server.connect(new StdioServerTransport())` L197-213
`serveStdio(() => buildServer())` । 2025-युग के कनेक्शन अनुरोधों को अस्वीकार करने के लिए पास करें `@modelcontextprotocol/server/stdio`
(विकल्प को इस रूप में घोषित किया गया है)यहाँ `{ legacy: 'reject' }` L98 पर, और
L375 पर है। `legacy?: 'serve' | 'reject'` HTTP
`packages/server/src/server/serveStdio.ts` इस्तेमाल करें `serveStdio` से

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

**L138-155;.** L682 `createMcpHandler(factory)` । इसका डिफ़ॉल्ट व्यवहार `@modelcontextprotocol/server`
(2025-युग के अनुरोधों को सत्रों के बिना सेवा देना है, और `createMcpHandler.ts` उन्हें अस्वीकार करना)L168 `legacy: 'stateless'`
है। Node पर, इसे एक बार रैप करें `'reject'` से
(`createMcpHandler.ts` L176;)L129 `toNodeHandler(handler)`
। अगर आपके पास सत्र वाला v1 HTTP सर्वर है, तो 2025 ट्रैफ़िक को उसके पास भेजें, इसके आगे `@modelcontextprotocol/node` (एक `packages/middleware/node/src/toNodeHandler.ts`
हैंडलर)L157-174
`isLegacyRequest(request)` SDK का अपना `{ legacy: 'reject' }` दोनों युगों का उदाहरण
(दोनों दिखाता है:).

L47
[और](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L50 `serveStdio(buildServer)` (`server.ts` के साथ, ऐसा क्लाइंट जो कनेक्ट करता है) एक बार इसके साथ
`createMcpHandler(buildServer)` (`server.ts` और एक बार इसके साथ)L24-43
चरण 5: साझा ट्रांसक्रिप्ट चलाएँ `mode: 'legacy'` यह `mode: 'auto'` (`client.ts` स्टेटलेस कोर पाठ का TypeScript समाधान).

## पहले से उपयोग करता है

और [पैकेज 2.4.0 पर पिन किए हुए हैं](../../17-stateless-core/solution/typescript/README.md)
और Node अडैप्टर 2.1.2 पर है। Node.js 26.14.0 और Python 3.13.17 उपयोग करें। यहाँ से `serveStdio(..., { legacy: 'reject' })` अपेक्षा करें
`createMcpHandler(..., { legacy: 'reject' })` और
पाठ के अपने
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

के बाद यह ट्रांसक्रिप्ट चलाता है `Ran 1 test` और नमूना CI रन `OK`. `npm test` । परीक्षण
साझा `test_protocol.py`वायर ट्रांसक्रिप्ट को फिर से चलाते हैं `npm test`वही ट्रांसक्रिप्ट
जिसे हर दूसरी भाषा फिर से चलाती है।
[ज्ञात समस्या: SDK 2.4.0 stdio जाँच में संस्करण केवल खोलते समय जाँचा जाता है](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)विनिर्देश कहता है कि यदि सर्वर अनुरोधित संस्करण लागू नहीं करता, तो उसे
अनिवार्य रूप से

### के साथ जवाब देना चाहिए, और यह कि "सर्वर

हर अनुरोध को स्वतंत्र रूप से स्वीकार या अस्वीकार करता है"
**प्रोटोकॉल संस्करण बातचीत** SDK 2.4.0 में, `UnsupportedProtocolVersionError`केवल शुरुआती संदेशों का वर्गीकरण करता है। पहले ऐसे आधुनिक अनुरोध के बाद जो
नहीं है
([कनेक्शन पिन हो जाता है](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

और बाद के अनुरोध बिना संस्करण जाँच के सीधे सर्वर तक पहुँचते हैं। ट्रांसक्रिप्ट के `serveStdio` चरण ने यह पकड़ लिया: इसके बाद
पर `server/discover`का दावा करने वाले
ने परिणाम लौटाया, बजाय
के। HTTP हैंडलर इससे प्रभावित नहीं होता, क्योंकि वह हर अनुरोध की जाँच करता है। `unsupported-version` पाठ का सर्वर एक छोटे `tools/list` ट्रांसपोर्ट से इस समस्या का समाधान करता है, जिसे
`2026-07-28`के `tools/list` विकल्प से पास किया जाता है। ट्रांसपोर्ट `1900-01-01` किसी भी ऐसे अनुरोध का जवाब देता है जो असमर्थित संस्करण का दावा करता है, इसके साथ
और `-32022`मानों के साथ, और बाकी सब कुछ आगे भेज देता है।

इसे हटा दें `VersionCheckedStdio`
जब कोई SDK रिलीज़ हर stdio अनुरोध की जाँच करने लगे। `serveStdio`असत्यापित `transport` कि कोई
बाद की SDK रिलीज़ इसे ठीक करती है या नहीं। इस `-32022` पाठ्यक्रम से कोई अपस्ट्रीम समस्या दर्ज नहीं की गई है।
`supported` चरण 6: पुराने पीयर वाला अभ्यास चलाएँ `requested` यह
TypeScript पुराने-पीयर का समाधान **चलाता है:** 2.4.0 को उसी स्थिर Python पीयर के साथ जिनका उपयोग
Python समाधान करता है, और वायर पर हर संदेश रिकॉर्ड करता है। Node.js
26.14.0 और Python 3.10 या उसके बाद का संस्करण उपयोग करें। यहाँ से

## अपेक्षा करें

और [। परीक्षण चरण 3 की मोड तालिका की पुष्टि करते हैं:](../solution/typescript/README.md) 2026-07-28 पीयर के साथ आधुनिक बना रहता है, हर पुराने जाँच-जवाब के लिए फ़ॉलबैक करता है
`@modelcontextprotocol/client` और
से पहले
के साथ अस्वीकार करता है। उन्होंने ये विवरण भी देखे,
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

जिनका उल्लेख चरण 3 के बिंदुओं में नहीं है: `tests 30` सहायक जाँच आपके अपने ट्रेस से युग छिपाती है `pass 30`के साथ
`'auto'` सत्र के ट्रेस में `initialize`
नहीं होता, इसलिए वह `{ pin: '2026-07-28' }` साबित नहीं कर सकता
`EraNegotiationFailed` कि इनमें से कोई भी हुआ। `initialize`का खाली उपवर्ग
सत्र की अपनी प्रक्रिया पर जाँच करता है, जहाँ आप

- **इसे रिकॉर्ड कर सकते हैं।.** 403,
  `StdioClientTransport`के रूप में बाहर आ सकता है `server/discover`एक साधारण 403 से
  मिलता है, लेकिन `2026-07-28` के साथ 403 और कोई OAuth प्रदाता न होने पर
  `StdioClientTransport` मिलता है, जो कोई
  नहीं है। इनमें से कोई भी भेजता नहीं है
- **। `InsufficientScopeError`.** ।
  `SdkHttpError(ClientHttpForbidden)`।
  `error="insufficient_scope"` ।
  `InsufficientScopeError`। `SdkError`।
  `initialize`.
- **stdio पर, probe पर permission error किसी एक era का चयन करता है.** यदि
  probe को `-32010`, `'auto'` उसे legacy मानकर भेजता है `initialize`.
  pin mode का उपयोग करें, या solution के
  `refusePermissionFallback()` करता है। यह guard इस lab का अभ्यास है, न कि
  spec का नियम।
- **आउटपुट सत्यापन के लिए `listTools()` सबसे पहले.** `callTool()` अस्वीकार करता है
  संरचित सामग्री जो टूल के `outputSchema`को, दोनों eras में, लेकिन
  केवल तभी जब पहले वाले `listTools()` ने schema को कैश किया हो।

वापस जाएँ: [पाठ का अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->