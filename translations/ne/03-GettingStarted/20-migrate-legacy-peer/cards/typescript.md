# TypeScript स्थानान्तरण कार्ड

> यो पाठ लक्षित छ [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

TypeScript MCP सर्भर र क्लाइन्टलाई v1 बाट सार्न यो कार्ड प्रयोग गर्नुहोस्
`@modelcontextprotocol/sdk` प्याकेज (2025-11-25 र त्यसअघिका संस्करणहरू) v2.4.0 का
मोड्युलर प्याकेजहरूमा (2026-07-28)। यहाँका प्रत्येक API नाम SDK स्रोतको
[v2.4.0 ट्याग](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
सँग जाँचिएका छन्।

> [!IMPORTANT]
> चरण 5 Node.js 26.14.0 र Python 3.13.14 प्रयोग गरेर चलाइएको थियो (2026-12-04)।
> अन्य स्निपेटहरू छुट्टाछुट्टै चलाइएका थिएनन्। तिनका API नाम र उद्धृत व्यवहार
> प्रत्येक खण्डमा लिङ्क गरिएका ट्याग गरिएको स्रोत र कागजातबाट लिइएका हुन्।

दुई आधिकारिक मार्गदर्शिकाहरू यी हुन्:

- [v1.x बाट v2 मा अपग्रेड गर्ने](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  प्याकेजको परिवर्तन।
- [2026-07-28 संशोधनलाई समर्थन गर्ने](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  प्रोटोकलको परिवर्तन। तलका लाइन नम्बरहरूमा अन्यथा उल्लेख नभएसम्म यो फाइललाई जनाउँछन्।

## चरण 1: v1 को एकमुष्ट प्याकेजबाट बाहिर निस्कनुहोस्

v1 मा सबै कुरा `@modelcontextprotocol/sdk`मा समावेश थियो। v2 मा यसलाई छुट्याइएको छ:

| प्याकेज | संस्करण | यसबाट के import गर्नुहुन्छ |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`। Stdio `./stdio` सबपाथमा छ: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`। Stdio `./stdio` सबपाथमा छ: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` कन्स्टेन्टहरू। |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`। Node adapter को आफ्नै संस्करण क्रम छ। |

codemod लाई प्याकेजको मूल डाइरेक्टरीमा चलाउनुहोस्, `./src`मा होइन, किनकि यसले
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

लाई पनि पुनर्लेखन गर्छ। codemod ले धेरैजसो नाम परिवर्तन आफैँ गर्छ। तपाईंले ध्यान दिनुहुने परिवर्तनहरू:

- **Stdio import हरू सबपाथमा सर्छन्**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` मा परिणत हुन्छ
  `@modelcontextprotocol/client/stdio`.
- **बहु-आर्गुमेन्ट लिने `server.tool()` हटाइएको छ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)। प्रयोग गर्नुहोस् `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` अब `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)। स्थानीय त्रुटिहरू `SdkError`हुन्छन्, र HTTP त्रुटिहरू
  `SdkHttpError` टाइप गरिएको `.status`.

## चरण 2: अपग्रेडले मात्र अझै 2025-11-25 नै बोल्छ

प्याकेजहरू सार्दा तारमार्गमा हुने सञ्चार परिवर्तन हुँदैन। अपग्रेड मार्गदर्शिकाले चरण 7 मा यही भन्छ
(`SKILL.md` L38-44): अझै पनि
`server.connect(new StdioServerTransport())` कल गर्ने सर्भरले 2025-युगका क्लाइन्टहरूलाई मात्र सेवा दिन्छ, र
“2026-07-28 मा निश्चित गरिएको क्लाइन्ट यससँग जडान हुन सक्दैन।” क्लाइन्टतर्फ,
“पूर्वनिर्धारित रूपमा `Client.connect()` ले उही 2025-युगको `initialize` ह्यान्डशेक
v1.x कै जस्तै, बाइट-बाइ-बाइट गर्छ” (L43-44).

त्यसैले आफैँ बनाइएको पूर्वनिर्धारित क्लाइन्ट अझै पुरानो क्लाइन्ट नै हुन्छ:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## चरण 3: क्लाइन्टमा सुविधा सक्रिय गर्नुहोस्

थप्नुहोस् `versionNegotiation` क्लाइन्ट विकल्पहरूमा (L47-58;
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

`VersionNegotiationMode` हो `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
र `getNegotiatedProtocolVersion()` L1397 र L1386 मा छन्। `client.ts` ।

| `mode` | 2025-मात्र समर्थन गर्ने समकक्षसँग के हुन्छ |
| --- | --- |
| अनुपस्थित वा `'legacy'` (पूर्वनिर्धारित) | कुनै जाँच हुँदैन। `initialize`, v1 मा जस्तै। |
| `'auto'` | जाँच गर्छ `server/discover`, त्यसपछि फर्कन्छ `initialize`. `getProtocolEra()` फर्काउँछ `'legacy'`. |
| `{ pin: '2026-07-28' }` | फर्कने विकल्प छैन। `connect()` सहित अस्वीकार गर्छ `SdkError(EraNegotiationFailed)` (L57-58; “pin mode मा fallback हुँदैन” भन्ने कुरा `versionNegotiation.ts` L528-530 मा छ). |

pin भएको पङ्क्ति यस अभ्यासको “चुपचाप पुरानो संस्करणमा झर्ने असफल हुन्छ” भन्ने नियम हो, जुन SDK मै समावेश छ।

### केलाई `'auto'` युगको प्रमाण मान्छ

मार्गदर्शिकाको जाँच नीति (L68-89) विनिर्देशका
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
र
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
को पछाडि-संगतता नियमसँग मेल खान्छ, र प्रमाणीकरणमा Python SDK 2.3.0 भन्दा कडा छ:

- **प्रमाणीकरणले कहिल्यै युग चयन गर्दैन.** “HTTP `401` वा `403` जाँच अस्वीकार गर्नु
  कहिल्यै युगको प्रमाण हुँदैन।” `connect()` यससहित अस्वीकार गर्छ `SdkHttpError` जसको कोड
  `ClientHttpAuthentication` वा `ClientHttpForbidden`हुन्छ, र fallback गर्दैन
  (L75-82)। स्रोतमा, जाँचले यसलाई `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx पनि युगको प्रमाण होइन.** यसले अस्वीकार गर्छ
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **समयसीमा नाघ्नु ट्रान्सपोर्टमा निर्भर हुन्छ.** stdio मा, `timeoutMs`
  भित्र जवाफ नआएमा पुरानो संस्करण मानिन्छ, त्यसैले क्लाइन्ट fallback गर्छ। HTTP मा, यसले
  `SdkError(RequestTimeout)` (सहित अस्वीकार गर्छ). `timeoutMs` L83-87
  `versionNegotiation.ts` L53 मा छ।
- **stdio जाँच छेउको अर्को प्रक्रियामा चल्छ.** मा `StdioClientTransport`, SDK ले छोटो समय चल्ने दोस्रो प्रक्रियाबाट जाँच गर्छ। तपाईंको सत्रको आफ्नै प्रक्रियाले
  कहिल्यै देख्दैन
  L91-98 `server/discover` (। मार्गदर्शिकाले दिएको कारण: अनुरोध आउनुअघि नै आएको)कुनै पनि अनुरोधमा rmcp सर्भरहरू बन्द हुन्छन्
  । त्यसैले TypeScript मा गरिएको तारमार्ग `initialize`fallback को रेकर्डिङले यस अभ्यासको Python trace ले जस्तो जाँच देखाउँदैन। छेउको प्रक्रिया रेकर्ड गर्नुहोस्, वा हेर्नुहोस्
  । मार्गदर्शिकाले कसले पूर्वनिर्धारित रूपमा
  प्रयोग गर्नु हुँदैन भनेर पनि बताउँछ: प्रत्येक invocation मा नयाँ प्रक्रिया चलाउने CLI `getProtocolEra()`.

र डिबगिङ उपकरणहरू, किनकि जाँचले रेकर्ड गरिएका transcript परिवर्तन गर्छ `'auto'`L118-123
। (चरण 4: सर्भरमा दुवै युग सेवा गर्नुहोस्).

## मा आधारित सर्भर

परिवर्तन हुँदैन। यसको entry point भने परिवर्तन हुन्छ। `McpServer` Stdio

**लाई प्रतिस्थापन गर्नुहोस्.** ले `await server.connect(new StdioServerTransport())` बाट
`serveStdio(() => buildServer())` L197-213 `@modelcontextprotocol/server/stdio`
(। पास गर्नुहोस्)ताकि 2025-युगका जडान प्रयासहरू अस्वीकार होऊन्। `{ legacy: 'reject' }` विकल्प यस रूपमा घोषित गरिएको छ
मा `legacy?: 'serve' | 'reject'` L98 मा, र
`packages/server/src/server/serveStdio.ts` L375 मा छ। `serveStdio` HTTP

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

**प्रयोग गर्नुहोस्.** बाट `createMcpHandler(factory)` L138-155; `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` । यसको पूर्वनिर्धारित व्यवहारले)सत्रबिना 2025-युगका अनुरोधहरू सेवा गर्छ, र `legacy: 'stateless'`
तिनलाई अस्वीकार गर्छ `'reject'` L168
(`createMcpHandler.ts` । Node मा, यसलाई एकपटक यसले wrap गर्नुहोस्)बाट `toNodeHandler(handler)`
L176; `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
। यदि तपाईंसँग सत्र प्रयोग गर्ने v1 HTTP सर्भर छ भने, 2025 ट्राफिकलाई यसको अगाडि)राखेर
`isLegacyRequest(request)` ह्यान्डलरमा पठाउनुहोस् `{ legacy: 'reject' }` L157-174
(। SDK को आफ्नै).

दुवै युगको उदाहरण
[ले दुवै देखाउँछ:](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L47 `serveStdio(buildServer)` (`server.ts` र) L50
`createMcpHandler(buildServer)` (`server.ts` जहाँ क्लाइन्टले)एकपटक यससँग
र अर्को पटक यससँग जडान गर्छ `mode: 'legacy'` L24-43 `mode: 'auto'` (`client.ts` ।).

## चरण 5: साझा transcript चलाउनुहोस्

को [स्टेटलेस कोर पाठको TypeScript समाधान](../../17-stateless-core/solution/typescript/README.md)
पहिल्यै प्रयोग गर्छ `serveStdio(..., { legacy: 'reject' })` र
`createMcpHandler(..., { legacy: 'reject' })` प्याकेजहरू 2.4.0 मा pin गरिएका छन्
र Node adapter 2.1.2 मा छ। Node.js 26.14.0 र Python 3.13.17 प्रयोग गर्नुहोस्। यहाँबाट
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

अपेक्षा गर्नुहोस् `Ran 1 test` र `OK`. `npm test` ले यो transcript चलाउँछ, जुन
पाठकै `test_protocol.py`पछि हो, र नमुना CI चलाउँछ `npm test`। परीक्षणले
साझा
[तारमार्ग transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)पुनः चलाउँछ, जुन
अन्य सबै भाषाले पनि पुनः चलाउँछन्।

### ज्ञात समस्या: SDK 2.4.0 को stdio ले संस्करण जडान खोल्दा मात्र जाँच्छ

विनिर्देशअनुसार सर्भरले अनुरोध गरिएको संस्करण लागू नगरेमा यसले
**अवश्य** जवाफ दिनुपर्छ `UnsupportedProtocolVersionError`र “सर्भरले
प्रत्येक अनुरोधलाई स्वतन्त्र रूपमा स्वीकार वा अस्वीकार गर्छ”
([प्रोटोकल संस्करणको वार्ता](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 मा, `serveStdio` ले जडान खोल्ने सन्देशहरूलाई मात्र वर्गीकृत गर्छ।
पहिलो आधुनिक अनुरोधपछि, जुन `server/discover`होइन, जडान pin हुन्छ
र त्यसपछि आउने अनुरोधहरू संस्करण जाँचबिना सीधै सर्भरमा पुग्छन्।
transcript को `unsupported-version` चरणले यो समस्या समात्यो: `tools/list` पछि
`2026-07-28`मा, `tools/list` दाबी गर्ने `1900-01-01` ले नतिजा फर्कायो,
को सट्टा `-32022`। HTTP ह्यान्डलरमा यस्तो हुँदैन, किनकि यसले प्रत्येक अनुरोध जाँच्छ।

पाठको सर्भरले सानो `VersionCheckedStdio`
ट्रान्सपोर्ट प्रयोग गरेर यसको समाधान गर्छ, जुन `serveStdio`को `transport` विकल्पमार्फत पास गरिन्छ। ट्रान्सपोर्टले
समर्थित नभएको संस्करण दाबी गर्ने कुनै पनि अनुरोधलाई जवाफ दिन्छ `-32022` र
`supported` मानहरूलाई, र अरू सबै कुरा अगाडि पठाउँछ। `requested` हटाउनुहोस्
SDK को कुनै संस्करणले stdio का हरेक अनुरोध जाँच्न थालेपछि। **अपुष्ट:** कुनै
पछिल्लो SDK संस्करणले यो समस्या समाधान गर्छ कि गर्दैन। यस
पाठ्यक्रमबाट अपस्ट्रीममा कुनै समस्या दर्ता गरिएको छैन।

## चरण 6: पुरानो-समकक्षको अभ्यास चलाउनुहोस्

को [पुरानो-समकक्षको TypeScript समाधान](../solution/typescript/README.md) चलाउँछ
`@modelcontextprotocol/client` 2.4.0 लाई Python समाधानले प्रयोग गरेकै स्थिर Python समकक्षहरूसँग, र तारमार्गका प्रत्येक सन्देश रेकर्ड गर्छ। Node.js
26.14.0 र Python 3.10 वा पछिल्लो संस्करण प्रयोग गर्नुहोस्। यहाँबाट
अपेक्षा गर्नुहोस्
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

र `tests 30` । परीक्षणले चरण 3 को मोड तालिका पुष्टि गर्छ: `pass 30`2026-07-28 समकक्षसँग आधुनिक नै रहन्छ, पुरानो जाँचको प्रत्येक जवाफमा
`'auto'` मा फर्कन्छ, र `initialize`
भन्दा अगाडि `{ pin: '2026-07-28' }` सहित अस्वीकार गर्छ
`EraNegotiationFailed` । तिनले यी विवरणहरू पनि देखे, `initialize`जुन चरण 3 का बुँदाहरूमा खुलाइएको छैन:
छेउको जाँचले तपाईंको आफ्नै trace बाट युग लुकाउँछ

- **सँग.** , सत्रको trace मा
  `StdioClientTransport`हुँदैन, त्यसैले यसले `server/discover`प्रमाणित गर्न सक्दैन
  दुवैमध्ये कुनै पनि कुरा। `2026-07-28` को खाली subclass ले
  `StdioClientTransport` सत्रकै प्रक्रियामा जाँच गर्छ, जहाँ तपाईं यसलाई
  रेकर्ड गर्न सक्नुहुन्छ।
- **403 यस रूपमा बाहिर आउन सक्छ `InsufficientScopeError`.** सादा 403 ले
  `SdkHttpError(ClientHttpForbidden)`दिन्छ, तर
  `error="insufficient_scope"` भएको र OAuth provider नभएको 403 ले
  `InsufficientScopeError`दिन्छ, जुन `SdkError`होइन। यीमध्ये कुनैले पनि सन्देश पठाउँदैन।
  `initialize`.
- **stdio मा, probe मा अनुमति त्रुटि आएमा युग नै चयन हुन्छ.** यदि
  probe ले `-32010`, `'auto'` यसलाई legacy मानेर ... पठाउँछ `initialize`.
  pin mode प्रयोग गर्नुहोस्, वा fallback लाई आफैँ अस्वीकार गर्नुहोस्, समाधानको
  `refusePermissionFallback()` गर्छ। त्यो सुरक्षा-जाँच यस lab को अभ्यास हो, ... होइन
  spec को नियम।
- **आउटपुट प्रमाणीकरणलाई `listTools()` पहिले.** `callTool()` ले अस्वीकार गर्छ
  संरचित सामग्री जसले उपकरणको `outputSchema`लाई उल्लङ्घन गर्छ, दुवै युगमा, तर
  केवल त्यतिबेला जब अघिल्लो `listTools()` ले schema क्यास गरेको थियो।

मा फर्कनुहोस्: [पाठको अवलोकन](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->