# Kuhamisha mteja wa peer wa Novemba katika Python

> Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chunguza peers za zamani na mpya zilizogandishwa za MCP, tumia toleo la akiba la 2025-11-25 ikiwa tu utaruhusu
hilo, na uthibitishe kupitia waya ni toleo gani lililotumika. Soma
[muhtasari wa somo](../../README.md) kwanza.

## Masharti ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa `source .venv/bin/activate` badala yake. Kifungo pekee cha
toleo lililowekwa ni MCP SDK 2.3.0. Majaribio pia hutumia `jsonschema`, ambalo SDK tayari
inalitegemea. Ili kuyaendesha kwa pytest, sakinisha `"pytest>=9.2.0,<10"` pia.

## Vilivyomo kwenye folda hii

| Faili | Jukumu |
| --- | --- |
| `modern_peer.py` | Seva iliyohamishwa. `MCPServer` kutoka SDK 2.3.0 inatoa 2026-07-28 na bado inakubali `initialize` mabadilishano ya kuanzisha muunganisho. |
| `legacy_peer.py` | Seva iliyogandishwa ya 2025-11-25. `--discover-error` huchagua jinsi ya kujibu `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, au `silent`. |
| `broken_peer.py` | Peer isiyojibu kamwe (`--mode silent`) au kuandika data isiyo ya JSON (`--mode garbage`). |
| `auth_error_peer.py` | Peer thabiti ya 2026-07-28 inayokataa miito kwa -32010 isipokuwa `WEATHER_TOKEN=let-me-in` imewekwa. `--guard-discover` pia hukataa uchunguzi. |
| `http_peer.py` | Peer ya ndani ya Streamable HTTP inayojibu uchunguzi kwa 401, 403, au 400 tupu. Kwa majaribio pekee. |
| `frozen_wire.py` | Vishikizi vya JSON-RPC vya maktaba sanifu kwa peers zilizogandishwa. Haviingizi SDK, kwa hiyo uboreshaji hauwezi kubadilisha baiti zake. |
| `probe_client.py` | Mteja: usafirishaji unaorekodi, sera ya kutumia toleo la akiba, na `prove_revision`. |
| `observe_learn.py` | Uchunguzi wa hiari na wa wazi `--live` wa Learn endpoint ya umma: ugunduzi au uorodheshaji wa katalogi ya zamani uliochaguliwa kivyake, kamwe si mwito wa zana. |
| `traces/*.jsonl` | Rekodi za kabla, baada, na za toleo la akiba zilizowekwa kwenye hazina. |
| `test_migration.py` | Majaribio 25 ya bila mtandao, yakiwemo tafsiri ya ushahidi wa mbali wenye tarehe. |

## Endesha

Jaribu kila peer. Muda wa kusubiri wa kawaida wa uchunguzi ni sekunde 10, kwa sababu
`MCPServer` inaweza kuchukua sekunde chache kuanza ikiwa haijatumika kwa muda.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Matokeo yanayotarajiwa, kwa mpangilio:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Amri ya pili na ya nne hutoka kwa msimbo 1. Ongeza `--trace my-run.jsonl` kwenye
amri yoyote ili kuhifadhi rekodi yake ya JSON Lines.

Ili kuandika upya rekodi zilizowekwa kwenye hazina, endesha `python -W error probe_client.py --record-traces`.
Matokeo yanafanana baiti kwa baiti, kwa hiyo `git diff traces` hubaki tupu isipokuwa SDK au
peer ibadilishe kinachotumwa kupitia waya.

Uchunguzi wa hiari wa [mbali](../../remote-observations/README.md) unalinganisha
peers zilizogandishwa na endpoint ya umma yenye tarehe. Amri zake za mtandao zinahitaji
`--live`; hakuna jaribio lolote hapa chini linalowasiliana na huduma hiyo.

## Thibitisha

```powershell
python -W error -m unittest -v test_migration
```

Au, ikiwa pytest imesakinishwa, `python -m pytest -q`. Tarajia
`Ran 25 tests` na `OK`. Seti ya
majaribio huchukua takriban sekunde 20–60, hasa kwa kuanzisha michakato ya peers. Kila peer
huendeshwa ndani ya kompyuta, kwa hiyo haihitaji mtandao. Majaribio yanayosubiri peer isiyojibu hutumia
muda wa sekunde 0.5 unaopitishwa na jaribio, na hakuna kusubiri kunakofanyika kwa kulala.

| Jaribio | Kile kinachothibitishwa |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Hali `DiscoverResult` huchagua 2026-07-28, na ombi pekee kabla ya kutumia zana ni `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Hitilafu inayotambuliwa `-32022` ikiwa na `data.supported` hujaribu tena mara moja kwa toleo linalokubaliwa na pande zote na haitumi `initialize`. Hufanya kazi dhidi ya peer ya SDK na peer thabiti. |
| `test_no_mutual_version_never_falls_back` | (b) Hali `-32022` isiyo na toleo linalokubaliwa na pande zote hutupa `NoMutualVersionError`, si kutumia toleo la akiba. |
| `test_other_modern_errors_never_fall_back` | `-32020` na `-32021` huthibitisha kwamba peer ni ya kisasa, kwa hiyo kamwe hazisababishi matumizi ya toleo la akiba. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, na matokeo yasiyo ya ugunduzi yote husababisha matumizi ya toleo la akiba, kwa hiyo matumizi hayo hayategemei msimbo mmoja wa hitilafu. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Kutopata jibu ndani ya muda uliowekwa huanzisha matumizi ya toleo la akiba ikiwa inaruhusiwa, na hukataliwa vinginevyo. |
| `test_dead_peer_fails_within_the_bound` | Peer isiyojibu uchunguzi wala `initialize` hushindwa ndani ya kikomo, na rekodi hubaki bila uthibitisho. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Kushusha toleo kimyakimya hushindwa: mteja anayohitaji 2026-07-28 hutupa `DowngradeRefusedError`, na `require_modern` hutupa `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` haitumi uchunguzi wowote. Peer ya zamani hutumia `tools/call`, kisha SDK hukataa jibu, na kinga ya rekodi huashiria tatizo. |
| `test_permission_error_on_the_probe_never_falls_back` | Hitilafu ya ruhusa -32010 kwenye uchunguzi kamwe haisababishi `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Mwito uliokataliwa ni kushindwa katika kipindi cha kisasa, si sababu ya kushusha toleo. Kwa tokeni, mwito huohuo hufaulu. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 na 403 kwenye uchunguzi hutupa `PermissionDeniedError` hata pale matumizi ya toleo la zamani yanaporuhusiwa. |
| `test_http_empty_400_falls_back_only_when_allowed` | Jibu tupu la HTTP 400 ni ushahidi wa toleo la zamani, kwa hiyo matumizi ya toleo la akiba hufanyika tu yakiruhusiwa. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Hueleza kwa nini sera ya maabara ni kali zaidi: SDK 2.3.0 `mode="auto"` hushusha toleo inapopata 401 tupu. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` huthibitisha kulingana na iliyotangazwa `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Kesi hasi. Maudhui yanayovunja muundo hukataliwa katika vipindi vyote viwili. |
| `test_unsupported_feature_is_reported_not_failed` | Uwezo au zana inayokosekana huripotiwa kama `unsupported` na haitumi chochote. |
| `test_committed_traces_prove_old_and_new` | Rekodi zilizowekwa kwenye hazina zinathibitisha 2025-11-25 (kabla), 2026-07-28 (baada), na matumizi ya toleo la akiba yaliyokusudiwa. |
| `test_fresh_captures_match_the_committed_traces` | Nasa mpya inalingana na rekodi iliyowekwa kwenye hazina, kwa hiyo mabadiliko ya kimyakimya kwenye waya husababisha CI kushindwa. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` kwenye `float` kigezo husababisha `InvalidSignature` unaposajili zana. |
| `test_observer_refuses_legacy_without_sending_initialize` | Uchunguzi wa kisasa unaposhindwa, kamwe hauanzishi kimyakimya mabadilishano ya zamani. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Chaguo tofauti la kutumia toleo la zamani hurekodi toleo lililokubaliwa na kuorodhesha ukurasa wa katalogi bila kutekeleza zana. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 na 403 hubaki kuwa hitilafu, si uchunguzi wenye ulinganifu uliofaulu. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Kuacha `--live` hushindwa kabla ya muunganisho wowote wa mtandao au faili ya matokeo kutengenezwa. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Nasa za Learn zenye tarehe haziwezi kupita lango la ushahidi wa waya la Julai. |

Ili kukagua folda hii kwa kuikusanya, endesha `python -m compileall -q .`.

Rudi kwenye [muhtasari wa somo](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->