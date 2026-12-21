# Kiini kisicho na hali chenye Java

> Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jifunze ugunduzi, metadata ya kila ombi, handles zilizo wazi na idhini katika replica mbalimbali
kwa kutumia SDK rasmi ya MCP ya Java. Soma
[somo na onyo kuhusu utambulisho wa ndani pekee](../../README.md) kabla ya kuendesha hali ya HTTP
.

Toleo hili linatumia API ya kisasa ya SDK pekee, `io.modelcontextprotocol.modern`. Hali
litumii API ya zamani ya `io.modelcontextprotocol.server` na
`io.modelcontextprotocol.client` vifurushi au Spring. Hufanya kazi kama matoleo ya Python,
TypeScript na C# na hupita majaribio yale yale yasiyofungamana na lugha.

## Mahitaji ya awali na usanidi

Tumia Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x na Python 3.13.17 kwa
viendeshaji vya majaribio vya maktaba sanifu. Katika saraka hii:

```powershell
mvn -B -ntp clean verify
```

Hii hukusanywa kwa kutumia `--release 25`, huendesha majaribio matatu ya JUnit na huunda faili mbili za jar
zinazoweza kuendeshwa: `target\server.jar` na `target\client.jar`. Ukusanyaji huchukulia
maonyo kama makosa.

Matoleo yaliyowekwa ni:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` pamoja na Jackson 3 JSON
  kiweka ramani).
- `tomcat-embed-core` 11.0.29, kontena la servlet linaloendesha SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ambayo huandika kumbukumbu kwenye stderr ili STDIO ibaki safi.
- JUnit 6.1.3.

SDK yenyewe huleta `reactor-core` 3.9.0-RC1, ambalo ndilo toleo
`mcp-core` linalotangazwa na 2.2.0. Sampuli hii hailibadilishi.

Faili za chanzo ziko katika `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` ina zana mbili na hifadhi ya pamoja ya vikapu:
  handles zinazotolewa na seva na kufungamanishwa na mpigaji, muda wa kuisha wa sekunde 300 na kikomo cha
  vikapu 100.
- `StatelessServer.java` huendesha SDK moja `McpServer` kupitia STDIO, au kwa kutumia `--http`
  huendesha replica mbili za Tomcat nyuma ya lango.
- `LocalBoundary.java` ni kichujio cha servlet chenye ukaguzi wa Origin, Host na
  tokeni za kufundishia. Humkabidhi mpigaji kwa SDK kupitia muktadha wa usafirishaji.
  muktadha.
- `Gateway.java` ni lango la HTTP la round-robin linaloongeza kichwa cha `X-Replica` kichwa
  kwa kila jibu.
- `StatelessClient.java` ni mteja wa SDK: ugunduzi, uchunguzi wa toleo lisilotumika, vidokezo vya akiba na handle inayoendelea kwenye replica nyingine.
  handle inayoendelea kwenye replica nyingine.

## Endesha

```powershell
java -jar target\client.jar
```

Mteja huanzisha `target\server.jar` kupitia STDIO na kuchapisha:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Mteja huweka toleo maalum na kufanya ugunduzi halisi, bila njia mbadala ya zamani.
ya zamani.

Kwa HTTP, iache seva hii ikiendelea kufanya kazi:

```powershell
java -jar target\server.jar --http
```

Huchapisha `{"url":"http://127.0.0.1:8017/mcp"}`. Tumia `--port 0` ili kuchagua
mlango usiotumika. Katika terminal nyingine:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Tarajia `Created on A; continued on B` (au `B` kisha `A`) na
`Documents: guide`. Simamisha seva kwa Ctrl+C.

## Thibitisha

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Tarajia:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Jaribio la itifaki:** majaribio matano yamefaulu.
- **Jaribio la nakala ya mawasiliano:** jaribio moja lililofaulu linalocheza tena hatua zote tisa za
  nakala ya ujumbe inayoshirikiwa.
- **Kikaguzi:** zana mbili zimeorodheshwa kwa mpangilio: `create_basket` kisha
  `add_document`.

Majaribio huanzisha na kusimamisha seva zao. Chanzo cha API na mipaka ya ushahidi vimeelezwa katika
somo [somo](../../README.md#inspector-and-source-provenance).

## SDK ya Java hufanya na haifanyi nini hapa

SDK hushughulikia kiini cha itifaki. Sampuli hii huitumia kwa:

- `server/discover` na bahasha ya kila ombi. Ombi lisilo na `_meta` hupata Invalid Params
  `_meta` . Toleo lisilotumika hupata (`-32602`), huku matoleo yanayotumika yakiorodheshwa katika
  `-32022`humo. `data.supported`.
- Vidokezo vya akiba. `ToolsFeature.ofSync` chaguo-msingi `tools/list` kuwa `ttlMs=0` na
  `cacheScope=private`. Hifadhi ya msimbo hurejesha zana kwa mpangilio usiobadilika.
- Kukagua kuwa `Mcp-Method` na `Mcp-Name` vichwa vinalingana na mwili, na kutumia
  `-32020` ikiwa havilingani.
- Kuthibitisha hoja za zana na matokeo yaliyopangwa kwa kutumia skima za ingizo
  na matokeo za kila zana.
- Ukaguzi wa kichwa cha Host kupitia `DefaultServerTransportSecurityValidator`.
- Kupitia HTTP, hakuna kichwa cha kipindi. Kila ombi hushughulikiwa kivyake, kwa hiyo
  lango linaweza kulituma kwa replica yoyote kati ya hizo mbili.

Sampuli hii huongeza baadhi ya mambo yenyewe, na baadhi ya sehemu hazijatekelezwa:

- **Uthibitishaji wa Origin.** Somo hukubali Origin za `http` pekee kwa
  `localhost` au `127.0.0.1`; Origin tupu na zisizo za loopback hupokea 403.
- **Utambulisho wa mpigaji.** Ulinganishaji wa bearer-token na mpigaji ni msimbo wa sampuli na
  hukubali tokeni mbili tu za ndani za kufundishia zilizotajwa kwenye nyaraka. SDK hutoa
  `contextExtractor` hook inayomkabidhi mpigaji kwa zana. Kupitia STDIO hakuna
  vichwa, kwa hiyo mpigaji ni `local-process`.
- **Uchunguzi wa toleo lisilotumika.** Mteja wa SDK hutuma toleo lake la itifaki kila mara. Mteja huunda
  bahasha ya ombi `1900-01-01` kwa mkono na
  hulituma kupitia njia ya `exchange` ya usafirishaji ya SDK.
- **Replica na lango.** Replica zote mbili huendeshwa katika JVM moja na hushiriki hifadhi ya vikapu
  na ufunguo unaofunga hali ya maombi yanayohitaji safari nyingi. Kundi la
  michakato tofauti lingehitaji hifadhidata na ufunguo wa pamoja uliosanidiwa. Lango ni msimbo wa sampuli, si sehemu ya SDK.
  Lango ni msimbo wa sampuli, si sehemu ya SDK.
- **Haijajaribiwa.** Maombi yanayohitaji safari nyingi (`input_required`),
  `subscriptions/listen`, na rasilimali zinaungwa mkono na SDK lakini hazitumiki
  katika somo hili, kwa hiyo majaribio hayazikagui.
- **Hakiungwi mkono.** Kiendelezi cha Tasks hakiungwi mkono na Java SDK 2.2.0
  ([seva](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [mteja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Sampuli hii haidai kuwa inaunga mkono kiendelezi.
- **Uthabiti wa API.** API ya kisasa inaweza kubadilika katika matoleo madogo hadi 3.0.
- **Saraka za muda.** Tomcat huunda saraka tupu za muda chini ya
  `%TEMP%\mcp-for-beginners-17-java`. Unaweza kuzifuta baada ya kuendesha.

## Tofauti za uhamishaji

Haya ndiyo mabadiliko kutoka kwa seva ya Java iliyoandikwa kwa toleo la 2025-11-25.
Vyanzo:
[maelezo ya toleo la Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[Seva ya MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[Mteja wa MCP (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
na [orodha ya mabadiliko ya vipimo](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Kwa mabadiliko ya API ndani ya mfululizo wa 2.x, tazama
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Kuchagua API.** Seva ya kipindi cha 2025-11-25 hutumia API ya zamani ya
  `io.modelcontextprotocol.server.McpServer`. Seva hii hutumia
  `io.modelcontextprotocol.modern.server.McpServer`. Unachagua itifaki kwa
  kuchagua kifurushi; hakuna kinachobadilika kiotomatiki.
- **Mabadilishano ya kuanzisha muunganisho.** Mabadilishano ya `initialize` na `notifications/initialized` yaliondolewa. Seva ya kisasa hukataa
  kwa hitilafu ya toleo lisilotumika. Wateja huita `initialize` hitilafu ya toleo lisilotumika.
  Wateja huita `server/discover`, au hutuma ombi moja kwa moja.
- **Uwezo na toleo.** Vilijadiliwa mara moja kwa kila muunganisho. Sasa
  kila ombi huvibeba ndani ya `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, na
  `clientInfo`).
- **Vipindi.** Hakuna `Mcp-Session-Id` kichwa wala hali ya kila kipindi.
  Seva haitumi kichwa cha kipindi. Hali huhifadhiwa kwenye handles zinazotolewa na seva
  na kufungamanishwa na mpigaji.
- **Vichwa vya HTTP.** Wateja hutuma `Mcp-Method` na `Mcp-Name`, na seva
  huvikagua dhidi ya mwili.
- **Katalogi.** Vipimo vilivyosajiliwa kwenye seva vimebadilishwa na
  hifadhi unazotekeleza, kama vile `McpSyncToolRepository`, zenye vidokezo vya
  akiba.
- **Maombi kutoka seva kwenda kwa mteja.** Sampuli, uombaji wa taarifa, mizizi na ping
  vimebadilishwa na `input_required` matokeo. Mizizi, sampuli na uandishi wa kumbukumbu
  vimeacha kupendekezwa.

Chaguo la zamani lisilo na hali (`McpStatelessSyncServer` lenye
`HttpServletStatelessServerTransport`) si itifaki ya 2026-07-28. Bado
hutumia itifaki ya 2025-11-25 na matoleo ya awali. Maelezo ya toleo la 2.2.0 yanasema kifurushi cha kisasa kipo
"ili kutofautisha itifaki hii ya 'kisasa, isiyo na hali' na utekelezaji wa
'zamani, usio na hali'". Ikiwa unatumia Spring AI 2.1.0, chagua hali ya
`MODERN` waziwazi; chaguo-msingi la zamani halifanyi seva iendane na
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->