# Pythonలో నవంబర్ పీర్‌ను మైగ్రేట్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఫ్రీజ్ చేసిన పాత, కొత్త MCP పీర్‌లను పరీక్షించండి; అనుమతించినప్పుడే 2025-11-25కు వెనక్కి వెళ్లండి
మరియు ఏ రివిజన్ నడిచిందో వైర్ ట్రేస్‌ ద్వారా నిరూపించండి. ముందుగా చదవండి
[పాఠం పరిచయం](../../README.md) మొదట.

## ముందస్తు అవసరాలు, సెటప్

Python 3.13.17 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSలో/Linuxలో, దీనితో యాక్టివేట్ చేయండి `source .venv/bin/activate` బదులుగా. ఏకైక
పిన్ MCP SDK 2.3.0. పరీక్షలు కూడా ఉపయోగిస్తాయి `jsonschema`, ఇది SDKపై ఇప్పటికే
ఆధారపడి ఉంది. pytestతో వాటిని అమలు చేయడానికి, దీన్ని కూడా ఇన్‌స్టాల్ చేయండి `"pytest>=9.2.0,<10"` కూడా.

## ఈ ఫోల్డర్‌లో ఏముంది

| ఫైల్ | పాత్ర |
| --- | --- |
| `modern_peer.py` | మైగ్రేట్ చేసిన సర్వర్. `MCPServer` SDK 2.3.0 నుంచి, ఇది 2026-07-28ను అందిస్తుంది; అలాగే ఒక `initialize` హ్యాండ్‌షేక్‌ను కూడా అంగీకరిస్తుంది. |
| `legacy_peer.py` | ఫ్రీజ్ చేసిన 2025-11-25 సర్వర్. `--discover-error` ఎలా సమాధానం ఇవ్వాలో ఎంచుకుంటుంది `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, లేదా `silent`. |
| `broken_peer.py` | ఎప్పుడూ సమాధానం ఇవ్వని పీర్ (`--mode silent`) లేదా JSON కానిదాన్ని రాసే పీర్ (`--mode garbage`). |
| `auth_error_peer.py` | -32010తో కాల్‌లను తిరస్కరించే కఠినమైన 2026-07-28 పీర్; దీనికి `WEATHER_TOKEN=let-me-in` సెట్ చేయాలి. `--guard-discover` ఇది ప్రోబ్‌ను కూడా తిరస్కరిస్తుంది. |
| `http_peer.py` | ప్రోబ్‌కు 401, 403 లేదా ఖాళీ 400తో సమాధానమిచ్చే స్థానిక Streamable HTTP పీర్. పరీక్షల కోసం మాత్రమే. |
| `frozen_wire.py` | ఫ్రీజ్ చేసిన పీర్‌ల కోసం ప్రామాణిక లైబ్రరీ JSON-RPC సహాయకాలు. ఇవి SDKను దిగుమతి చేసుకోవు, కాబట్టి అప్‌గ్రేడ్ వాటి బైట్‌లను మార్చలేదు. |
| `probe_client.py` | క్లయింట్: రికార్డింగ్ ట్రాన్స్‌పోర్ట్, ఫాల్‌బ్యాక్ విధానం, మరియు `prove_revision`. |
| `observe_learn.py` | ఐచ్ఛికంగా, స్పష్టమైన `--live` పబ్లిక్ Learn ఎండ్‌పాయింట్‌ను పరిశీలించడం: డిస్కవరీ లేదా స్వతంత్రంగా ఎంచుకున్న లెగసీ కేటలాగ్ జాబితా; టూల్ కాల్ ఎప్పుడూ కాదు. |
| `traces/*.jsonl` | కమిట్ చేసిన ముందరి, తరువాతి, ఫాల్‌బ్యాక్ ట్రేస్‌లు. |
| `test_migration.py` | తేదీతో కూడిన రిమోట్ ఆధారాల వివరణతో సహా 25 ఆఫ్‌లైన్ పరీక్షలు. |

## అమలు చేయండి

ప్రతి పీర్‌ను ప్రయత్నించండి. డిఫాల్ట్ ప్రోబ్ టైమ్‌అవుట్ 10 సెకన్లు; ఎందుకంటే చల్లగా ఉన్న
`MCPServer` ప్రారంభం కావడానికి కొన్ని సెకన్లు పట్టవచ్చు.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

ఆశించిన అవుట్‌పుట్, క్రమంలో:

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

రెండవ, నాలుగవ కమాండ్‌లు కోడ్ 1తో ముగుస్తాయి. జోడించండి `--trace my-run.jsonl` కు
దాని JSON Lines ట్రేస్‌ను అలాగే ఉంచడానికి ఏ కమాండ్‌కైనా.

కమిట్ చేసిన ట్రేస్‌లను తిరిగి రాయడానికి, అమలు చేయండి `python -W error probe_client.py --record-traces`.
అవుట్‌పుట్ బైట్-స్థిరంగా ఉంటుంది, కాబట్టి `git diff traces` SDK లేదా ఒక
పీర్ వైర్‌పై పంపేది మార్చితే తప్ప ఖాళీగానే ఉంటుంది.

ఐచ్ఛిక [రిమోట్ పరిశీలన](../../remote-observations/README.md) ఫ్రీజ్ చేసిన పీర్‌లను తేదీతో కూడిన పబ్లిక్ ఎండ్‌పాయింట్‌తో పోలుస్తుంది.
దీని నెట్‌వర్క్ కమాండ్‌లకు అవసరం
`--live`; దిగువ పరీక్షల్లో ఏదీ ఆ సేవను సంప్రదించదు.

## ధృవీకరించండి

```powershell
python -W error -m unittest -v test_migration
```

లేదా, pytest ఇన్‌స్టాల్ చేసి ఉంటే, `python -m pytest -q`. ఆశించండి
`Ran 25 tests` మరియు `OK`. ఈ
సూట్‌కు సుమారు 20–60 సెకన్లు పడుతుంది; ప్రధానంగా పీర్ ప్రాసెస్‌లను ప్రారంభించడానికి. ప్రతి పీర్
స్థానికంగా నడుస్తుంది, కాబట్టి నెట్‌వర్క్ అవసరం లేదు. నిశ్శబ్ద పీర్ కోసం వేచి ఉండే పరీక్షలు
పరీక్ష అందించే 0.5-సెకన్ల టైమ్‌అవుట్‌ను ఉపయోగిస్తాయి; ఎక్కడా నిద్రపోవు.

| పరీక్ష | ఇది నిరూపించేది |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ఒక `DiscoverResult` 2026-07-28ను ఎంచుకుంటుంది; టూల్ వినియోగానికి ముందు ఉన్న ఏకైక అభ్యర్థన `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) గుర్తించబడిన `-32022` తో `data.supported` పరస్పరంగా మద్దతున్న వెర్షన్‌లో ఒకసారి మళ్లీ ప్రయత్నిస్తుంది; ఎప్పుడూ పంపదు `initialize`. ఇది SDK పీర్‌పైనా, కఠినమైన పీర్‌పైనా నడుస్తుంది. |
| `test_no_mutual_version_never_falls_back` | (b) ఒక `-32022` పరస్పర వెర్షన్ లేకపోతే, ఇది విసురుతుంది `NoMutualVersionError`, ఫಾಲ್‌బ్యాక్ కాదు. |
| `test_other_modern_errors_never_fall_back` | `-32020` మరియు `-32021` పీర్ ఆధునికమని నిరూపిస్తాయి, కాబట్టి అవి ఎప్పుడూ ఫాల్‌బ్యాక్‌ను ప్రారంభించవు. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, అలాగే డిస్కవరీ కాని ఫలితం అన్నీ ఫాల్‌బ్యాక్‌కు దారితీస్తాయి; కాబట్టి ఫాల్‌బ్యాక్ ఒక్క ఎర్రర్ కోడ్‌పై ఆధారపడలేదు. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) పేర్కొన్న టైమ్‌అవుట్‌లో సమాధానం రాకపోతే, అనుమతించినప్పుడు ఫాల్‌బ్యాక్ అవుతుంది; లేకపోతే తిరస్కరించబడుతుంది. |
| `test_dead_peer_fails_within_the_bound` | ప్రోబ్‌కూ సమాధానం ఇవ్వని పీర్ `initialize` కూడా నిర్దేశిత గడువులో విఫలమవుతుంది; ట్రేస్ నిరూపితం కాలేదనే స్థితిలోనే ఉంటుంది. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | నిశ్శబ్ద డౌన్‌గ్రేడ్ విఫలమవుతుంది: 2026-07-28ను తప్పనిసరి చేసే క్లయింట్ విసురుతుంది `DowngradeRefusedError`, మరియు `require_modern` విసురుతుంది `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ప్రోబ్ పంపదు. పాత పీర్ నడుస్తుంది `tools/call`, SDK ఆపై సమాధానాన్ని తిరస్కరిస్తుంది; ట్రేస్ గార్డ్ ఈ విషయాన్ని గుర్తిస్తుంది. |
| `test_permission_error_on_the_probe_never_falls_back` | ప్రోబ్‌పై -32010 అనుమతి లోపం ఎప్పుడూ ప్రారంభించదు `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | తిరస్కరించబడిన కాల్ ఆధునిక యుగంలో వైఫల్యం; డౌన్‌గ్రేడ్ చేయడానికి కారణం కాదు. టోకెన్‌తో అదే కాల్ విజయవంతమవుతుంది. |
| `test_http_401_and_403_never_trigger_downgrade` | ప్రోబ్‌పై HTTP 401, 403 వస్తే విసురుతుంది `PermissionDeniedError` లెగసీకి అనుమతి ఉన్నప్పటికీ. |
| `test_http_empty_400_falls_back_only_when_allowed` | ఖాళీ HTTP 400 లెగసీ ఆధారం; కాబట్టి అనుమతించినప్పుడు మాత్రమే ఫాల్‌బ్యాక్ అవుతుంది. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ల్యాబ్ విధానం ఎందుకు మరింత కఠినంగా ఉందో వివరిస్తుంది: SDK 2.3.0 `mode="auto"` కేవలం 401 వచ్చినా డౌన్‌గ్రేడ్ అవుతుంది. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ప్రకటించిన దానికి అనుగుణంగా ధృవీకరిస్తుంది `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | ప్రతికూల సందర్భం. స్కీమాను ఉల్లంఘించే కంటెంట్ రెండు యుగాల్లోనూ తిరస్కరించబడుతుంది. |
| `test_unsupported_feature_is_reported_not_failed` | సామర్థ్యం లేదా టూల్ లేకపోతే ఇలా నివేదించబడుతుంది `unsupported` మరియు ఏదీ పంపదు. |
| `test_committed_traces_prove_old_and_new` | కమిట్ చేసిన ట్రేస్‌లు 2025-11-25ను నిరూపిస్తాయి (ముందు), 2026-07-28 (తర్వాత), అలాగే ఉద్దేశపూర్వక ఫాల్‌బ్యాక్‌ను. |
| `test_fresh_captures_match_the_committed_traces` | కొత్తగా తీసిన క్యాప్చర్ కమిట్ చేసిన ట్రేస్‌తో సరిపోతుంది; కాబట్టి వైర్‌లో జరిగే నిశ్శబ్ద మార్పు CIని విఫలం చేస్తుంది. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` లోని `float` పారామీటర్, మీరు టూల్‌ను నమోదు చేసినప్పుడు విసురుతుంది `InvalidSignature` పై |
| `test_observer_refuses_legacy_without_sending_initialize` | ఆధునిక పరిశీలన విఫలమైతే, లెగసీ హ్యాండ్‌షేక్ నిశ్శబ్దంగా ఎప్పుడూ ప్రారంభం కాదు. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | వేరే లెగసీ ఆప్ట్-ఇన్, నెగోషియేట్ చేసిన రివిజన్‌ను నమోదు చేసి, టూల్ అమలు చేయకుండా కేటలాగ్ పేజీని జాబితా చేస్తుంది. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401, 403లు విజయవంతమైన అనుకూలత పరిశీలనలుగా కాకుండా లోపాలుగానే ఉంటాయి. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | వదిలేస్తే `--live` నెట్‌వర్క్ కనెక్షన్ లేదా అవుట్‌పుట్ ఫైల్ ఏదీ ఏర్పడకముందే విఫలమవుతుంది. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | తేదీతో కూడిన Learn క్యాప్చర్‌లు జూలై వైర్-ఆధార ప్రమాణాన్ని దాటలేవు. |

ఫోల్డర్‌ను కంపైల్-చెక్ చేయడానికి, అమలు చేయండి `python -m compileall -q .`.

తిరిగి వెళ్లండి [పాఠం పరిచయానికి](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->