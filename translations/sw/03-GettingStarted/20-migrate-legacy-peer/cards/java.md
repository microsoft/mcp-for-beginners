# Kadi ya uhamiaji ya Java

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia kadi hii kuhamisha rika la MCP la Java kutoka marekebisho ya
2026-07-28. Inashughulikia usawa wa vipengele vya msingi pekee na haina mazoezi ya viendelezi.

## Chagua maktaba

- **SDK rasmi.** Tumia MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API ya 2026-07-28 imo katika `io.modelcontextprotocol.modern.server` (kiingilio cha
  kuanzia `McpServer`) na `io.modelcontextprotocol.modern.client` (kiingilio cha kuanzia
  `McpClient`). Ya zamani `io.modelcontextprotocol.server` na
  `io.modelcontextprotocol.client` vifurushi havijabadilika na bado vinatumia
  marekebisho ya zamani. Unachagua itifaki kwa kuchagua kifurushi. Tazama
  [maelezo ya toleo la 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  na
  [mwongozo wa kisasa wa seva](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Chagua itifaki ya kisasa waziwazi. Bila
  mpangilio huo, seva au muunganisho utabaki kwenye itifaki ya zamani:
  - Seva: `spring.ai.mcp.server.protocol=MODERN`Tazama
    [MCP 2026-07-28 ("ya Kisasa") Seva](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Mteja: weka `protocol: MODERN` kwenye kila
    `spring.ai.mcp.client.streamable-http.connections.<name>` kiingilio. Tazama
    [MCP 2026-07-28 ("ya Kisasa") Miunganisho](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** si MCP SDK rasmi. Orodha ya
  [SDK](https://modelcontextprotocol.io/docs/sdk) inaorodhesha
  `modelcontextprotocol/java-sdk` kwa Java. Mfano wa LangChain4j hauonyeshi
  uzingatiaji wa 2026-07-28.

## Itifaki ya zamani isiyo na hali si itifaki ya Julai isiyo na hali

Seva ya zamani ya SDK isiyo na hali (`McpStatelessSyncServer` iliyo na
`HttpServletStatelessServerTransport`) hutumia 2025-11-25 na
marekebisho ya awali. Kuiendesha bila vipindi hakuiundi kuwa seva ya 2026-07-28.
Maelezo ya toleo la 2.2.0 yanaweka itifaki mpya kwenye kifurushi chake ili
kutofautisha itifaki hii ya 'kisasa, isiyo na hali' na utekelezaji wa 'zamani, usio na hali'
".

## Mabadiliko gani

- Hakuna `initialize` mshikemshike wa kuanzisha mawasiliano. Seva ya kisasa hukataa `initialize`
  kwa hitilafu ya toleo lisilotumika. Wateja huita `server/discover`, au hutuma
  ombi moja kwa moja.
- Kila ombi lina toleo la itifaki, uwezo wa mteja na
  taarifa za mteja ndani ya `_meta`. Bahasha ikikosekana, Invalid Params hurudishwa (`-32602`), na toleo
  lisilotumika husababisha `-32022`.
- Hakuna `Mcp-Session-Id` kichwa. Hali huhifadhiwa katika vidhibiti vinavyotolewa na seva
  ambavyo vimefungamanishwa na mpigaji.
- Wateja wa HTTP hutuma `Mcp-Method` na `Mcp-Name`, na seva huzikagua
  ikilinganishwa na mwili wa ombi (`-32020` kunapokuwa na kutolingana).
- Maombi yanayoanzishwa na seva hubadilishwa na maombi ya mizunguko mingi:
  seva hurudisha matokeo yenye `resultType: "input_required"`. Roots,
  sampling na logging ni
  [vilivyoondolewa](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Tazama
  [kumbukumbu ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Daraja na viendelezi

Java iko kwenye Tier 2 katika [orodha ya SDK](https://modelcontextprotocol.io/docs/sdk).
Ukurasa wa [madaraja ya SDK](https://modelcontextprotocol.io/community/sdk-tiers) unasema
SDK za Tier 2 "hudumishwa kikamilifu na zinafanyiwa kazi ili kufikia usaidizi kamili wa vipimo". Daraja halihakikishi kamwe usaidizi wa viendelezi: ukurasa huo huo unasema
kwamba viendelezi vya itifaki kama Tasks "havihitajiki katika daraja lolote". Java SDK
2.2.0 inaorodhesha Tasks chini ya "Bado Hazitumiki" kwa
seva
[na inaorodhesha "Viendelezi, pamoja na Tasks" kwa](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
mteja
[Usidai kuwa Java inasaidia viendelezi kwa kutegemea kadi hii.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Tekeleza ukaguzi wa usawa

## Toleo la Java la

somo kuu la itifaki isiyo na hali
[huendesha](../../17-stateless-core/solution/java/README.md) majaribio yaleyale yasiyofungamana na lugha kama suluhisho za Python, TypeScript na C.
Tumia Temurin JDK 25.0.5.1+2, Maven 3.9.x na Python 3.13.17. Kutoka# Tarajia:
Maven
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Jaribio la itifaki

- **na:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Jaribio la nakala ya mawasiliano:** `Ran 5 tests` na `OK`.
- **. Jaribio hurudia hatua zote tisa:** `Ran 1 test` za nakala ya pamoja ya mawasiliano kwenye waya. `OK`Ukaguzi huu unahusu ugunduzi, bahasha ya kila ombi na hitilafu za matoleo, vidokezo vya akiba kwa mpangilio maalum wa zana, na kidhibiti kilichofungamanishwa na mpigaji katika nakala mbili. Hauchunguzi maombi ya mizunguko mingi,
  , rasilimali au kiendelezi chochote.

Fanya zoezi la rika la zamani
Zoezi la
rika la zamani la Java
`subscriptions/listen`huunganisha wateja wa kisasa na wa zamani wa SDK 2.2.0 na rika zilezile za Python zilizogandishwa zinazotumiwa na suluhisho la Python, kisha hukagua mawasiliano kwenye waya. Tumia JDK na Maven zilezile, pamoja na Python 3.10 au

## za baadaye kama

. Kutoka [Tarajia](../solution/java/README.md) . Majaribio
yalibaini yafuatayo kuhusu SDK 2.2.0:
Hakuna urejeshaji wa kiotomatiki
Mteja wa kisasa hatumi kamwe `python`, na mteja wa zamani huituma kila mara. Kuchagua kifurushi ni
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

kuchagua enzi, kwa hiyo suluhisho hurudi kwenye toleo la zamani tu ukichagua kufanya hivyo. `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`Mteja wa kisasa hauchunguzi peke yake
Piga

- **kwanza..** Bila hilo, ombi la
  `initialize`kwa rika la 2025-11-25 hufaulu bila hitilafu,
  kwa sababu mteja huchukulia kutokuwepo kwa
- **kuwa kumekamilika. Ni kifuatiliaji cha.** ulinzi pekee kinachogundua hilo. `discover()` Mteja wa kisasa hauhakiki
  ikilinganishwa na `tools/call` . Suluhisho huthibitisha kwa kutumia
  ya SDK. Mteja wa zamani huthibitisha tu unapopiga `resultType` HTTP 401 na 403 huwasilishwa kama
  pamoja na hali,
- **vichwa na mwili, kwa hiyo changamoto `structuredContent`** hubaki. Suluhisho
  `outputSchema`halitumii kamwe
  `JsonSchemaValidator`baada ya hizo.
  `enableCallToolSchemaCaching(true)`.
- **Mteja wa kisasa hauhakiki `McpHttpStatusException`** ikilinganishwa na
  . Suluhisho huthibitisha kwa kutumia `WWW-Authenticate` ya SDK. Mteja wa zamani huthibitisha tu unapopiga
  HTTP 401 na 403 huwasilishwa kama `initialize` pamoja na hali, vichwa na mwili, kwa hiyo changamoto hubaki. Suluhisho halitumii

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->