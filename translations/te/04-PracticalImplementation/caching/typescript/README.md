# TypeScriptలో కాటలాగ్‌ను క్యాష్ చేయడం

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ [క్యాషింగ్ పాఠం](../README.md) అదే కాటలాగ్‌ను అందిస్తుంది
TypeScript SDKతో. ప్రతి
సందర్భంలో సర్వర్‌కు చేరే అభ్యర్థనలను లెక్కిస్తాయి
[fetch-count పట్టిక](../README.md#count-the-requests-that-reach-the-server),
కాబట్టి ముందుగా Python పాఠాన్ని పూర్తి చేయండి.

## ముందస్తు అవసరాలు మరియు సెటప్

Node.js 26.14.0 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
npm ci
npm run build
```

మాడ్యులర్ client, server, core ప్యాకేజీలు 2.4.0కి పిన్ చేయబడ్డాయి, Zod
4.6.7, `@types/node` 26.0.0కి, TypeScript 6.0.3కి.

ఈ `cross-spawn` upstream 7.1.1 విడుదల commitను పిన్ చేస్తుంది
`f408280b07671b1c24d22c7282259016da80403a`, repository సంప్రదాయాన్ని అనుసరిస్తూ
ప్యాచ్ చేసిన Windows process-spawning dependency కోసం. npm
lockfile యొక్క archive integrityని ధృవీకరిస్తుంది; TLS bypass అవసరం లేదు.

## నడపండి

```powershell
npm run client
```

client stdio ద్వారా serverను ప్రారంభించి, ప్రతి read ఏమి తిరిగి ఇచ్చిందో చూపిస్తుంది.
Python పాఠంలోలాగే, మళ్లీ వచ్చే response సంఖ్య అంటే client ఆ readను
తన cache నుంచి అందించిందని అర్థం:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

నిజమైన output మరిన్ని పంక్తులుగా indent చేయబడింది. ప్రతి report readకు రెండు
requests ఉంటాయి: ఒక `input_required` రౌండ్, ఆపై సమాధానాన్ని తీసుకెళ్లే retry.
ఈ రెండూ cache చేయబడవు, కాబట్టి సంఖ్యలు దాటుతాయి.

`npm start` ఏ MCP clientకైనా stdio ద్వారా అదే catalogను అందిస్తుంది.

## ఫైళ్లను అర్థం చేసుకోండి

| ఫైల్ | దాని పని |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | కాటలాగ్ server, ప్రతి `RequestLog` దానికి చేరే అభ్యర్థనను నమోదు చేసేది, అలాగే fixture bearer tokens వెనుక ఉన్న in-process Streamable HTTP endpoint. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` authorization context కోసం `createCatalogClient()`మరియు `readWithInput()` MRTR రౌండ్ల కోసం. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) మరియు [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | పైన ఉన్న stdio డెమో. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ప్రతి fetch-count సందర్భానికి ఒక పరీక్ష. |

server low-level `Server` ను ఉపయోగిస్తుంది, ఎందుకంటే catalog తన స్వంత
పేజీలను నియంత్రిస్తుంది. ఇది list hintను server-wideగా `cacheHints` తో సెట్ చేసి, తిరిగి ఇస్తుంది
`ttlMs` మరియు `cacheScope` ప్రతి readలో, Python serverలాగే.

`createCatalogClient()` పిన్ చేస్తుంది `2026-07-28`పంపుతుంది `cachePartition` మరియు ఒక
ఐచ్ఛికంగా భాగస్వామ్య `responseCacheStore`ను, అలాగే MRTR ఆటో-పూర్తీకరణను నిలిపివేస్తుంది.
తర్వాతి విభాగం ఎందుకో వివరిస్తుంది.

## TypeScript client ఎలా cache చేస్తుంది

TypeScript client డిఫాల్ట్‌గా cache చేస్తుంది; ప్రతి
clientకు ప్రత్యేకమైన ఇన్-మెమరీ స్టోర్ ఉంటుంది. పరీక్షల్లో కనిపించే విధంగా ఇది Python clientకు భిన్నంగా ఉంటుంది:

| ప్రవర్తన | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| cursor లేని List | మొదటి పేజీని మాత్రమే cache చేస్తుంది. | అన్ని పేజీల్లో వెళ్లి, మొదటి పేజీ hints కింద ఒక aggregateను cache చేస్తుంది. ఇక్కడ cold list రెండు requests పంపుతుంది. |
| cursorతో కూడిన List, ఇందులో `""` | ఎల్లప్పుడూ serverను చేరుతుంది. ఒక `-32602` error cache చేసిన మొదటి పేజీని తొలగిస్తుంది. | ఎల్లప్పుడూ serverను చేరుతుంది. ఒక `-32602` error ఏదీ తొలగించదు, కాబట్టి lab మళ్లీ `cacheMode: 'refresh'` ప్రారంభమవుతుంది. |
| ప్రైవేట్ విభజన | `CacheConfig(partition=...)` | ఈ `cachePartition` ఎంపిక. |
| గడియారం | `CacheConfig(clock=...)` | `Date.now`, clientను నిర్మించినప్పుడు చదవబడుతుంది. పరీక్షలు mock చేస్తాయి `Date` ముందుగా. |
| ఒక `subscriptions/listen` streamపై List మార్పు లేదా resource update | SDK entryని స్వయంచాలకంగా తొలగిస్తుంది. | SDK entryని స్వయంచాలకంగా తొలగిస్తుంది. |
| ద్వారా పొందిన ఫలితం `input_required`, లేదా seed చేసిన retry | ఎప్పుడూ cache చేయబడదు. | `readResource()` auto-fulfilled exchange యొక్క తుది ఫలితాన్ని URI ఒక్కటితో key చేసి cache చేస్తుంది, తర్వాతి seeded retryకి ఆ entryని అందిస్తుంది. |

retryతో వచ్చిన ఫలితాలు `inputResponses` లేదా
`requestState` **క్యాష్ చేయడం ఖచ్చితంగా** కూడదు. అలాగే clientలు **ఎట్టి పరిస్థితుల్లోనూ** అందించకూడదు
ఆ అభ్యర్థనను ఉత్పత్తి చేసిన
అభ్యర్థనకు భిన్నమైన method లేదా parameters ఉన్న requestకు cached responseను అందించకూడదు. చివరి వరుస ఈ రెండు నియమాలనూ ఉల్లంఘిస్తుంది. canary పరీక్ష
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` దీన్ని నిరూపిస్తుంది: seed చేసిన `json` retry cache చేసిన `csv` reportను పొందుతుంది.

కాబట్టి lab client `inputRequired: { autoFulfill: false }`ను సెట్ చేస్తుంది. ఆపై
`readResource()` ఒక `input_required` ఫలితాన్ని
`UNSUPPORTED_RESULT_TYPE`తో తిరస్కరిస్తుంది, అలాగే `readWithInput()` ప్రతి రౌండ్‌ను
`client.request()`ద్వారా నడిపిస్తుంది; ఇది response cacheను చదవదు లేదా రాయదు. ఒకవేళ
SDK upgrade తర్వాత canary విఫలమవడం మొదలైతే, ఈ guardను
తొలగించే ముందు release notes చూడండి.

ప్రతి పేజీని స్వతంత్రంగా cache చేయగల responseగా specification వివరిస్తుంది.
aggregate అనేది SDK ఎంచుకున్న రూపకల్పన; ఇక్కడ ఇది సురక్షితంగా ఉంటుంది, ఎందుకంటే
server ఒకే `cacheScope` ను ప్రతి పేజీకి వర్తింపజేస్తుంది; specification
కోరినట్లుగా.

## ధృవీకరించండి

```powershell
npm test
```

ఆశించండి `pass 8` మరియు `fail 0`. పరీక్షలు serverను processలో
customతో Streamable HTTP ద్వారా నడుపుతాయి `fetch`, కాబట్టి ఏదీ portపై వినదు. ఈ
fixture tokens `Bearer local-alice` మరియు `Bearer local-bob` వీటికి బదులుగా
ధృవీకరించిన credentialsను ఉపయోగిస్తాయి; అవి నిజమైన authentication కావు.

సాధన తనిఖీగా, `cachePartition()` స్థిరమైన విలువను తిరిగి ఇచ్చేలా చేసి
మళ్లీ పరీక్షలను నడపండి. Bobకు Alice యొక్క
cached profile అందించబడటంతో caller-switch పరీక్ష విఫలమవుతుంది:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

కొనసాగించే ముందు hashను పునరుద్ధరించండి.

## మూలాధార వివరాలు

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` మరియు
  `ClientResponseCache` ప్రచురితమైన `dist` bundleలో.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` మరియు `acceptedContent()`.
- [క్యాషింగ్ స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  మరియు [pagination స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->