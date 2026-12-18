# Mag-cache ng catalog sa TypeScript

> Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ang port na ito ng [aralin tungkol sa pag-cache](../README.md) ay naghahatid ng parehong catalog gamit ang
TypeScript SDK. Binibilang ng mga test nito ang mga kahilingang umaabot sa server sa bawat
sitwasyon mula sa
[talahanayan ng bilang ng fetch](../README.md#count-the-requests-that-reach-the-server),
kaya tapusin muna ang aralin sa Python.

## Mga kinakailangan at setup

Gumamit ng Node.js 26.14.0. Sa direktoryong ito:

```powershell
npm ci
npm run build
```

Naka-pin sa 2.4.0 ang mga modular na package ng client, server, at core, at naka-pin naman sa
4.6.7, `@types/node` 26.0.0 ang Zod at sa 6.0.3 ang TypeScript.

Ang `cross-spawn` override ang nagtatakda sa commit ng upstream na release na 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, alinsunod sa kumbensiyon ng repositoryo
para sa binagong dependency na nagpapatakbo ng mga proseso sa Windows. Bineberipika ng npm ang
integridad ng archive sa lockfile; hindi kailangan ng TLS bypass.

## Patakbuhin ang

```powershell
npm run client
```

Sinisimulan ng client ang server gamit ang stdio at ipinapakita kung ano ang ibinalik ng bawat pagbasa.
Gaya sa aralin sa Python, ang paulit-ulit na numero ng tugon ay nangangahulugang inihatid ng client ang
pagbasang iyon mula sa cache nito:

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

Naka-indent ang aktuwal na output sa mas maraming linya. Dalawang
kahilingan ang kailangan sa bawat pagbasa ng report: isang `input_required` round, at saka isang retry na nagdadala ng sagot.
Wala sa mga ito ang naka-cache, kaya lumalaktaw ang mga numero.

`npm start` Naghahatid ng parehong catalog gamit ang stdio para sa anumang MCP client.

## Unawain ang mga file

| File | Ginagawa nito |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Ang server ng catalog, isang `RequestLog` ng bawat kahilingang umaabot dito, at isang Streamable HTTP endpoint na nasa proseso sa likod ng mga fixture bearer token. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` para sa konteksto ng pahintulot, `createCatalogClient()`, at `readWithInput()` para sa mga MRTR round. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) at [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Ang demo sa stdio sa itaas. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Isang test para sa bawat sitwasyon ng bilang ng fetch. |

Ginagamit ng server ang low-level `Server` dahil ang catalog ang kumokontrol sa sarili nitong
mga page. Itinatakda nito ang pahiwatig ng listahan sa buong server gamit ang `cacheHints` at ibinabalik ang
`ttlMs` at `cacheScope` sa bawat pagbasa, gaya ng server sa Python.

`createCatalogClient()` naka-pin `2026-07-28`, ipinapasa ang `cachePartition` at isang
opsyonal na shared `responseCacheStore`, at pinapatay ang awtomatikong pagtupad ng MRTR.
Ipinapaliwanag ng susunod na seksiyon kung bakit.

## Paano nagka-cache ang TypeScript client

Nagka-cache ang TypeScript client bilang default, gamit ang pribadong in-memory store para sa bawat
client. Naiiba ito sa Python client sa mga paraang ipinakikita ng mga test:

| Gawi | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| Listahan na walang cursor | Unang page lang ang naka-cache. | Sinusundan ang bawat page at nagka-cache ng isang pinagsama-samang resulta sa ilalim ng mga pahiwatig ng unang page. Dalawang kahilingan ang ipinadadala rito ng malamig na listahan. |
| Listahan na may cursor, kabilang ang `""` | Palaging umaabot sa server. Ang isang `-32602` error ay nag-aalis sa naka-cache na unang page. | Palaging umaabot sa server. Ang isang `-32602` error ay walang inaalis, kaya pumapasa ang lab `cacheMode: 'refresh'` upang magsimulang muli. |
| Pribadong partition | `CacheConfig(partition=...)` | Ang opsyong `cachePartition` . |
| Orasan | `CacheConfig(clock=...)` | `Date.now`, binabasa kapag binubuo ang client. Ginagaya ng mga test ang `Date` una. |
| Pagbabago sa listahan o pag-update ng resource sa isang `subscriptions/listen` stream | Awtomatikong inaalis ng SDK ang entry. | Awtomatikong inaalis ng SDK ang entry. |
| Resultang nakuha sa pamamagitan ng `input_required`, o retry na may seed | Hindi kailanman naka-cache. | `readResource()` Nagka-cache ng pinal na resulta ng palitang awtomatikong tinupad, na naka-key sa URI lamang, at inihahatid ang entry na iyon sa susunod na retry na may seed. |

Sinasabi ng specification na ang mga resultang mula sa retry na nagdadala ng `inputResponses` o
`requestState` **AY HINDI DAPAT** i-cache. Sinasabi rin nito na ang mga client **AY HINDI DAPAT** maghatid ng
naka-cache na tugon para sa kahilingang naiiba ang method o mga parameter sa
kahilingang nagluwal dito. Nilalabag ng huling hanay ang dalawang tuntunin. Pinatutunayan ito ng canary test: ang isang naka-seed na
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` retry ay nakakakuha ng naka-cache na `json` ulat. `csv` Kaya itinatakda ng lab client ang

Kaya itinatakda ng lab client ang `inputRequired: { autoFulfill: false }`. Pagkatapos,
`readResource()` tinatanggihan ang isang resultang `input_required` may
`UNSUPPORTED_RESULT_TYPE`, at `readWithInput()` pinapatakbo ang bawat round sa pamamagitan ng
`client.request()`, na hindi kailanman nagbabasa o nagsusulat sa response cache. Kung magsimulang pumalya ang
canary matapos mag-upgrade ng SDK, tingnan muna ang mga tala ng release bago
alisin ang guard na ito.

Inilalarawan ng specification ang bawat page bilang tugong maaaring i-cache nang magkakahiwalay.
Pinili ng SDK ang pinagsama-samang resulta; nananatili itong ligtas rito dahil
naglalapat ang server ng iisang `cacheScope` sa bawat page, gaya ng hinihingi ng specification
.

## Beripikahin

```powershell
npm test
```

Asahan ang `pass 8` at `fail 0`. Pinapatakbo ng mga test ang server sa loob ng proseso gamit ang
Streamable HTTP na may custom na `fetch`, kaya walang nakikinig sa isang port. Ang mga
fixture token `Bearer local-alice` at `Bearer local-bob` ang kumakatawan sa
mga kredensiyal na napatunayan; hindi mga ito tunay na pagpapatotoo.

Bilang pagsasanay, ipabalik sa `cachePartition()` ang isang constant at patakbuhin muli ang mga
test. Pumapalya ang test na nagpapalit ng caller dahil inihahatid kay Bob ang naka-cache na profile ni Alice:
Ibalik ang hash bago magpatuloy.

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Ibalik ang hash bago magpatuloy.

## Pinagmulan ng source

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` at
  `ClientResponseCache` sa inilathalang `dist` bundle.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` at `acceptedContent()`.
- [Specification sa pag-cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  at [specification sa pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->