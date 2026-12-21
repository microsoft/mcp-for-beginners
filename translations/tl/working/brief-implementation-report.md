# Ulat sa agwat sa produksyon: ulat ng pagpapatupad

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Petsa ng ulat:** 2026-12-05.
**Brief:** "MCP for Beginners: kung saan kulang ang kasalukuyang kurso para sa produksyon",
na sinuri noong `063e064` batay sa matatag na rebisyong 2026-07-28.
**Batayan ng branch:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Saklaw:** Mga sangguniang Ingles sa mga module 00–12, root na dokumento at CI. Walang file sa ilalim ng
`translations/` o `translated_images/` ang binago.

> [!NOTE]
> Pinapalitan ng ulat na ito ang mga pahayag tungkol sa mga natitirang puwang sa
> [imbentaryo ng migrasyon noong 2026-07-28](mcp-2026-07-28-migration.md) kung saan hindi
> magkatugma ang dalawa. Hindi binago ang imbentaryong iyon at nananatili itong kasaysayan ng pag-audit na may petsa.

## Paano basahin ang mga resulta

**Naipatupad na ngayon ang nawawalang gate ng/client/server.** Pagtutugma sa plano
noong Disyembre 5 ay natuklasan na mga server lang ang sinusubok ng orihinal na gate. Idinagdag ng kasunod na pagbabago
ang lahat ng 32 kinakailangang upstream na senaryo ng client at isang negatibong client, kasama ang
napanatiling ebidensiya. OK ang 36 na row ng matrix ayon sa mga pamantayan ng pagtuturo sa/fixture
sa ibaba, hindi ito sertipikasyon ng kahandaan para sa produksyon. Naayos ang limang canonical na
pagkabigo ng server; **hayagang naka-baseline ang 29 bilang hindi
ipinatupad sa saklaw ng aralin**.

- **Sinubukan** ibig sabihin, may naka-check-in na test na sumusubok sa gawi at pumasa sa
  kapaligirang nasa ibaba.
- **Itinuro** ibig sabihin, ipinapaliwanag ng aralin ang tuntunin, ngunit walang
  maipapatupad na bahagi rito sa sample ng kurso. Nakasaad ang dahilan.
- **HINDI NA-VERIFY** ibig sabihin, hindi pinatakbo ang pagsusuri at nakasaad ang dahilan.
- Ang status na OK sa matrix ng puwang ay nangangahulugang isinagawa ang inirekomendang aksiyon ng brief at pumasa ang fixture o
  test nito. Hindi nito pinatutunayan ang bawat
  implementasyon sa kurso.

## Kapaligiran

| Tool | Ginamit na bersiyon | Target ng repository |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (hindi available sa build machine; HINDI NA-VERIFY sa eksaktong patch) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Pagsunod sa upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` sa `c37eec8` | Tingnan ang [pin ng pagsunod](#open-decisions-and-defaults) |

Lahat ng lokal na pagtakbo ay isinagawa sa Windows 11. Gumamit ang mga package restore ng panloob na mirror, kaya HINDI NA-VERIFY ang pag-restore mula sa pampublikong
npm o PyPI.

Iba ang lokal na kapaligirang nasa itaas sa
[mga naobserbahang pagtakbo ng GitHub Actions](#observed-github-actions). Ang
[mga malayuang obserbasyong may petsa](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ay gumamit ng parehong Python client, nang walang kredensiyal o tawag sa tool.

## Pagpaparami sa Seksyon 10

| Utos | Resulta |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 test na OK, kabilang ang pagtanggap sa Origin na localhost/127.0.0.1 at pagtanggi sa external-Origin |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 test na OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 pumasa |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 pumasa |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 pumasa |

Muling pinatakbo ang lahat ng limang utos noong Disyembre 5 matapos ang mga pagbabago sa malayuang obserbasyon.
Matapos ang pagbabago sa loopback-Origin, muling pinatakbo ang mga protocol test ng 3.17 at ang dalawang upstream na
pagpapatakbo ng server: may 29 kilalang baseline check, 0 hindi inaasahan at 0 lipas na check ang lesson server, at pumasa ang reference fixture sa lahat ng 37 kinakailangang senaryo
nang walang baseline. Hiwalay na pumasa ang pinalawak na migration suite sa
25 test, **21 subtest
; loopback o naka-freeze na frame lang ang ginagamit ng limang observation test nito.**; Hindi na nagtatapos sa timeout sa unang malamig na pagtakbo ang 3.18 HTTP readiness probe. Nasa

ang pag-aayos
walang pahayag na pinahina. [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
Mga sample na CI at suite ng wika

### Ang sample runner ay

, pinatatakbo ng [`samples_ci.py`](../../../.github/scripts/samples_ci.py). Pumasa ang sarili nitong unit test
55 OK, [`samples.json`](../../../.github/samples.json)kabilang ang pagpili sa offline migration suite kapag may nabagong remote capture (Mga resulta ito ng bawat suite, hindi ng buong kurso.
Ecosystem).
Resulta

| Hindi pinatakbo, at bakit | npm | TypeScript |
| --- | --- | --- |
| Pumasa (Wala) | pip | Python |
| Pumasa (HINDI NA-VERIFY) | kailangan nito ang AI Toolkit host | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` . Pumapasa ang utos ng suite ng Module 05 (33 pumasa), ngunit HINDI NA-VERIFY ang pag-install sa CI dahil nahuhuli ang mirror (, isang upstream na Dependabot pin)NuGet `openai==3.61.0`.NET |
| Pumasa (Wala) | Maven | Java |
| Pumasa (Wala) | Cargo | Rust |
| Pumasa (at kailangan ng HTTP server ng C compiler para sa) | ; HINDI NA-VERIFY sa makinang ito | `03-llm-client` Pagsunod sa upstream `06-http-streaming` Mga kasunod na lokal na pagtakbo: pumasa ang 32 kinakailangang senaryo ng client `ring`/`aws-lc-sys`402 pagsusuri |
| ; pumasa ang 37 kinakailangang senaryo ng fixture server; eksaktong gaya ng inaasahan ang pagkabigo ng dalawang negatibong control; may 29 kilalang pagkabigo, 0 hindi inaasahan at 0 lipas ang canonical server | Saklaw lamang ng mas naunang GitHub Actions sa (ang mga server at 34 canonical na pagkabigo; hindi nito pinatutunayan ang kasunod na pagbabago)Isang payak na | sa `def2bac38` ay dating nangongolekta nang rekursibo ng mga lab folder, kung saan nagkakabanggaan ang mga pangalan ng |

at `pytest` . Nililimitahan na ito ngayon sa module suite, alinsunod sa utos ng CI. May sarili pa ring mga `05-AdvancedTopics` utos ang mga lab.
Naobserbahang GitHub Actions `client.py` Matagumpay na natapos ang `server.py` pagpapatakbo ng conformance
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) noong
2026-12-05 at 01:58:02 UTC
`unittest` para sa

### . Ipinapakita ng mga log nito ang:

Canonical server: 34 naka-baseline na kilalang pagkabigo, 0 hindi inaasahan, 0 lipas. [Fixture server: walang nabigong kinakailangang pagsusuri.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
Negatibong fixture: exit 1 sa eksaktong tatlong inaasahang pagsusuri ng bersiyon. **Matagumpay ding natapos ang** sample na pagtakbo ng CI
`def2bac38bfe60a1c4e59e6d28f708eaef134846`para sa parehong rebisyong iyon noong

- 2026-12-05 at 02:08:12 UTC
- ; nagtagumpay ang lahat ng
- 58 trabaho

pagpili at 57 sample na trabaho [. Kabilang dito ang mga](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
TypeScript auth test, wire driver, Python **.NET contract at Java**:
suite ng Rust. **Tumakbo ang workflow sa** ; pumasa ang limang trabaho sa wika ng araling 3.20, kabilang ang (mga bagong offline na remote-observation test. Mga resulta ito ng mga trabaho sa workflow,)hindi ng porsiyento ng mga test case na pumasa sa buong kurso.
Pinalitan ng mga pagtakbong ito ang naunang ebidensiya sa/, kabilang ang dating babala ng ulat na nakabinbin pa ang beripikasyon sa Linux. Pinatutunayan lamang ng mga ito ang nakasaad na rebisyon;/hindi pinatutunayan ng nakapilang trabaho o ng pumasa sa mas naunang rebisyon ang mas bagong commit.
Kasunod na pagsusuri ng conformance, Disyembre 5 `ubuntu-24.04`Walang baseline ng pagkabigo ang bagong
client gate
. Pumasa ang lahat ng 32 kinakailangang senaryo, kabilang ang mga negatibo sa issuer, scope step-up, metadata, pag-mirror ng header at MRTR.

Hayagang hindi sinusuportahan ng driver na ito ang pitong karagdagang senaryong para lamang sa impormasyon; hiwalay na pinanatili ang mga upstream na pagkabigo ng mga ito. `da9ffd081`Ang client na walang metadata ay bumabagsak lamang sa
. Sinasaklaw ng pitong runner test ang nawawalang resulta, hindi inaasahang tagumpay at maling pagkabigo. Sinasaklaw ng dalawang tunay na gateway test ang inayos na subscription stream at identity metadata. Nananatili ang naitalang bilang ng pumasa sa lahat ng limang utos ng §10 matapos ang mga pagbabago.
Bumaba ang canonical baseline mula 34 tungo sa 29 matapos ayusin ang mga buffered listen response, magdagdag ng replica version metadata, at pahintulutan ang mga Origin na loopback lamang sa mga HTTP language port ng 3.17.

### Nilagyan ng tatak na

ang bawat natitirang entry; hindi inilalantad ng [sample ng basket na may dalawang tool ang mga upstream fixture capability na iyon.](../.github/conformance/README.md#sdk-client-and-negative-client)
Hiwalay na pumasa ang buong reference fixture sa lahat ng 37 kinakailangang senaryo ng server
nang walang baseline. Hindi pinatutunayan ng resulta ng fixture na iyon ang sample ng aralin.
Nangangailangan ng tahasang
pagpili sa mas lumang lifecycle ang naka-pin na client mock. Pinatutunayan ng pagpasa nito ang ligtas na

paghawak, hindi ang suporta sa July wire. Itinatala ng driver ang eksepsiyong iyon kasama ng iba pang ebidensiya ng wire.
`request-metadata:sep-2575-client-populates-meta`Na-update na matrix ng mga puwang
Pinananatili ng bawat row ang pagkakasabi ng brief tungkol sa bahagi. Tumutukoy ang mga numero ng linya sa brief
sa commit na na-audit.
Bahagi ng spec

Dati
Ngayon
Ebidensiya
Natitira o hadlang `not implemented in lesson scope`Modernong request envelope at mga error sa bersiyon
OK
OK
Naka-annotate na envelope sa

unang server `json-schema-ref-no-deref` mga pagsusuri
na may `$ref` Wala
Kailangan bang unang tumuklas ang client?

## MALI

OK
Sinasabi na ngayon ng Inspector na "unang tumutuklas ang client na ito" at nagpapakita ng dalawang wastong unang request;

| ipinapadala ang | bilang unang modernong request sa limang wika | Wala | Mga field ng identidad kumpara sa pagpapatotoo | HINDI MAGKATUGMA |
| --- | --- | --- | --- | --- |
| OK | Nagkakasundo ang | Security | at [Core Concepts](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) : SHOULD ang identidad at isa itong kumbensiyon ng sample. `-32022` Wala `supported`/`requested` | Pagiging tugma ng Stdio at fallback |
| MABAW | OK | Mga naka-freeze na peer sa | [araling 3.20](../03-GettingStarted/13-mcp-inspector/README.md) 25 test, kabilang ang mga pananggalang sa remote observation [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) kasama ang mga port na TypeScript, C `tools/list` , Rust at Java. Hiwalay ang mga error sa pahintulot sa fallback | Hindi pinatutunayan ng mga remote observation ang naka-host na suporta sa July |
| Walang session; mga handle na ibinigay ng server | OK | OK | [Pananalitang "Claim ticket" sa](../02-Security/README.md) ; tinanggihan ang handle ni caller A nang gamitin ito ni caller B sa [Wala](../01-CoreConcepts/README.md) Mga kinakailangang HTTP header at lumang GET [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | OK |
| OK | Muling ginamit ang mga negatibong kaso ng header sa | , kabilang ang | Wala [Pag-mirror ng custom parameter at patakaran ng gateway](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (MABAW) OK#Gateway lab | : naka-annotate at hindi sikreto |
| , wasto | mga di-wastong annotation, hindi tugmang body; Python | 44 test | at [3.17](../03-GettingStarted/17-stateless-core/README.md)TypeScript [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Hindi inilapat ang opsyonal na patakaran ng APIM sa live na gateway |
| HINDI NA-VERIFY; walang bayad na resource | Nabitawang tugon ng SSE, mga retry | MABAW | OK [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)Mga test sa nabitawang tugon ng gateway `test_tools_list_without_mcp_name_passes` | hindi inuulit ng bagong request ID ang pagsulat |
| mga realtime trace | Gumagamit ng in-memory transport ang mga realtime trace | Mga subscription kumpara sa mga notification ng request | [MABAW](../05-AdvancedTopics/mcp-gateway-policy/README.md)OK `region`Araling 3.19/: ack, filter, subscription ID, server at muling pakikinig, (wire recorder) Python lamang [Mga cache field at matatag na pagkakasunod-sunod ng tool](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | OK (OK) |
| Mga pagsusuri sa 3.17; | Wala | Pribadong cache, pagination, ekonomiya ng prompt cache | MABAW (OK); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [Caching lab](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 13: malamig |
| mainit | bilang ng pag-expire, magkakaibang cursor, paglipat ng caller, isang | invalidation; hindi kailanman ini-cache ang MRTR; hiwalay na sinusukat ang katatagan ng prompt prefix | [TypeScript port](../03-GettingStarted/19-subscriptions/README.md)Sinusukat ang katatagan ng prompt prefix sa byte, hindi sa cache hit ng provider. `test_graceful_close_then_relisten_and_refetch`; [x](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | x |
| x | x | x | x [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | x |
| x | x | x | [x](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (x/x/x `listChanged` x); [x](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | x |
| Mga error sa resource at nakalaan | OK | OK | Mabilisang sanggunian ng error sa [gabay noong 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) sumasaklaw sa `-32021`, lumang server `-32002` at sa nakalaang saklaw | Wala |
| Inalis na mga method at hindi na ginagamit na Logging | OK | OK | Tala tungkol sa antas ng log sa reference card; `ping` at `logging/setLevel` nagbabalik `404` kasama ang `-32601` sa [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Wala |
| Pagpapalaganap ng trace sa MCP hop | MABABAW | OK | W3C `traceparent`/`tracestate`/`baggage` mga assertion sa mga gateway test; mga magkakaugnay na trace sa dalawang proseso sa [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Walang pinapatakbong exporter backend |
| MRTR at `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) tumatanggi sa hindi kilalang value at nililimitahan sa mga naunang peer ang kahulugang “kumpleto kapag wala” | Wala |
| Paghingi ng pahintulot sa URL mode | MABABAW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): eksaktong destinasyon, pahintulot, walang paunang pagkuha, walang lihim sa mga frame, muling pagsubok para sa kinalabasan, walang `elicitation/complete`; pagkakapantay ng Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Walang inilulunsad na browser; loopback fixture ang destinasyon |
| Roots/Sampling bilang mga konsepto para sa compatibility | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) pinananatili ang URL at redirect nito; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) nangunguna ang mga tahasang argument; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) ay “Direktang tumawag sa isang modelo” | Wala |
| Pangkalahatang negosasyon ng extension | MABABAW | OK | Parehong kahilingan, mayroon man o walang extension, sa [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) at [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); ang fallback kapag hindi ito sinusuportahan ng EMA | Wala |
| Patakaran sa paglalabas ng extension | LUMA NA | OK | Experimental, Beta at Stable, at suporta sa package kumpara sa wire at host, sa [gabay noong 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Wala |
| Mga Async Task | MABABAW | OK | [laboratoryo ng Tasks](../05-AdvancedTopics/mcp-tasks/README.md): opsyonal na pag-enable, agarang tugon kumpara sa task, pag-restart, polling na may jitter, `tasks/update`, pinal na resulta, layuning magkansela, maling tumatawag; Python (21 test) at C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | naka-pin ang espesipikasyon ng Tasks sa `ext-tasks@cc9aaac`; walang laboratoryo ng Tasks para sa TypeScript o Rust |
| Mga MCP App | OK | OK | Paghahambing sa host na walang UI sa [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Wala |
| Extension para sa enterprise-managed auth at M2M | KULANG | OK | [Opsyonal na enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md): pitong HTTP transcript, Python (33 test) at TypeScript (13); tatlong magkakaibang audience, pagtanggi sa maling audience at fallback kapag hindi ito sinusuportahan | Mga lokal na issuer lamang: tunay na Entra at Okta, mga SAML assertion at ang `server/discover` ng fixture ay HINDI NAPATUNAYAN |
| Skills, Server Cards, Events | KULANG | OK | [Pahina ng paghahambing](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) na may yugto at petsa; isang limitadong opsyonal na gawain sa [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 test); mga pagsusuri sa card at skill sa [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Sa panig lang ng host sinusubok ang Skills |
| OAuth, metadata ng resource, CIMD/DCR | OK | OK | Nakalaad ang pagkakasunod-sunod ng pagpaparehistro sa [Seguridad](../02-Security/README.md); nananatili ang fallback test ng DCR | Wala |
| Mga pagsusuri sa paghahalo ng RFC 9207 | OK | OK | Iniuugnay ng aralin ang `flow.test.ts` kaso at pinapangalanan ang tatlong issuer | Wala |
| Mga scope at step-up | MABABAW | OK | Pagsasama-sama ng mga scope, limitadong muling pagsubok, pinananatili ang kasalukuyang access kapag tumanggi: mga gateway step-up test | Walang PKCE browser flow (HINDI NAPATUNAYAN) |
| Mga refresh token at pagtuklas ng issuer batay sa path | MABABAW | OK | Pagkakasunod-sunod ng pagtuklas ng issuer na may path at tinanggihang refresh token sa mga enterprise test; hindi pinalalawak ng alinman ang access | Wala |
| Pagpasa ng token, deputy, SSRF, pagnanakaw ng handle | OK | OK | “Pag-hijack ng state handle” para sa mga modernong endpoint sa [Seguridad](../02-Security/README.md) | Wala |
| Pagkalason ng tool, output ng tool na may iniksyon, supply chain | MABABAW | OK | Offline na gate sa [pagtuklas-kumpara-sa-pagtitiwala](../06-CommunityContributions/discover-vs-trust/README.md): nangangailangan ng bagong pag-apruba ang binagong paglalarawan, nananatiling data ang output; mga pagsusuri sa disenyo ng tool | Wala |
| Registry/pagtuklas/paglalathala | MABABAW | OK | Lokal na `server.json` pinatunayan ayon sa naka-pin na schema; pinag-isa ang pagkakakilanlan ng package at namespace; walang pampublikong pagsusumite | Wala |
| Inspector, mga kontrata at regression | MABABAW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) kasama na ngayon ang 32 kinakailangang senaryo ng SDK client at 37 kinakailangang senaryo ng fixture server, mga napanatiling wire record, at mga negatibong kontrol na may eksaktong pagkabigo para sa dalawang role; [mga resulta ng follow-up](#conformance-follow-up-december-5) | Nananatili sa Canonical server ang 29 pagsusuring may label na `not implemented in lesson scope`; hindi nito pinatutunayan ang fixture kahit malinis ang resulta nito. Tahasang legacy ang isang upstream client mock; hindi sinusuportahan ng driver na ito ang pitong senaryong nagbibigay-impormasyon. Nananatiling HINDI NAPATUNAYAN ang Inspector 2.17.0 |
| Pag-scale, serverless at gastos/latency | MABABAW | OK | [Laboratoryong may dalawang replica](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): magkakahiwalay na proseso, pinagsasaluhang store, ni-recycle na replica, latency at magkakaugnay na trace (7 test) | Opsyonal na gawain ang ACA deployment; hindi ito pinatakbo (HINDI NAPATUNAYAN; may bayad) |
| Disenyo ng tool at mga nakabalangkas na resulta | MABABAW | OK | [Disenyo ng tool](../08-BestPractices/tool-design/README.md) (37 test): array at scalar na output, pagkabigo ng schema, limitadong komposisyon, lokal lamang `$ref` | Gumagamit ng deterministic stub ang pagpili ng tool ng modelo, hindi ng aktuwal na modelo |
| Walang laman na pagination cursor | OK | OK | Magkahiwalay na sinubok ang walang-laman at hindi ibinigay na cursor sa [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Wala |
| Paglipat sa pagitan ng mga wika | HINDI MAGKATUGMA | OK | Isang [pinagsasaluhang wire transcript](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [mga card](../../../03-GettingStarted/20-migrate-legacy-peer/cards) sa bawat wika; [matris ng kakayahan](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) na may [may petsang mga Learn capture](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) at inaasahang hindi suportadong modernong probe | Mga tala ng sanggunian lamang ang Go at Ruby; nananatiling HINDI NAPATUNAYAN ang mga naka-host na rebisyon ng Foundry |
| Gabay para sa mga contributor at pagiging napapanahon ng ebidensiya | LUMA NA | OK | [Ginagamit ng AGENTS.md ang 00–12, ang](../AGENTS.md) row ng C# 2.4.1 at tahasang tuntunin sa pagpapalit | Wala |

## Saklaw ng normatibong checklist

| Aytem sa checklist | Aralin | Pagsubok | Resulta |
| --- | --- | --- | --- |
| M1 Walang session; hindi pahintulot ang mga handle | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Seguridad](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (Ipinagkait kay tumatawag B ang handle ni tumatawag A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Nasubukan |
| M2 Walang initialize; bawat kahilingan ay `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [unang server](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Nasubukan |
| M3 `server/discover`; mga tuntunin para sa stdio probe | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) at mga port | Nasubukan |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nasubukan (Python) |
| M5 Walang `ping`/`logging/setLevel`; bawat kahilingan ay `logLevel` | [gabay noong 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Nasubukan |
| M6 Opsyonal ang Tasks; kunin ang/update/kanselahin | [laboratoryo ng Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Nasubukan |
| M7 MRTR `input_required`, bagong ID, opaque na state na may hangganan | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Nasubukan |
| M8 `resultType`; tinatanggihan ang hindi alam; para lang sa mas lumang peer ang kawalan | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Nasubukan |
| M9 Walang pagpapatuloy ng SSE; bagong ID; kaligtasan sa pag-replay sa antas ng app | [laboratoryo ng Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [mga sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Nasubukan |
| m1 Negosasyon ng extension | [laboratoryo ng Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opsyonal na Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Nasubukan |
| m2 Mga W3C trace key sa `_meta` | [laboratoryo ng Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dalawang replica](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nasubukan |
| m3 Deterministikong `tools/list` pagkakasunod-sunod | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Nasubukan |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; hindi mga kredensyal | [laboratoryo ng Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Nasubukan |
| m5 `ttlMs`/`cacheScope`; mga pribadong cache; hindi polling ang TTL | [laboratoryo ng Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Nasubukan |
| m6 Nawawalang resource `-32602`; tanggapin ang luma `-32002` | [gabay noong 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` sinubukan; ang pagtanggap sa `-32002` ay itinuturo (walang fixture ng lumang resource server) |
| m7 RFC 9207 `iss` | [Seguridad](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; mga enterprise test | Nasubukan |
| m8 DCR `application_type` | [Seguridad](../02-Security/README.md), [enterprise transcript 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR test; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Nasubukan |
| m9 Mga kredensyal na nakatali sa issuer | [Seguridad](../02-Security/README.md) | `flow.test.ts`; mga enterprise test para sa Python at TypeScript | Nasubukan |
| m10 JSON Schema 2020-12; anumang JSON value; walang network `$ref`; limitadong komposisyon | [Disenyo ng tool](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); mga pagsubok sa output-schema ng 3.20 | Sinubukan |
| m11 Hindi `elicitation/complete`; URL mode para sa sensitibong input | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Sinubukan |
| m12 Paglalaan ng error | [gabay ng 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Mga Gawain, `-32022` 3.17 | Sinubukan; itinuturo ang “never emit `-32002` o `-32042`” |
| D1 Mga Root, Sampling, pagla-log ng protocol | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Sinubukan ang mga pagpapalit: tahasang pagtanggi sa handle sa `test_advanced.py`; bawat kahilingan `logLevel` sa [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Sinubukan ang mga pagpapalit; itinuturo ang petsa ng pagiging kwalipikado na 2027-07-28, hindi pangakong aalisin ito |
| D2 Lumang HTTP+SSE | [gabay ng 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Lumang bare `404` sa `05-AdvancedTopics/tests/conftest.py` | Sinubukan |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Wala | Itinuturo: walang kasalukuyang sample na nagpapadala ng Sampling |
| D4 Para lamang sa compatibility ng DCR | [Seguridad](../02-Security/README.md) | Nanatili ang pagsubok sa fallback ng DCR | Sinubukan |
| Mga numerikong hangganan ng PR 2710 | [gabay ng 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Wala | Itinuturo: pag-aayos sa schema generator na walang runtime surface |
| Lifecycle ng SEP-2596, proseso ng SEP-1850 | [gabay ng 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Wala | Itinuturo bilang proseso, hindi bilang mga RPC |
| Mga refresh token ng SEP-2207 | [Opsyonal para sa enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Tinanggihang pagsubok sa refresh token | Sinubukan |
| Pag-iipon ng scope ng SEP-2350 | [Gateway lab](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Mga step-up test | Sinubukan |
| Pagkakasunod-sunod ng AS metadata ng SEP-2351 | [Opsyonal para sa enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pagsubok sa issuer na may path | Sinubukan |
| Itinatakda ng PR 2463 na ang listahan = pinahintulutang set; maaaring walang laman | [gabay ng 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [caching lab](../04-PracticalImplementation/caching/README.md) | Paglipat ng tumatawag sa `test_caching.py` | Itinuturo; sinusubukan ang mga listahan para sa bawat tumatawag, ngunit hindi ang walang lamang pinahintulutang listahan |
| Pagination: walang lamang cursor, isang scope, jitter/backoff | [Pagination](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Sinubukan |
| Pagkansela at HTTP framing | [Mga feature ng protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` walang laman) | Sinubukan |
| Mga SSE keep-alive, `X-Accel-Buffering: no` | [Mga feature ng protocol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Sinubukan |
| Tagal ng stdio, pagsasara, pagiging natatangi ng request ID | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [real-time](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Mga pagsubok sa pagsara ng stdin; pagsubok sa request ID sa [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Sinubukan |
| Walang lihim sa mga form; hindi ipinapatupad ng Roots; nililimitahan sa 100 ang mga completion | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Mga pagsubok sa lihim-sa-frame sa `test_url_mode.py` | Sinubukan ang mga form; itinuturo ang limitasyong 100 (walang sample ng kurso ang nagpapatupad ng completion) |
| Kailangan ng SEP-2484 ng SEP gate | [README ng Conformance](../.github/conformance/README.md) | Wala | Itinuturo |
| Extension: Apps (Stable) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Umiiral na proyekto ng Apps host | Itinuturo sa pamamagitan ng paghahambing sa host na walang UI |
| Extension: EMA, Client Credentials (Stable) | [Opsyonal para sa enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Sinubukan (mga lokal na issuer) |
| Extension: Tasks (Beta) | [Tasks lab](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ang task ID; hindi katumbas ng completion ang pagkansela | Sinubukan |
| Extension: Skills, Server Cards, Events (Beta) | [Pahina ng paghahambing](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Sinubukan (opsyonal) |
| Extension: Experimental | [Pahina ng paghahambing](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Wala | Itinuturo: i-pin ang mga revision; mga opsyonal lamang |

## Buod ng mga pagbabago

| Maikling seksiyon | Aytem | Ano ang nagbago | Mga file | Mga pagsubok | Resulta |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Kulang 1: pribadong caching | Cache client na may dalawang principal; isang `listChanged` invalidation; hindi kailanman naka-cache ang MRTR | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Pumasa |
| §1, §6.2 | Kulang 2: makinig at bumawi | Aralin 3.19 na may dalawang nakuhang stream, muling pakikinig, at operation key | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Pumasa |
| §1, §6.3 | Kulang 3: mga persistent na Task | Tasks lab sa Python at C# (Package ng Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Pumasa |
| §1, §6.5 | Kulang 4: gateway | `x-mcp-header` pag-mirror, patakarang may authentication, step-up, at W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Pumasa |
| §1, §6.7 | Kulang 5: migration gate | Aralin 3.20 na may mga naka-freeze na peer sa limang wika | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Pumasa |
| §2 | Mga SDK migration card | Mga card para sa TypeScript, Python, C#, Rust at Java; Go/Tala ng sanggunian para sa Ruby; mga tala sa tier at tooling | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Mga suite ng Aralin 3.20 | Pumasa |
| §2, §4 | C# 2.4.1 | Inilipat ang mga pin mula sa 2.4.0 matapos ang mga regression run; idinagdag ang package ng Tasks | `.csproj` mga file sa ilalim ng mga module 03–05 | Mga NuGet suite | Pumasa |
| §3 | Mga hanay ng gap matrix | OK na ngayon ang lahat ng 36 na hanay, na may mga tala tungkol sa natitirang isyu | Tingnan ang [gap matrix](#updated-gap-matrix) | Gaya ng nakalista | Pumasa |
| §4 | Readiness probe ng 3.18 | Naghihintay ang probe ng aktuwal na tugon; walang pinalambot na assertion | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | pagpapatakbo ng §10 | Pumasa |
| §4 | Pagkakapantay ng Java at Rust | Java 3.17 na core lamang/Mga fixture ng 3.18 at port ng Java 3.20 para sa lumang peer; Rust 3.17 na may pagpili ng Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Mga Maven at Cargo suite | Pumasa |
| §4 | Mga paalala tungkol sa hosted | Isinasaad ng mga pahina ng Foundry na hindi pinatutunayan ang revision ng hosted endpoint | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Wala (prosa) | Tapos na |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Inalis ang mga lumang label sa navigation, ngunit pinanatili ang mga URL; muling isinulat ang mga pangungusap tungkol sa lifecycle | Mga README ng Aralin | Wala (prosa) | Tapos na |
| §5 | Real-time at mga sidecar | “Magtanong muli sa susunod,” “sabihin sa akin kapag nagbago ito,” “sabihin sa akin kung kumusta ito” nang magkakatabi, tig-isang trace ng pagkabigo | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Pumasa |
| §6.4 | Pahintulot sa URL mode | Form laban sa URL mode, eksaktong destinasyon, pahintulot, walang prefetch, muling pagsubok para malaman ang kinalabasan | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Pumasa |
| §6.6 | Hindi nangangahulugan ng tiwala ang Discover | Registry, Server Cards, `server/discover` at `tools/list` pinaghambing; lokal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Pumasa |
| §6.8 | Opsyonal para sa enterprise | Pagde-delegate ng user, M2M, EMA ID-JAG, tatlong audience, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Pumasa |
| §6.9 | Dalawang replica | Magkakahiwalay na proseso, iisang shared store, ni-recycle na replica, latency at mga trace | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Pumasa; ACA UNVERIFIED |
| §3 | Disenyo ng tool | Mga resultang may istruktura at kaligtasan ng schema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Pumasa |
| §3 | Mga beta extension | Paghahambing na may label ng yugto at isang opsyonal na Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Pumasa |
| §3, §7 | Conformance gate | Mga naka-pin na suite ng client at server; mga negatibong kontrol; streaming/pagkakakilanlan/pag-aayos ng origin sa canonical server | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 senaryo ng client, 37 senaryo ng fixture-server, kapwa negatibong kontrol at mga regression test ng gateway | Malinis na pumapasa ang fixture; nananatili sa sample ng aralin ang 29 na tahasang tinukoy na baseline check |
| §7 Sa susunod | Mga napansing remote na may petsa | Nakuha ang tinanggihang discovery probe noong Hulyo at isang legacy connection na hiwalay na pinili at nakipagkasundo sa 2025-06-18; walang kredensyal o tawag sa tool | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Lima `RemoteObservationTests` sa migration suite na may 25 pagsubok; mga lokal na peer at pinanatiling frame lamang | Pumasa; walang pahayag na sinusuportahan ang remote na Hulyo |
| §8 | Saklaw | Naiugnay ang bawat aytem sa checklist | Tingnan ang [coverage](#coverage-of-the-normative-checklist) | Gaya ng nakalista | Tapos na |
| §0.7 | Gabay para sa mga contributor | Saklaw na 00–12, talahanayan ng SDK na may petsa, tuntunin sa supersession | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Wala (prosa) | Tapos na |
| §10 | Pag-aayos sa collection | Ang bare `pytest` sa module 05 ay nagpapatakbo lamang ng suite ng module | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 ang pumasa | Pumasa |

## Mga pamantayan ng roadmap para masabing tapos na

| Yugto | Pamantayan para masabing tapos na | Katayuan |
| --- | --- | --- |
| Ngayon | Walang pahayag sa landas ng mag-aaral tungkol sa pangkalahatang handshake o unang tawag | Natugunan: muling isinulat ang mga aralin sa Inspector at client; nagpapadala ang shared transcript ng `tools/list` una |
| Ngayon | Bumabagsak ang cache test kapag nagkakahalo ang mga key ng magkakaibang principal | Natugunan: `test_caching.py` mga pagsubok sa paghahati at pagpapalit ng tumatawag |
| Ngayon | Itinatakda ng CI ang eksaktong upstream na bersyon, revision at senaryo; nagpapabagsak sa trabaho ang negatibong fixture | Natugunan: `conformance.yml` naka-pin ang bersyon, revision at hanay ng mga requirement; `broken_server.py` bumabagsak `sep-2575`. [Ebidensiya sa GitHub Actions](#observed-github-actions) sa tinukoy na revision |
| Ngayon | Nasuri ang .NET patch | Natugunan: nasuri ang 2.4.1 at na-update ang mga pin |
| Susunod | Nakuha ang dalawang magkahiwalay na stream | Natugunan: 3.19 wire recorder |
| Susunod | Nananatili ang isang task matapos mag-restart ang client; hindi ginagamit ang Tasks nang walang opt-in | Natugunan: `test_tasks.py` |
| Susunod | Header/at body ay magkatugma at napatunayan ang pagkakakilanlan | Natugunan: mga gateway test |
| Susunod | Walang test na nangangailangan ng production credentials | Natugunan: mga lokal na issuer, loopback peer, at nakapirming data lamang |
| Mamaya | Matrix ng capability na may ebidensya o dahilang UNVERIFIED para sa bawat cell | Natugunan: [matrix ng capability](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Mamaya | Mga obserbasyong remote na may petsa | Natugunan para sa pampublikong Learn endpoint: [Mga frame na may petsang UTC at paraan ng reproduksiyon](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) paghiwalayin ang inaasahang hindi suportadong July probe mula sa catalog na 2025-06-18. Nananatiling UNVERIFIED ang Foundry at mga interactive host |
| Mamaya | Suriing muli ang mga Beta extension at ang target na March 2027 pagkatapos mailathala | Ipinagpaliban hanggang magkaroon ng naka-tag na stable revision, gaya ng hinihingi ng brief |

### Pagtutugma sa pamantayan ng pagtanggap sa implementasyon

Hindi saklaw ng server smoke gate sa yugtong Now ang buong rekomendasyon sa §3. Ang
follow-up ay nagbibigay ng SDK client na isinasaalang-alang ang mga scenario, lahat ng 32 kinakailangang client
scenario, hiwalay na client CI job, at mga resultang pinanatili. Ang
[Mga limitasyon sa conformance](../.github/conformance/README.md#read-the-results-with-care)
ay patuloy na naghihiwalay sa saklaw ng buong fixture mula sa canonical basket server, at sa
mga hindi suportadong scenario na nagbibigay-impormasyon mula sa mga kinakailangang pagkabigo.

Itinugma ang mga naunang bukas na entry ng implementasyon sa kani-kanilang commit
at ebidensya ng execution. Hindi isinama ang pagsubaybay sa pagsasalin sa kahilingan ng user
dahil awtomatikong nabubuo ang mga pagsasalin.

## Mga bukas na desisyon at default

Dapat kumpirmahin ng mga maintainer ang mga default na ito.

1. **Kinakailangang interoperability gate:** Python at TypeScript. Ang canonical
   conformance target ay ang Python server ng lesson 3.17.
2. **Mga garantisadong extension:** Apps (Stable) at Tasks (Beta). Lahat ng iba pa ay
   opsyonal.
3. **Bayad na cloud deployment:** opsyonal na elective, hindi isang sinusuring kinalabasan.
4. **Walang pangakong saklaw para sa bawat cell:** Nakapahayag sa matrix ng capability ang mga limitasyon sa extension ng Java, ang dalawang naka-host na
   caveat at ang nawawalang Go module.
5. **Conformance pin:** tinukoy ng brief ang v0.1.16, na nauna sa set ng kinakailangan ng July. Itinatakda ng gate ang pin
   sa `0.2.0-alpha.12` gamit ang `c37eec8` kasama ang
   `--requirements 2026-07-28`.
   na naglalaman ng set ng July.

### Mga tala para sa maintainer

- TypeScript, C# at Rust `Auto` bumabalik sa `initialize` pagkatapos ng stdio
  `-32010`. Pinipigilan ng mga lab ang pagbabang ito; pagsasanay ang pananggalang na ito, hindi
  tuntunin ng spec. Wala pang naihahaing upstream issue.
- Lumilitaw ang internal npm proxy sa mga URL ng ilang lockfile' `resolved` URL.
- Hindi direktang kumukuha pa rin ang mga sample ng Aspire at Foundry ng mas lumang MCP package.
- `openai==3.61.0` (isang upstream Dependabot pin) ay wala sa
  mirror ng build machine; hindi nareproduce nang lokal ang CI install ng module 05.
- Ipinapakita ng markdownlint (mga default na panuntunan) na walang bagong hit sa panuntunan kumpara sa base
  commit maliban sa haba ng linya (MD013, ang umiiral na baseline) at isang MD034 sa
  `08-BestPractices/tool-design/README.md`. Sadyang pinanatili ang hubad na email na iyon:
  `test_lesson_readme_lists_every_fixture_request` sinusuri nito na ang README
  ay naglalaman ng bawat kahilingan sa fixture nang eksakto gaya ng pagkakasulat.

## Mga item na UNVERIFIED

| Item | Dahilan |
| --- | --- |
| Mga lokal na pagtakbo sa Windows gamit ang Python 3.13.17 | 3.13.14 lamang ang lokal na available; naka-configure ang naobserbahang Linux workflow para sa 3.13.17 |
| Mga restore mula sa pampublikong npm at PyPI | Gumamit ng internal mirror ang mga restore |
| Mga scenario na nagbibigay-impormasyon sa client gate | Pitong hindi naipatupad na extension/na kaso pagkatapos ng release ay pinanatili bilang hindi suportado, hindi binigyan ng score para sa July. Isinasagawa ang mga kinakailangang scenario |
| Inspector 2.17.0 | Nangangailangan ng interactive na browser session |
| Patakaran ng APIM | Hindi inilapat; mangangailangan ng bayad na gateway |
| Pag-deploy ng ACA na may dalawang replica | Opsyonal na bayad na elective |
| Tunay na Entra o Okta, daloy ng browser na SAML, PKCE | Mga lokal na issuer lamang, ayon sa disenyo |
| Mga lokal na sample ng Rust sa Windows na nangangailangan ng C compiler | Walang compiler sa lokal na makina; matagumpay na pumasa sa Linux ang kani-kanilang sample CI job sa nakasaad na revision |
| Pagsasama ng host ng Module 10 AI Toolkit | Pumasa ang offline sample CI job nito; hindi nito sinusubukan ang totoong AI Toolkit host |
| Mga naka-host na revision ng Foundry at interoperability sa interactive host | Sinasaklaw ng may-petsang remote observation ang pampublikong Learn endpoint at Python SDK client lamang; walang ginamit na tenant endpoint, totoong credential, Inspector o VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` mula sa totoong peer | Direktang ginagamit ng suite ang SDK; walang naka-freeze na peer na nagpapadala ng mga error na iyon, kaya transport stub ang sumasaklaw sa mga ito |
| Tasks spec lampas sa `ext-tasks@cc9aaac` | Maaaring magbago ang Beta extension |
| TypeScript o Rust Tasks; Rust 3.18; mga subscription na hindi Python | Hindi kabilang sa mga wikang hinihingi ng brief |

## Karugtong ng pagsasalin

Hindi isinama sa kahilingan ng user: awtomatikong nabubuo ang mga pagsasalin.
Walang isinaling file o configuration ng pagsasalin ang binago.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->