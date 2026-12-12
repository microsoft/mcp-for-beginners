# TypeScript‌లో కేటలాగ్‌ను కాష్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

దీని పోర్ట్ [కాషింగ్ పాఠం](../README.md) అదే కేటలాగ్‌ను అందిస్తుంది
TypeScript SDKతో. ప్రతి
సందర్భంలో సర్వర్‌కు చేరే అభ్యర్థనల సంఖ్యను
[అభ్యర్థనల సంఖ్య పట్టిక](../README.md#count-the-requests-that-reach-the-server),
కాబట్టి ముందుగా Python పాఠాన్ని పూర్తి చేయండి.

## అవసరాలు మరియు సెటప్

Node.js 26.14.0ను ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
npm ci
npm run build
```

మాడ్యులర్ క్లయింట్, సర్వర్, కోర్ ప్యాకేజీలు 2.4.0కు, Zod
4.6.7, `@types/node` 26.0.0కు, TypeScript 6.0.3కు పిన్ చేయబడ్డాయి.

ఈ `cross-spawn` ఓవర్‌రైడ్, upstream 7.1.1 విడుదల కమిట్‌ను పిన్ చేస్తుంది
`f408280b07671b1c24d22c7282259016da80403a`, రిపాజిటరీ సంప్రదాయాన్ని అనుసరిస్తూ
ప్యాచ్ చేసిన Windows ప్రాసెస్-స్పానింగ్ డిపెండెన్సీ కోసం. npm
లాక్‌ఫైల్ ఆర్కైవ్ సమగ్రతను ధృవీకరిస్తుంది; TLS బైపాస్ అవసరం లేదు.

## నడపండి

```powershell
npm run client
```

క్లయింట్ stdio ద్వారా సర్వర్‌ను ప్రారంభించి, ప్రతి రీడ్ అందించిన ఫలితాన్ని ప్రింట్ చేస్తుంది.
Python పాఠం మాదిరిగానే, మళ్లీ కనిపించే ప్రతిస్పందన సంఖ్య అంటే క్లయింట్ ఆ రీడ్‌ను
తన కాష్ నుంచి అందించిందని అర్థం:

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

నిజమైన అవుట్‌పుట్ మరిన్ని లైన్లలో ఇండెంట్ చేయబడి ఉంటుంది. ప్రతి రిపోర్ట్ రీడ్‌కు రెండు
అభ్యర్థనలు పడతాయి: ఒక `input_required` రౌండ్, తర్వాత సమాధానాన్ని తీసుకెళ్లే రీట్రై.
ఈ రెండింటిలో ఏదీ కాష్ చేయబడదు, అందువల్ల సంఖ్యలు దాటుతాయి.

`npm start` ఏ MCP క్లయింట్‌కైనా stdio ద్వారా అదే కేటలాగ్‌ను అందిస్తుంది.

## ఫైళ్లను అర్థం చేసుకోండి

| ఫైల్ | దాని పని |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | కేటలాగ్ సర్వర్, ప్రతి దానికి సంబంధించిన `RequestLog` అక్కడికి చేరే అభ్యర్థనకు సంబంధించినది, అలాగే ఫిక్చర్ బేరర్ టోకెన్‌ల వెనుక ఉన్న ఇన్-ప్రాసెస్ Streamable HTTP ఎండ్‌పాయింట్. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` ఆథరైజేషన్ సందర్భం కోసం `createCatalogClient()`, అలాగే `readWithInput()` MRTR రౌండ్‌ల కోసం. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) మరియు [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | పైన ఉన్న stdio డెమో. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ప్రతి అభ్యర్థనల సంఖ్య సందర్భానికి ఒక పరీక్ష. |

సర్వర్ తక్కువ-స్థాయి `Server` ను ఉపయోగిస్తుంది, ఎందుకంటే కేటలాగ్ తన స్వంత
పేజీలను నియంత్రిస్తుంది. ఇది లిస్ట్ హింట్‌ను సర్వర్-వ్యాప్తంగా `cacheHints` తో సెట్ చేసి,
`ttlMs` మరియు `cacheScope` ను ప్రతి రీడ్‌లో అందిస్తుంది; Python సర్వర్‌లాగే.

`createCatalogClient()` పిన్ చేస్తుంది `2026-07-28`, అందిస్తుంది `cachePartition` మరియు ఒక
ఐచ్ఛిక భాగస్వామ్య `responseCacheStore`ను, అలాగే MRTR ఆటో-ఫుల్‌ఫిల్‌మెంట్‌ను ఆపివేస్తుంది.
తదుపరి విభాగం ఎందుకో వివరిస్తుంది.

## TypeScript క్లయింట్ ఎలా కాష్ చేస్తుంది

TypeScript క్లయింట్ డిఫాల్ట్‌గా కాష్ చేస్తుంది; ప్రతి
క్లయింట్‌కు ప్రత్యేక ఇన్-మెమరీ స్టోర్ ఉంటుంది. పరీక్షల్లో కనిపించే విధంగా ఇది Python క్లయింట్‌కు భిన్నంగా ఉంటుంది:

| ప్రవర్తన | Python `mcp` 2.3.0 | TypeScript క్లయింట్ 2.4.0 |
| --- | --- | --- |
| కర్సర్ లేకుండా లిస్ట్ చేయడం | మొదటి పేజీని మాత్రమే కాష్ చేస్తుంది. | ప్రతి పేజీని చదివి, మొదటి పేజీ హింట్‌ల కింద ఒక సమగ్ర ఫలితాన్ని కాష్ చేస్తుంది. ఇక్కడ కాష్ ఖాళీగా ఉన్నప్పుడు లిస్ట్‌కు రెండు అభ్యర్థనలు పంపబడతాయి. |
| కర్సర్‌తో లిస్ట్ చేయడం, ఇందులో `""` | ఎల్లప్పుడూ సర్వర్‌ను చేరుతుంది. ఒక `-32602` లోపం కాష్ చేసిన మొదటి పేజీని తొలగిస్తుంది. | ఎల్లప్పుడూ సర్వర్‌ను చేరుతుంది. ఒక `-32602` లోపం ఏదీ తొలగించదు, కాబట్టి ల్యాబ్ మళ్లీ ప్రారంభించడానికి `cacheMode: 'refresh'` ను పంపుతుంది. |
| ప్రైవేట్ విభజన | `CacheConfig(partition=...)` | ది `cachePartition` ఎంపిక. |
| గడియారం | `CacheConfig(clock=...)` | `Date.now`, క్లయింట్‌ను నిర్మించినప్పుడు చదవబడుతుంది. పరీక్షలు `Date` ను ముందుగా మాక్ చేస్తాయి. |
| స్ట్రీమ్‌లో లిస్ట్ మార్పు లేదా రిసోర్స్ అప్‌డేట్ `subscriptions/listen` స్ట్రీమ్ | SDK ఎంట్రీని ఆటోమేటిక్‌గా తొలగిస్తుంది. | SDK ఎంట్రీని ఆటోమేటిక్‌గా తొలగిస్తుంది. |
| ద్వారా వచ్చిన ఫలితం `input_required`, లేదా సీడ్ చేసిన రీట్రై | ఎప్పుడూ కాష్ చేయబడదు. | `readResource()` ఆటో-ఫుల్‌ఫిల్ చేసిన ఎక్స్ఛేంజ్ తుది ఫలితాన్ని URI ఒక్కదాని ఆధారంగా కాష్ చేసి, తర్వాత సీడ్ చేసిన రీట్రైకి ఆ ఎంట్రీని అందిస్తుంది. |

రీట్రైలో సమాధానాన్ని తీసుకెళ్లే ఫలితాలను కాష్ చేయకూడదని స్పెసిఫికేషన్ చెబుతుంది; `inputResponses` లేదా
`requestState` **అస్సలు చేయకూడదు** క్లయింట్లు **అస్సలు చేయకూడదు** అందించాలని కూడా చెబుతుంది
మెథడ్ లేదా పారామీటర్లు, దాన్ని ఉత్పత్తి చేసిన అభ్యర్థనకు భిన్నంగా ఉన్న అభ్యర్థనకు కాష్ చేసిన ప్రతిస్పందనను
అందించకూడదు. చివరి వరుస ఈ రెండు నియమాలనూ ఉల్లంఘిస్తుంది. కానరీ పరీక్ష దీనిని
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` నిరూపిస్తుంది: సీడ్ చేసిన `json` రీట్రై కాష్ చేసిన `csv` రిపోర్ట్‌ను పొందుతుంది.

అందువల్ల ల్యాబ్ క్లయింట్ సెట్ చేస్తుంది `inputRequired: { autoFulfill: false }`. ఆ తర్వాత
`readResource()` ఒక `input_required` ఫలితాన్ని
`UNSUPPORTED_RESULT_TYPE`తో తిరస్కరిస్తుంది, అలాగే `readWithInput()` ప్రతి రౌండ్‌ను దీని ద్వారా నడుపుతుంది
`client.request()`, ఇది ప్రతిస్పందన కాష్‌ను ఎప్పుడూ చదవదు లేదా రాయదు. ఒకవేళ
SDK అప్‌గ్రేడ్ తర్వాత కానరీ విఫలమవడం మొదలైతే, ఈ గార్డ్‌ను తొలగించే ముందు
విడుదల నోట్స్‌ను పరిశీలించండి.

ప్రతి పేజీని స్వతంత్రంగా కాష్ చేయదగిన ప్రతిస్పందనగా స్పెసిఫికేషన్ వివరిస్తుంది.
సమగ్ర ఫలితం SDK ఎంచుకున్న రూపకల్పన; ఇక్కడ ఇది సురక్షితంగా ఉంటుంది, ఎందుకంటే
సర్వర్ ప్రతి పేజీకి ఒకే `cacheScope` ను వర్తింపజేస్తుంది; స్పెసిఫికేషన్ కూడా అదే
అవసరం చేస్తుంది.

## ధృవీకరించండి

```powershell
npm test
```

ఆశించాల్సింది `pass 8` మరియు `fail 0`. పరీక్షలు సర్వర్‌ను ఇన్-ప్రాసెస్‌లో
కస్టమ్ `fetch`తో Streamable HTTP ద్వారా నడుపుతాయి, కాబట్టి పోర్ట్‌పై ఏదీ వినదు. ఈ
ఫిక్చర్ టోకెన్‌లు `Bearer local-alice` మరియు `Bearer local-bob` ధృవీకరించిన ఆధారాల స్థానంలో ఉపయోగించబడతాయి
; ఇవి నిజమైన ఆథెంటికేషన్ కావు.

ప్రాక్టీస్ కోసం, `cachePartition()` ఒక స్థిర విలువను అందించేలా చేసి,
పరీక్షలను మళ్లీ నడపండి. బాబ్‌కు ఆలిస్ ప్రొఫైల్‌ను కాష్ నుంచి అందించడం వల్ల కాలర్-స్విచ్ పరీక్ష విఫలమవుతుంది:
కాష్ చేసిన ప్రొఫైల్:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

కొనసాగించే ముందు హ్యాష్‌ను మళ్లీ యథాతథంగా ఉంచండి.

## మూలాల నేపథ్యం

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` మరియు
  `ClientResponseCache` ప్రచురించిన `dist` బండిల్‌లో.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` మరియు `acceptedContent()`.
- [కాషింగ్ స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  మరియు [పేజినేషన్ స్పెసిఫికేషన్](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->