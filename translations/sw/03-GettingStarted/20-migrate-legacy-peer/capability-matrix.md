# Jedwali la uwezo: kile ambacho kila lugha inathibitisha

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ukurasa huu unaonyesha tabia zipi za MCP `2026-07-28` ambazo kozi hii inathibitisha katika kila
lugha, na jinsi inavyofanya hivyo. Kila kisanduku ni mojawapo ya hali hizi:

- **Imejaribiwa**: jaribio katika CI ya sampuli huchunguza tabia hiyo na hushindwa kwa
  sababu inayofaa. Kisanduku kinataja jaribio.
- **Haijaungwa mkono kama ilivyotarajiwa**: SDK iliyowekwa haijumuishi kipengele hicho. Huo ni
  ukomo unaojulikana, si hitilafu.
- **Haijajengwa**: kozi haina sampuli ya mchanganyiko huu. Kisanduku kinaeleza
  sababu.
- **HAIJATHIBITISHWA**: kuna sampuli au kijisehemu cha msimbo, lakini hakuna jaribio katika hazina hii
  linalotekeleza tabia hiyo. Kisanduku kinaeleza sababu.

Go ni safu ya marejeo pekee. Kozi haina mkondo wa Go, kwa hiyo hakuna kisanduku cha Go
kinachotathminiwa. Tazama [maelezo ya marejeo ya Go na Ruby](cards/reference-go-ruby.md).

Ilikaguliwa mwisho tarehe 2026-12-05 kulingana na matoleo yaliyowekwa katika [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 pamoja na adapta ya Node 2.1.2, C# 2.4.1, Java
2.2.0, na Rust `rmcp` 3.12.1. Visanduku vyote vya "Imejaribiwa" vilifaulu katika
jaribio la CI ya sampuli ya ndani tarehe 2026-12-04 na 2026-12-05.

> [!IMPORTANT]
> Jedwali hili halitoi ahadi kuhusu kila kisanduku. API ya kisasa ya Java 2.2.0 haina usaidizi wa Tasks
> mambo mawili ya mwisho ya Foundry hayathibitishi toleo la itifaki kwenye waya, na
> kozi haina moduli ya Go. Weka upya msingi wa ukurasa huu kwa kutumia tu toleo thabiti la MCP
> lenye lebo.

## Itifaki kuu

| Tabia | Python | TypeScript | C# | Java | Rust | Go (marejeo) |
| --- | --- | --- | --- | --- | --- | --- |
| Nakala ya pamoja ya hatua tisa za itifaki kwenye waya: ugunduzi, `_meta`, `-32022`, `tools/list` kama ombi la kwanza la kisasa, utambulisho ni wa hiari | Imejaribiwa: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) dhidi ya `solution/python` | Imejaribiwa: `npm test` inaendesha `test_transcript.py` dhidi ya `solution/typescript` | Imejaribiwa: `test_transcript.py` dhidi ya `solution/dotnet` | Imejaribiwa: `test_transcript.py` dhidi ya `solution/java` | Imejaribiwa: `test_transcript.py` dhidi ya `solution/rust` | Marejeo pekee |
| Vitambulishi visivyo na hali vimefungwa kwa mpigaji katika nakala mbalimbali (M1) | Imejaribiwa: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Imejaribiwa: hati hiyo hiyo kupitia `npm test` | Imejaribiwa: hati hiyo hiyo dhidi ya `solution/dotnet` | Imejaribiwa: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Imejaribiwa: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Marejeo pekee |
| Ukaguzi wa toleo kwa kila ombi kwenye stdio (M2) | Imejaribiwa: `17 test_protocol.py` | Imejaribiwa, kwa kutumia suluhisho la muda lililopewa lebo: SDK 2.4.0 `serveStdio` hukagua ombi la kwanza pekee. Tazama [kadi ya TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Imejaribiwa: `17 test_protocol.py` | Imejaribiwa: `17 test_protocol.py` | Imejaribiwa: `17 test_protocol.py` | Marejeo pekee |
| Mteja wa SDK hubandika toleo (`ProtocolVersion`, matokeo yaliyopangwa yenye thamani batili, maudhui yenye maelezo) | Imejaribiwa: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Imejaribiwa: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Imejaribiwa: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | HAIJATHIBITISHWA: kadi ya Java inaonyesha mteja wa kisasa, lakini seva na mteja wa URL pekee ndizo zenye majaribio | Imejaribiwa: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Marejeo pekee |
| Kurudi nyuma kwa mlingani wa zamani, kinga dhidi ya kushushwa kwa kimyakimya, kutoungwa mkono dhidi ya kushindwa (somo la 3.20) | Imejaribiwa: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), majaribio 25 yakiwemo ukaguzi wa ushahidi wa mbali wenye tarehe | Imejaribiwa: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` hali, zikiwemo hitilafu ya ruhusa ambayo haisababishi kushushwa kwa toleo kamwe na hali isiyo sahihi `structuredContent` | Imejaribiwa: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, ukaguzi 7; SDK hurudi nyuma baada ya hitilafu ya uchunguzi wa stdio `-32010` kwa hiyo kifuniko cha maabara kinakataa hilo | Imejaribiwa: [`solution/java`](solution/java/README.md), majaribio 19 ya JUnit kwenye API ya kisasa ya SDK 2.2.0; hakuna kurudi nyuma kiotomatiki, kwa hiyo kushusha toleo kunahitaji chaguo la wazi na mteja mkali hutoa hitilafu wazi | Imejaribiwa: [`solution/rust`](solution/rust/README.md), 13 `cargo test` hali; `Discover` inakataa `-32010`, `Auto` hurudi nyuma | Marejeo pekee |
| Ulinganifu wa kiwango cha juu, `0.2.0-alpha.12` katika `c37eec8` | Imejaribiwa: hali 32 zinazohitajika kwa mteja wa SDK na vidhibiti hasi kwa majukumu yote mawili katika [`conformance.yml`](../../../../.github/workflows/conformance.yml). Kifaa cha majaribio cha marejeo kinatimiza hali 37/hali 37 zinazohitajika kwa seva bila msingi wa awali; hili haliidhinishi seva ya kawaida ya kikapu, ambayo bado ina ukaguzi 29 uliopewa lebo ya `not implemented in lesson scope`. [Kifaa kimoja cha majaribio cha mteja hutumia kiigaji cha zamani kwa uwazi](../../.github/conformance/README.md#sdk-client-and-negative-client) | Haijajengwa: lugha moja ya kawaida kwa makusudi | Haijajengwa: lugha moja ya kawaida kwa makusudi | Haijajengwa: lugha moja ya kawaida kwa makusudi | Haijajengwa: lugha moja ya kawaida kwa makusudi | Marejeo pekee |

## Miundo ya mwingiliano

| Tabia | Python | TypeScript | C# | Java | Rust | Go (marejeo) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, kitambulishi kipya cha ombi, hali iliyofungwa isiyo wazi (M7) | Imejaribiwa: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Imejaribiwa: `npm test` inaendesha `18 test_protocol.py` | Imejaribiwa: `18 test_protocol.py` dhidi ya `solution/dotnet` | Haijajengwa: sampuli ya Java 3.18 ni mteja wa hali ya URL pekee | Haijajengwa: hakuna sampuli ya Rust 3.18; [kadi ya Rust](cards/rust.md) inaorodhesha aina za majibu zinazotambua MRTR | Marejeo pekee |
| Haijulikani `resultType` imekataliwa; kutokuwepo humaanisha kuwa imekamilika kwa walingani wa awali pekee (M8) | Imejaribiwa: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Haijajengwa | Haijajengwa | Imejaribiwa: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) huandika upya moja `resultType` | Haijajengwa | Marejeo pekee |
| Uchochezi wa hali ya URL: lengwa halisi, ridhaa, hakuna uchukuaji wa mapema, jaribu tena ili kupata matokeo (m11) | Imejaribiwa: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Haijajengwa | Haijajengwa | Imejaribiwa (ulinganifu wa mteja): `UrlClientTest` na `parity_check.py` | Haijajengwa | Marejeo pekee |
| `subscriptions/listen`: uthibitisho, kichujio, kusikiliza tena, hakuna uchezaji upya; maendeleo kwenye mtiririko wa simu (M4, M9) | Imejaribiwa: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Haijajengwa: maelekezo yanahitaji TS au Python | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| Akiba ya faragha katika miktadha ya uidhinishaji; `listChanged` hubatilisha mara moja (m5) | Imejaribiwa: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Imejaribiwa: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |

## Viendelezi

| Tabia | Python | TypeScript | C# | Java | Rust | Go (marejeo) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Imara) ikiwa na mbadala wa maandishi | Haijajengwa | Imejaribiwa: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| Tasks (Beta): hiari, kura, `tasks/update`, ghairi, kufunga kwa mpigaji, kuanzisha upya (M6) | Imejaribiwa: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Haijajengwa | Imejaribiwa: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) kwa `ModelContextProtocol.Extensions.Tasks` | Haijaungwa mkono kama ilivyotarajiwa: API ya kisasa ya Java SDK 2.2.0 haina usaidizi wa Tasks | Haijajengwa | Marejeo pekee |
| Majadiliano ya kiendelezi, kikiwa na kiendelezi na bila (m1) | Imejaribiwa: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Haijajengwa | Imejaribiwa: `SelfTest.cs` | Haijaungwa mkono kama ilivyotarajiwa: hakuna jaribio la kiendelezi cha Java | Haijajengwa | Marejeo pekee |
| Matukio (Beta) hiari | Imejaribiwa: `test_events.py` | Haijajengwa | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| Uidhinishaji Unaosimamiwa na Biashara na vitambulisho vya mteja (Imara) | Imejaribiwa: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Imejaribiwa: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), mkataba mkuu pekee | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |

## Usafirishaji, lango na uidhinishaji

| Tabia | Python | TypeScript | C# | Java | Rust | Go (marejeo) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` linganisha mwili; `400` pamoja na `-32020` (m4) | Imejaribiwa: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Imejaribiwa: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| Vichwa vilivyokadiriwa haviidhinishi kamwe; kunyimwa kwa wigo na uthibitishaji wa ziada | Imejaribiwa: `test_gateway.py` | Imejaribiwa: `gateway.test.ts` | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| Muktadha wa ufuatiliaji wa W3C kupitia hatua zote (m2) | Imejaribiwa: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Imejaribiwa: `gateway.test.ts` | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| RFC 9207 `iss` kagua kabla ya ombi la tokeni (m7) | Imejaribiwa: `test_gateway.py` majaribio ya uthibitishaji wa ziada; `test_enterprise_auth.py` | Imejaribiwa: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |
| CIMD kwanza, DCR kama mbadala wa uoanifu (D4, m8) | Imejaribiwa: `test_enterprise_auth.py` majaribio ya usajili | Imejaribiwa: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Haijajengwa | Haijajengwa | Haijajengwa | Marejeo pekee |

## Uchunguzi wa mbali

Mnamo **2026-12-05 saa 01:47 UTC**, Python `mcp==2.3.0` ilichunguza kituo cha umma cha Microsoft
Learn. Rekodi za [kunasa zenye tarehe na uigaji](remote-observations/README.md)
hutofautisha uchunguzi wa kisasa ulioshindwa na muunganisho wa zamani uliochaguliwa wazi.

| Tabia ya mbali | Ushahidi na hali |
| --- | --- |
| Julai `server/discover` | Haikuungwa mkono kama ilivyoonekana: HTTP 200 ilikuwa na `-32601`. Mteja mkali ulikataa kushusha toleo; usaidizi wa Julai haukuthibitishwa. |
| Uanzishaji wa zamani na uorodheshaji wa katalogi | Iliangaliwa: muunganisho tofauti ulijadiliana kuhusu **2025-06-18** na kuorodhesha zana tatu za umma. Hakuna zana iliyoitwa. |
| Uidhinishaji, usajili wa masasisho, viendelezi na utekelezaji wa zana | HAIJATHIBITISHWA: metadata pekee; uwezo uliotangazwa haukujaribiwa. |
| Vituo vya Foundry Toolbox vilivyopangishwa | HAIJATHIBITISHWA: hakuna kituo cha mradi wala vitambulisho vilivyotumika. [3.16](../16-foundry-toolbox/README.md) na [kifaa cha Foundry Toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) vina masharti yao; wateja wake hutumia vifaa vya ndani vya majaribio katika CI. |
| Inspector, VS Code na mazingira mengine ya mwingiliano | HAIJATHIBITISHWA na uchunguzi huu: unatumia mteja wa Python SDK, si mazingira hayo. |

Ya ndani `RemoteObservationTests` hukagua rekodi hizi za kunasa bila kuwasiliana
Microsoft Learn, ikijumuisha dai hasi ambalo halithibitishi uungwaji mkono wa Julai
wa matoleo. Kiingilio kinachopangishwa kinaweza kubadilika bila kutegemea SDK yake au picha hizi
; usigeuze uchunguzi kuwa hakikisho la itifaki.

## Jinsi ya kusasisha ukurasa huu

1. Ongeza au badilisha kisanduku tu kwa kutumia jaribio ambalo CI ya sampuli huendesha, au kwa sababu iliyotajwa kuwa
   UNVERIFIED.
2. Rekodi tarehe na matoleo ya SDK uliyokagua.
3. Ikiwa SDK itaongeza kipengele ambacho kilikuwa **Kinachotarajiwa kutoungwa mkono**, badilisha kisanduku
   tu baada ya jaribio kufaulu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->