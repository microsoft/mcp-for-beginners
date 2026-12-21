# Kuweka katalogi akiba katika TypeScript

> Somo hili linalenga [Uainisho wa MCP wa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toleo hili la [somo la kuweka akiba](../README.md) linatoa katalogi ileile kwa kutumia
SDK ya TypeScript. Majaribio yake huhesabu maombi yanayofika kwenye seva katika kila
hali kutoka kwenye
[jedwali la idadi ya maombi](../README.md#count-the-requests-that-reach-the-server),
kwa hiyo kamilisha kwanza somo la Python.

## Mahitaji ya awali na usanidi

Tumia Node.js 26.14.0. Katika saraka hii:

```powershell
npm ci
npm run build
```

Vifurushi vya modular client, server na core vimewekwa kwenye toleo la 2.4.0, na Zod kwenye
4.6.7, `@types/node` hadi 26.0.0 na TypeScript hadi 6.0.3.

Sehemu ya `cross-spawn` override huweka commit ya toleo la upstream la 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, kwa kufuata utaratibu wa hazina
wa utegemezi uliorekebishwa wa Windows wa kuanzisha michakato. npm huthibitisha
uadilifu wa kumbukumbu ya faili ya lock; hakuna haja ya kukwepa TLS.

## Endesha

```powershell
npm run client
```

Mteja huanzisha seva kupitia stdio na kuchapisha kilichorejeshwa na kila usomaji.
Kama ilivyo kwenye somo la Python, nambari ya majibu ikijirudia inamaanisha mteja alitoa
usomaji huo kutoka kwenye akiba yake:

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

Matokeo halisi yamegawanywa katika mistari zaidi. Kila usomaji wa ripoti huchukua
maombi mawili: `input_required` raundi, kisha jaribio tena linalobeba jibu.
Hakuna kati ya hayo kinachowekwa akiba, kwa hiyo nambari huruka.

`npm start` hutoa katalogi ileile kupitia stdio kwa mteja yeyote wa MCP.

## Elewa faili

| Faili | Kazi yake |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Seva ya katalogi, `RequestLog` ya kila ombi linaloifikia, na sehemu ya mwisho ya Streamable HTTP ndani ya mchakato nyuma ya tokeni za bearer za fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` kwa muktadha wa uidhinishaji, `createCatalogClient()`, na `readWithInput()` kwa raundi za MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) na [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Onyesho la stdio hapo juu. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Jaribio moja kwa kila hali ya idadi ya maombi. |

Seva hutumia `Server` ya kiwango cha chini kwa sababu katalogi inadhibiti
kurasa zake yenyewe. Huweka kidokezo cha orodha kwa seva nzima kwa kutumia `cacheHints` na hurejesha
`ttlMs` na `cacheScope` kwa kila usomaji, kama seva ya Python.

`createCatalogClient()` huweka `2026-07-28`, hupitisha `cachePartition` na
ya hiari inayoshirikiwa `responseCacheStore`, na huzima utimilizaji otomatiki wa MRTR.
Sehemu inayofuata inaeleza sababu.

## Jinsi mteja wa TypeScript anavyoweka akiba

Mteja wa TypeScript huweka akiba kwa chaguomsingi, kwa kutumia hifadhi ya ndani ya kumbukumbu ya faragha kwa kila
mteja. Anatofautiana na mteja wa Python kwa njia zinazoonekana kwenye majaribio:

| Tabia | Python `mcp` 2.3.0 | Mteja wa TypeScript 2.4.0 |
| --- | --- | --- |
| Orodhesha bila kishale | Huweka akiba ya ukurasa wa kwanza pekee. | Hupitia kila ukurasa na kuweka jumla kwenye akiba chini ya vidokezo vya ukurasa wa kwanza. Orodha ya kwanza hutuma maombi mawili hapa. |
| Orodhesha kwa kutumia kishale, ikijumuisha `""` | Hufikia seva kila mara. Hitilafu ya `-32602` huondoa ukurasa wa kwanza uliohifadhiwa kwenye akiba. | Hufikia seva kila mara. Hitilafu ya `-32602` haiondoi chochote, kwa hiyo maabara hupita `cacheMode: 'refresh'` ili kuanza tena. |
| Mgawanyo wa faragha | `CacheConfig(partition=...)` | Chaguo la `cachePartition` . |
| Saa | `CacheConfig(clock=...)` | `Date.now`, husomwa unapounda mteja. Majaribio hudanganya `Date` kwanza. |
| Mabadiliko ya orodha au sasisho la rasilimali kwenye `subscriptions/listen` mtiririko | SDK huondoa ingizo kwenye akiba kiotomatiki. | SDK huondoa ingizo kwenye akiba kiotomatiki. |
| Jibu lililofikiwa kupitia `input_required`, au jaribio tena lililoanzishwa kwa data ya awali | Halihifadhiwi kamwe kwenye akiba. | `readResource()` huweka kwenye akiba matokeo ya mwisho ya ubadilishanaji uliotimizwa kiotomatiki, kwa kutumia URI pekee kama ufunguo, na hutoa ingizo hilo kwa jaribio tena la baadaye lililoanzishwa kwa data ya awali. |

Uainisho unasema kwamba matokeo kutoka kwa jaribio tena linalobeba `inputResponses` au
`requestState` **HAIPASWI** kuhifadhiwa kwenye akiba. Pia unasema kwamba wateja **HAWAPASWI** kutoa
jibu lililohifadhiwa kwenye akiba kwa ombi ambalo mbinu au vigezo vyake vinatofautiana na
ombi lililolizalisha. Mstari wa mwisho unakiuka sheria zote mbili. Jaribio la canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` linathibitisha hilo: jaribio tena lililoanzishwa kwa data ya awali `json` hupokea `csv` ripoti iliyohifadhiwa kwenye akiba.

Kwa hiyo mteja wa maabara huweka `inputRequired: { autoFulfill: false }`. Kisha
`readResource()` hukataa matokeo ya `input_required` yenye
`UNSUPPORTED_RESULT_TYPE`, na `readWithInput()` huendesha kila raundi kupitia
`client.request()`, ambayo haisomi wala kuandika akiba ya majibu. Ikiwa
jaribio la canary litaanza kushindwa baada ya kuboresha SDK, angalia maelezo ya toleo kabla ya
kuondoa ulinzi huu.

Uainisho unaeleza kila ukurasa kama jibu linaloweza kuwekwa kwenye akiba kivyake.
Jumla ni chaguo la usanifu la SDK; ni salama hapa kwa sababu
seva hutumia `cacheScope` moja kwa kila ukurasa, kama uainisho
unavyohitaji.

## Thibitisha

```powershell
npm test
```

Tarajia `pass 8` na `fail 0`. Majaribio huendesha seva ndani ya mchakato kupitia
Streamable HTTP yenye `fetch`maalum, kwa hiyo hakuna kinachosikiliza kwenye mlango. Tokeni za
fixture `Bearer local-alice` na `Bearer local-bob` hutumika badala ya
vitambulisho vilivyothibitishwa; si uthibitishaji halisi.

Kama zoezi la kujipima, fanya `cachePartition()` irejeshe thamani isiyobadilika kisha endesha
majaribio tena. Jaribio la kubadilisha mpigaji hushindwa kwa sababu Bob hupewa wasifu wa Alice uliohifadhiwa kwenye
akiba:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Rejesha heshi kabla ya kuendelea.

## Asili ya chanzo

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` na
  `ClientResponseCache` katika kifurushi kilichochapishwa `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` na `acceptedContent()`.
- [Uainisho wa kuweka akiba](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  na [uainisho wa uwekaji kurasa](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->