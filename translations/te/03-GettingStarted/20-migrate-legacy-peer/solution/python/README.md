# Pythonలో నవంబర్ peer‌ను మైగ్రేట్ చేయండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

స్థిరంగా ఉన్న పాత, కొత్త MCP peers‌ను పరిశీలించండి; మీరు అనుమతించినప్పుడే 2025-11-25కి fallback చేయండి
అలాగే, wire ఆధారంగా ఏ revision అమలైందో నిరూపించండి. ముందుగా
[పాఠం అవలోకనం](../../README.md) చదవండి.

## ముందస్తు అవసరాలు, సెటప్

Python 3.13.17 ఉపయోగించండి. ఈ డైరెక్టరీలో:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOSలో/Linuxలో, దీనితో activate చేయండి `source .venv/bin/activate` బదులుగా. ఏకైక
pin MCP SDK 2.3.0. పరీక్షలు కూడా ఉపయోగించేది `jsonschema`; ఇది SDKపై ఇప్పటికే
ఆధారపడి ఉంటుంది. pytestతో పరీక్షలను నడపడానికి, దీన్నీ ఇన్‌స్టాల్ చేయండి `"pytest>=9.2.0,<10"` కూడా.

## ఈ ఫోల్డర్‌లో ఏముంది

| ఫైల్ | పాత్ర |
| --- | --- |
| `modern_peer.py` | మైగ్రేట్ చేసిన సర్వర్. `MCPServer` SDK 2.3.0 నుంచి 2026-07-28ను అందిస్తుంది; అలాగే ఒక `initialize` handshake‌ను కూడా అంగీకరిస్తుంది. |
| `legacy_peer.py` | స్థిరంగా ఉన్న 2025-11-25 సర్వర్. `--discover-error` ఇది ఎలా సమాధానం ఇవ్వాలో ఎంచుకుంటుంది `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, లేదా `silent`. |
| `broken_peer.py` | ఎప్పుడూ సమాధానం ఇవ్వని peer (`--mode silent`) లేదా JSON కాని డేటాను రాసే peer (`--mode garbage`). |
| `auth_error_peer.py` | కఠినమైన 2026-07-28 peer; ఇది `WEATHER_TOKEN=let-me-in` సెట్ చేయకపోతే కాల్‌లను -32010తో తిరస్కరిస్తుంది. `--guard-discover` ప్రోబ్‌ను కూడా తిరస్కరిస్తుంది. |
| `http_peer.py` | ప్రోబ్‌కు 401, 403 లేదా ఖాళీ 400తో సమాధానమిచ్చే స్థానిక Streamable HTTP peer. పరీక్షల కోసం మాత్రమే. |
| `frozen_wire.py` | స్థిరమైన peers కోసం ప్రామాణిక లైబ్రరీ JSON-RPC సహాయకాలు. ఇవి SDKను దిగుమతి చేసుకోవు, కాబట్టి అప్‌గ్రేడ్ వాటి బైట్‌లను మార్చలేదు. |
| `probe_client.py` | క్లయింట్: రికార్డింగ్ ట్రాన్స్‌పోర్ట్, fallback విధానం, అలాగే `prove_revision`. |
| `observe_learn.py` | ఐచ్ఛికమైన, స్పష్టమైన `--live` పబ్లిక్ Learn endpoint‌ను పరిశీలించడం: discovery లేదా స్వతంత్రంగా ఎంచుకున్న legacy catalog జాబితా; tool call ఎప్పుడూ కాదు. |
| `traces/*.jsonl` | ముందు, తర్వాత, fallback ట్రేస్‌లు కమిట్ చేయబడ్డాయి. |
| `test_migration.py` | తేదీతో కూడిన రిమోట్ ఆధారాల అర్థాన్ని విశ్లేషించడంతో సహా, 25 ఆఫ్‌లైన్ పరీక్షలు. |

## నడపండి

ప్రతి peer‌ను ప్రయత్నించండి. డిఫాల్ట్ ప్రోబ్ గడువు 10 సెకన్లు; ఎందుకంటే చల్లగా ఉన్న
`MCPServer` ప్రారంభం కావడానికి కొన్ని సెకన్లు పట్టవచ్చు.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

క్రమంలో ఆశించిన అవుట్‌పుట్:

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

రెండో, నాలుగో కమాండ్‌లు కోడ్ 1తో ముగుస్తాయి. జోడించండి `--trace my-run.jsonl` కు
దాని JSON Lines ట్రేస్‌ను ఉంచడానికి ఏ కమాండ్‌కైనా.

కమిట్ చేసిన ట్రేస్‌లను తిరిగి రాయడానికి, నడపండి `python -W error probe_client.py --record-traces`.
అవుట్‌పుట్ బైట్-స్థిరంగా ఉంటుంది, కాబట్టి `git diff traces` SDK లేదా ఒక
peer wireలో పంపే డేటాను మార్చకపోతే ఖాళీగానే ఉంటుంది.

ఐచ్ఛికమైన [రిమోట్ పరిశీలన](../../remote-observations/README.md) వీటిని పోల్చి చూపుతుంది
స్థిరమైన peers‌ను తేదీతో కూడిన పబ్లిక్ endpoint‌తో. దీని నెట్‌వర్క్ కమాండ్‌లకు
`--live`అవసరం; కింద ఉన్న పరీక్షల్లో ఏదీ ఆ సేవను సంప్రదించదు.

## ధృవీకరించండి

```powershell
python -W error -m unittest -v test_migration
```

లేదా, pytest ఇన్‌స్టాల్ చేసి ఉంటే, `python -m pytest -q`ను అమలు చేయండి. ఆశించండి
`Ran 25 tests` మరియు `OK`. మొత్తం
సూట్‌కు సుమారు 20–60 సెకన్లు పడుతుంది; ఇందులో ఎక్కువ సమయం peer ప్రాసెస్‌లు ప్రారంభం కావడానికి పడుతుంది. ప్రతి peer
స్థానికంగానే నడుస్తుంది, కాబట్టి నెట్‌వర్క్ అవసరం లేదు. నిశ్శబ్ద peer కోసం వేచి ఉండే పరీక్షలు
పరీక్ష అందించే 0.5 సెకన్ల గడువును ఉపయోగిస్తాయి; ఎలాంటి sleep ఉండదు.

| పరీక్ష | ఇది నిరూపించేది |
| --- | --- |
| `test_discover_success_runs_modern` | (a) ఒక `DiscoverResult` 2026-07-28ను ఎంచుకుంటుంది; tool వాడకానికి ముందు పంపే ఏకైక అభ్యర్థన `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) గుర్తించబడిన `-32022` తో `data.supported` ఒక్కసారి మళ్లీ ప్రయత్నిస్తుంది; ఎప్పుడూ `initialize`ను పంపదు. ఇది SDK peer‌పైనా, కఠినమైన peer‌పైనా నడుస్తుంది. |
| `test_no_mutual_version_never_falls_back` | (b) ఒక `-32022` పరస్పరంగా సరిపడే version లేకపోతే `NoMutualVersionError`ను విసురుతుంది; fallback చేయదు. |
| `test_other_modern_errors_never_fall_back` | `-32020` మరియు `-32021` peer ఆధునికమైనదని నిరూపిస్తాయి; అందువల్ల అవి ఎప్పుడూ fallback‌ను ప్రారంభించవు. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, అలాగే discovery ఫలితం కాని సమాధానం—ఇవన్నీ fallback‌కు దారితీస్తాయి; కాబట్టి fallback ఒక్క error code‌పైనే ఆధారపడదు. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) చొప్పించిన గడువులో సమాధానం రాకపోతే, అనుమతించినప్పుడు fallback అవుతుంది; లేకపోతే తిరస్కరించబడుతుంది. |
| `test_dead_peer_fails_within_the_bound` | ప్రోబ్‌కుగానీ `initialize` సమాధానం ఇవ్వని peer, నిర్ణయించిన గడువులో విఫలమవుతుంది; ట్రేస్ నిరూపితం కానిదిగానే ఉంటుంది. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | నిశ్శబ్ద downgrade విఫలమవుతుంది: 2026-07-28 అవసరమని పేర్కొనే క్లయింట్ `DowngradeRefusedError`ను విసురుతుంది, అలాగే `require_modern` విసురుతుంది `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ప్రోబ్‌ను పంపదు. పాత peer `tools/call`ను నడుపుతుంది; ఆ తర్వాత SDK సమాధానాన్ని తిరస్కరిస్తుంది, ట్రేస్ గార్డ్ దాన్ని గుర్తిస్తుంది. |
| `test_permission_error_on_the_probe_never_falls_back` | ప్రోబ్‌పై వచ్చే -32010 అనుమతి లోపం ఎప్పుడూ `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ను ప్రారంభించదు. ఆధునిక దశలో తిరస్కరించబడిన కాల్ విఫలమైనదే; downgrade చేయడానికి కారణం కాదు. టోకెన్‌తో అదే కాల్ విజయవంతమవుతుంది. |
| `test_http_401_and_403_never_trigger_downgrade` | ప్రోబ్‌పై HTTP 401, 403 వస్తే `PermissionDeniedError` legacy అనుమతించినా కూడా విసురుతుంది. |
| `test_http_empty_400_falls_back_only_when_allowed` | ఖాళీ HTTP 400 అనేది legacy-కి ஆதாரமாகும்; તેથી அனுமதிக்கப்பட்டால் மட்டுமே fallback செய்கிறது. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | லேபின் கொள்கை ஏன் கடுமையானது என்பதை ஆவணப்படுத்துகிறது: SDK 2.3.0 `mode="auto"` தனியாக வரும் 401-க்கு downgrade செய்கிறது. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` விளம்பரப்படுத்தப்பட்ட `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | எதிர்மறைச் சோதனை. ஸ்கீமாவை மீறும் உள்ளடக்கம் இரு காலகட்டங்களிலும் நிராகரிக்கப்படுகிறது. |
| `test_unsupported_feature_is_reported_not_failed` | திறன் அல்லது கருவி இல்லாதது `unsupported` எனப் புகாரளிக்கப்படுகிறது; எதையும் அனுப்பாது. |
| `test_committed_traces_prove_old_and_new` | கமிட் செய்யப்பட்ட டிரேஸ்கள் 2025-11-25 என்பதை நிரூபிக்கின்றன (முன்), 2026-07-28 (பின்)மற்றும் திட்டமிட்ட fallback-ஐ. |
| `test_fresh_captures_match_the_committed_traces` | புதிய பதிவு கமிட் செய்யப்பட்ட டிரேஸுடன் பொருந்துகிறது; ஆகவே wire-இல் ஏற்படும் அமைதியான மாற்றம் CI-யைத் தோல்வியடையச் செய்யும். |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ஒரு `float` அளவுரு கருவியைப் பதிவு செய்யும்போது `InvalidSignature` பிழையை எழுப்புகிறது. |
| `test_observer_refuses_legacy_without_sending_initialize` | நவீன ஆய்வு தோல்வியடைந்தால், அது ஒருபோதும் அமைதியாக legacy handshake-ஐத் தொடங்காது. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | தனியாகச் செயல்படுத்தப்படும் legacy விருப்பம், ஒப்புக்கொள்ளப்பட்ட revision-ஐப் பதிவு செய்து, கருவியை இயக்காமல் catalog பக்கத்தைப் பட்டியலிடுகிறது. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401, 403 ஆகியவை வெற்றிகரமான பொருந்துதன்மை ஆய்வுகளாக அல்லாமல் பிழைகளாகவே இருக்கும். |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | விடுபட்டால் `--live` எந்த நெட்வொர்க் இணைப்புக்கும் அல்லது అవుట్‌పుట్ ఫైల్‌కూ ముందు విఫలమవుతుంది. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | తేదీతో కూడిన Learn క్యాప్చర్‌లు జూలైలోని wire-ఆధారాల గేట్‌ను దాటలేవు. |

ఫోల్డర్‌ను కంపైల్ చేసి తనిఖీ చేయడానికి, నడపండి `python -m compileall -q .`.

తిరిగి వెళ్లండి [పాఠం అవలోకనానికి](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->