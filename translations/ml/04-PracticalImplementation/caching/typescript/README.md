# TypeScript-ൽ ഒരു കാറ്റലോഗ് കാഷെ ചെയ്യുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ [കാഷെ ചെയ്യൽ പാഠത്തിന്റെ](../README.md) അതേ കാറ്റലോഗ് നൽകുന്നത്
TypeScript SDK ഉപയോഗിച്ചാണ്. ഇതിലെ പരിശോധനകൾ ഓരോ
സാഹചര്യത്തിലും സെർവറിലെത്തുന്ന അഭ്യർത്ഥനകളുടെ എണ്ണം
[ലഭ്യമാക്കൽ-എണ്ണൽ പട്ടികയിൽ](../README.md#count-the-requests-that-reach-the-server),
കണക്കാക്കുന്നു; അതിനാൽ ആദ്യം Python പാഠം പൂർത്തിയാക്കുക.

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

Node.js 26.14.0 ഉപയോഗിക്കുക. ഈ ഡയറക്ടറിയിൽ:

```powershell
npm ci
npm run build
```

മോഡുലാർ client, server, core പാക്കേജുകൾ 2.4.0-ലും Zod
4.6.7, `@types/node` 26.0.0-ലും TypeScript 6.0.3-ലും പിൻ ചെയ്‌തിരിക്കുന്നു.

ഈ `cross-spawn` override, upstream 7.1.1 റിലീസ് commit-നെ പിൻ ചെയ്യുന്നു
`f408280b07671b1c24d22c7282259016da80403a`, റിപ്പോസിറ്ററിയിലെ പതിവ് പിന്തുടർന്ന്
Windows-ൽ പ്രക്രിയകൾ ആരംഭിക്കുന്നതിനുള്ള പാച്ച് ചെയ്ത dependency-ക്കായി. npm
lockfile-ന്റെ ആർക്കൈവ് സമഗ്രത പരിശോധിക്കുന്നു; TLS ബൈപാസ് ആവശ്യമില്ല.

## പ്രവർത്തിപ്പിക്കുക

```powershell
npm run client
```

client, stdio വഴി server ആരംഭിച്ച് ഓരോ വായനയും തിരികെ നൽകിയതെന്തെന്ന് പ്രിന്റ് ചെയ്യുന്നു.
Python പാഠത്തിലെന്നപോലെ, ആവർത്തിക്കുന്ന പ്രതികരണ നമ്പർ സൂചിപ്പിക്കുന്നത് client ആ വായന
കാഷെയിൽ നിന്നാണ് നൽകിയതെന്നാണ്:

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

യഥാർത്ഥ ഔട്ട്‌പുട്ട് കൂടുതൽ വരികളിലായി ഇൻഡന്റ് ചെയ്തിരിക്കുന്നു. ഓരോ റിപ്പോർട്ട് വായനയ്ക്കും രണ്ട്
അഭ്യർത്ഥനകളുണ്ട്: ഒരു `input_required` റൗണ്ട്, തുടർന്ന് ഉത്തരം ഉൾക്കൊള്ളുന്ന ഒരു വീണ്ടുംശ്രമം.
ഇവ രണ്ടും കാഷെ ചെയ്യപ്പെടുന്നില്ല; അതിനാൽ നമ്പറുകളിൽ ഇടവേളയുണ്ടാകും.

`npm start` ഏതൊരു MCP client-നും stdio വഴി അതേ കാറ്റലോഗ് നൽകുന്നു.

## ഫയലുകൾ മനസ്സിലാക്കുക

| ഫയൽ | അതിന്റെ പ്രവർത്തനം |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | കാറ്റലോഗ് server, അതിലെത്തുന്ന ഓരോ അഭ്യർത്ഥനയുടെയും `RequestLog` ഒരു |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` ഒരു authorization context-നായി, `createCatalogClient()`, കൂടാതെ `readWithInput()` MRTR റൗണ്ടുകൾക്കായി. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) യും [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | മുകളിലെ stdio ഡെമോ. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ഓരോ fetch-count സാഹചര്യത്തിനും ഓരോ പരിശോധന. |

server താഴ്ന്നതലത്തിലുള്ള `Server` ഉപയോഗിക്കുന്നു, കാരണം കാറ്റലോഗ് അതിന്റെ സ്വന്തം
പേജുകൾ നിയന്ത്രിക്കുന്നു. ഇത് server-തലത്തിൽ list hint സജ്ജമാക്കുന്നത് `cacheHints` ഉപയോഗിച്ചും മടക്കിനൽകുന്നത്
`ttlMs` യും `cacheScope` ഓരോ വായനയിലും ഉപയോഗിച്ചുമാണ്; Python server-നെപ്പോലെ.

`createCatalogClient()` പിൻ ചെയ്യുന്നു `2026-07-28`, കൈമാറുന്നു `cachePartition` കൂടാതെ ഒരു
ഐച്ഛികമായ പങ്കിട്ട `responseCacheStore`, MRTR സ്വയമേവ പൂർത്തിയാക്കൽ ഓഫാക്കുകയും ചെയ്യുന്നു.
അടുത്ത വിഭാഗം അതിന്റെ കാരണം വിശദീകരിക്കുന്നു.

## TypeScript client എങ്ങനെ കാഷെ ചെയ്യുന്നു

TypeScript client സ്ഥിരസ്ഥിതിയായി കാഷെ ചെയ്യുന്നു; ഓരോ
client-നും സ്വകാര്യമായ ഇൻ-മെമ്മറി സംഭരണിയുണ്ട്. പരിശോധനകളിലൂടെ വ്യക്തമാകുന്ന വിധത്തിൽ ഇത് Python client-ിൽ നിന്ന് വ്യത്യസ്തമാണ്:

| പ്രവർത്തനം | Python `mcp` 2.3.0 | TypeScript client 2.4.0 |
| --- | --- | --- |
| cursor ഇല്ലാത്ത list | ആദ്യ പേജ് മാത്രം കാഷെ ചെയ്യുന്നു. | എല്ലാ പേജുകളിലൂടെയും പോയി ആദ്യ പേജിന്റെ hints-ന് കീഴിൽ ഒരു സംയുക്ത ഫലം കാഷെ ചെയ്യുന്നു. ഇവിടെ ആദ്യത്തെ list രണ്ട് അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നു. |
| cursor ഉള്ള list, ഇതുൾപ്പെടെ `""` | എപ്പോഴും server-നെ സമീപിക്കുന്നു. ഒരു `-32602` പിശക് കാഷെ ചെയ്ത ആദ്യ പേജ് നീക്കംചെയ്യുന്നു. | എപ്പോഴും server-നെ സമീപിക്കുന്നു. ഒരു `-32602` പിശക് ഒന്നും നീക്കംചെയ്യുന്നില്ല; അതിനാൽ ലാബ് `cacheMode: 'refresh'` വീണ്ടും ആരംഭിക്കാൻ |
| സ്വകാര്യ വിഭജനം | `CacheConfig(partition=...)` | ഈ `cachePartition` ഓപ്ഷൻ. |
| ഘടികാരം | `CacheConfig(clock=...)` | `Date.now`, client സൃഷ്ടിക്കുമ്പോൾ വായിക്കുന്നത്. പരിശോധനകൾ mock ചെയ്യുന്നത് `Date` ആദ്യത്തേതാണ്. |
| ഒരു `subscriptions/listen` stream-ലുണ്ടാകുന്ന list മാറ്റമോ resource അപ്‌ഡേറ്റോ | SDK സ്വയമേവ എൻട്രി നീക്കംചെയ്യുന്നു. | SDK സ്വയമേവ എൻട്രി നീക്കംചെയ്യുന്നു. |
| ഇതിലൂടെ ലഭിച്ച ഒരു ഫലം `input_required`, അല്ലെങ്കിൽ സീഡ് ചെയ്ത വീണ്ടുംശ്രമം | ഒരിക്കലും കാഷെ ചെയ്യപ്പെടുന്നില്ല. | `readResource()` സ്വയമേവ പൂർത്തിയാക്കിയ കൈമാറ്റത്തിന്റെ അന്തിമഫലം, URI മാത്രം ഉപയോഗിച്ച് കീ ചെയ്ത് കാഷെ ചെയ്യുകയും പിന്നീട് വരുന്ന സീഡ് ചെയ്ത വീണ്ടുംശ്രമത്തിന് ആ എൻട്രി നൽകുകയും ചെയ്യുന്നു. |

വീണ്ടുംശ്രമത്തിൽ ഉൾക്കൊള്ളുന്ന `inputResponses` അല്ലെങ്കിൽ
`requestState` **ചെയ്യരുത്** ഫലങ്ങൾ കാഷെ ചെയ്യപ്പെടണമെന്ന് specification പറയുന്നു. client-ുകൾ **ചെയ്യരുത്** നൽകാനും
ആവശ്യമുണ്ട്: കാഷെ ചെയ്ത പ്രതികരണം നൽകുന്ന അഭ്യർത്ഥനയുടെ method-ഓ parameters-ഓ അത് സൃഷ്ടിച്ച
അഭ്യർത്ഥനയിൽ നിന്ന് വ്യത്യസ്തമായിരിക്കരുത്. അവസാന വരി ഈ രണ്ട് നിയമങ്ങളും ലംഘിക്കുന്നു. canary പരിശോധന
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` ഇത് തെളിയിക്കുന്നു: സീഡ് ചെയ്ത ഒരു `json` വീണ്ടുംശ്രമത്തിന് കാഷെ ചെയ്ത `csv` റിപ്പോർട്ട് ലഭിക്കുന്നു.

അതുകൊണ്ട് ലാബിലെ client സജ്ജമാക്കുന്നത് `inputRequired: { autoFulfill: false }`ആണ്. തുടർന്ന്
`readResource()` ഒരു `input_required` ഫലം
`UNSUPPORTED_RESULT_TYPE`ഉള്ളതാണോ എന്ന് പരിശോധിക്കുകയും `readWithInput()` എല്ലാ റൗണ്ടുകളും ഇതിലൂടെ നടത്തുകയും ചെയ്യുന്നു
`client.request()`, ഇത് പ്രതികരണ കാഷെ വായിക്കുകയോ എഴുതുകയോ ചെയ്യില്ല. ഒരു SDK അപ്‌ഗ്രേഡിന് ശേഷം
canary പരാജയപ്പെടാൻ തുടങ്ങിയാൽ, ഈ സംരക്ഷണം നീക്കുന്നതിനുമുമ്പ്
റിലീസ് കുറിപ്പുകൾ പരിശോധിക്കുക.

ഓരോ പേജിനെയും സ്വതന്ത്രമായി കാഷെ ചെയ്യാവുന്ന പ്രതികരണമായാണ് specification വിവരിക്കുന്നത്.
സംയുക്ത ഫലം SDK-യുടെ രൂപകൽപ്പനാ തിരഞ്ഞെടുപ്പാണ്; ഇവിടെ അത് സുരക്ഷിതമാണ്, കാരണം
server ഓരോ പേജിനും ഒരേ `cacheScope` പ്രയോഗിക്കുന്നു; specification
ആവശ്യപ്പെടുന്നതുപോലെ.

## പരിശോധിച്ചുറപ്പിക്കുക

```powershell
npm test
```

പ്രതീക്ഷിക്കേണ്ടത് `pass 8` യും `fail 0`യുമാണ്. പരിശോധനകൾ server-നെ പ്രക്രിയയ്ക്കുള്ളിൽ
Streamable HTTP-യിലൂടെ, ഒരു ഇഷ്ടാനുസൃത `fetch`ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുന്നു; അതിനാൽ ഒരു port-ലും ഒന്നും കേൾക്കുന്നില്ല. ഈ
fixture token-ുകളും `Bearer local-alice` യും `Bearer local-bob` സാധുവാക്കിയ credentials-ന് പകരം ഉപയോഗിക്കുന്നവയാണ്; ഇവ യഥാർത്ഥ authentication അല്ല.
ആധികാരികവൽക്കരണം.

പരിശീലന പരിശോധനയായി, `cachePartition()` ഒരു സ്ഥിരമായ മൂല്യം മടക്കിനൽകുന്നവിധം മാറ്റി
വീണ്ടും പ്രവർത്തിപ്പിക്കുക. Bob-ന് Alice-ന്റെ
കാഷെ ചെയ്ത profile നൽകുന്നതിനാൽ caller-switch പരിശോധന പരാജയപ്പെടും:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

തുടരുന്നതിനുമുമ്പ് hash പഴയപടിയാക്കുക.

## ഉറവിടത്തിന്റെ ഉത്ഭവം

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` യും
  `ClientResponseCache` പ്രസിദ്ധീകരിച്ച `dist` bundle-ലും.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` യും `acceptedContent()`.
- [കാഷെ ചെയ്യൽ specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  യും [പേജ് നമ്പറിംഗ് specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->