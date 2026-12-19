# Python मध्ये November peer माइग्रेट करा

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

फ्रोझन जुन्या आणि नव्या MCP peers ची तपासणी करा; परवानगी दिली असेल तेव्हाच 2025-11-25 वर फॉलबॅक करा
आणि वायरवरून कोणती revision चालली हे सिद्ध करा. आधी
[धड्याचा आढावा](../../README.md) वाचा.

## पूर्वअटी आणि सेटअप

Python 3.13.17 वापरा. या डायरेक्टरीमध्ये:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वर/Linux वर, सक्रिय करण्यासाठी `source .venv/bin/activate` ऐवजी वापरा. एकमेव
पिन MCP SDK 2.3.0 आहे. चाचण्यांमध्ये `jsonschema`हेही वापरले जाते, जे SDK मध्ये आधीपासूनच
वर अवलंबून आहे. pytest सह त्या चालवण्यासाठी, हेही इंस्टॉल करा `"pytest>=9.2.0,<10"` देखील.

## या फोल्डरमध्ये काय आहे

| फाइल | भूमिका |
| --- | --- |
| `modern_peer.py` | माइग्रेट केलेला सर्व्हर. `MCPServer` SDK 2.3.0 मधील सर्व्हर 2026-07-28 सेवा देतो आणि तरीही `initialize` हँडशेक स्वीकारतो. |
| `legacy_peer.py` | फ्रोझन 2025-11-25 सर्व्हर. `--discover-error` तो कसा उत्तर देतो हे ठरवतो `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, किंवा `silent`. |
| `broken_peer.py` | असा peer जो कधीच उत्तर देत नाही (`--mode silent`) किंवा non-JSON लिहितो (`--mode garbage`). |
| `auth_error_peer.py` | एक कठोर 2026-07-28 peer, जो कॉल नाकारतो; यासाठी `WEATHER_TOKEN=let-me-in` सेट केलेले असणे आवश्यक आहे. `--guard-discover` तो प्रोबही नाकारतो. |
| `http_peer.py` | एक स्थानिक Streamable HTTP peer, जो प्रोबला 401, 403 किंवा रिकाम्या 400 सह उत्तर देतो. फक्त चाचण्यांसाठी. |
| `frozen_wire.py` | फ्रोझन peers साठी Standard-library JSON-RPC मदतनीस. ते SDK इम्पोर्ट करत नाहीत, त्यामुळे अपग्रेडमुळे त्यांचे बाइट्स बदलू शकत नाहीत. |
| `probe_client.py` | क्लायंट: रेकॉर्डिंग ट्रान्सपोर्ट, फॉलबॅक धोरण आणि `prove_revision`. |
| `observe_learn.py` | पर्यायी, स्पष्टपणे केलेले `--live` सार्वजनिक Learn endpoint चे निरीक्षण: discovery किंवा स्वतंत्रपणे निवडलेली legacy catalog यादी; tool call कधीच नाही. |
| `traces/*.jsonl` | कमिट केलेले आधीचे, नंतरचे आणि फॉलबॅक ट्रेसेस. |
| `test_migration.py` | दिनांकित रिमोट पुराव्याच्या अर्थलावणीसह 25 ऑफलाइन चाचण्या. |

## चालवा

प्रत्येक peer वापरून पाहा. डीफॉल्ट प्रोब timeout 10 सेकंद आहे, कारण थंड
`MCPServer` सुरू होण्यासाठी काही सेकंद लागू शकतात.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

अपेक्षित आउटपुट, क्रमाने:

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

दुसऱ्या आणि चौथ्या कमांडचा exit code 1 असतो. जोडा `--trace my-run.jsonl` ला
JSON Lines trace जतन करण्यासाठी कोणतीही कमांड.

कमिट केलेले ट्रेसेस पुन्हा लिहिण्यासाठी, चालवा `python -W error probe_client.py --record-traces`.
आउटपुट बाइट-स्थिर आहे, त्यामुळे `git diff traces` रिकामेच राहते, जोपर्यंत SDK किंवा एखादा
peer वायरवर जाणाऱ्या डेटात बदल करत नाही.

पर्यायी [रिमोट निरीक्षण](../../remote-observations/README.md) तुलना करते
फ्रोझन peers ची दिनांकित सार्वजनिक endpoint शी. तिच्या नेटवर्क कमांडसाठी
`--live`आवश्यक आहे; खालीलपैकी कोणतीही चाचणी त्या सेवेशी संपर्क साधत नाही.

## पडताळा

```powershell
python -W error -m unittest -v test_migration
```

किंवा, pytest इंस्टॉल केलेले असल्यास, `python -m pytest -q`. अपेक्षा
`Ran 25 tests` आणि `OK`.
संचाला सुमारे 20–60 सेकंद लागतात; बहुतेक वेळ peer प्रक्रिया सुरू करण्यात जातो. प्रत्येक peer
स्थानिकरीत्या चालतो, त्यामुळे नेटवर्कची गरज नाही. शांत peer ची वाट पाहणाऱ्या चाचण्यांमध्ये
0.5-सेकंदांचा timeout वापरला जातो, जो चाचणी पुढे देते; आणि कुठेही मुद्दाम थांबले जात नाही.

| चाचणी | ती काय सिद्ध करते |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` 2026-07-28 निवडते, आणि tool वापरण्यापूर्वीची एकमेव विनंती ही `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) ओळखलेला `-32022` सह `data.supported` परस्पर मान्य आवृत्तीवर एकदा पुन्हा प्रयत्न करतो आणि कधीही पाठवत नाही `initialize`. ही चाचणी SDK peer आणि strict peer या दोन्हींवर चालते. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` परस्पर मान्य आवृत्ती नसल्यास `NoMutualVersionError`उद्भवते; फॉलबॅक होत नाही. |
| `test_other_modern_errors_never_fall_back` | `-32020` आणि `-32021` peer आधुनिक असल्याचे सिद्ध करतात, त्यामुळे ते कधीही फॉलबॅक सुरू करत नाहीत. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 आणि non-discover परिणाम—सर्वांमुळे फॉलबॅक होतो; त्यामुळे फॉलबॅक एका त्रुटी कोडवर अवलंबून नाही. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) दिलेल्या timeout मध्ये उत्तर न आल्यास, परवानगी असेल तेव्हा फॉलबॅक होतो; अन्यथा तो नाकारला जातो. |
| `test_dead_peer_fails_within_the_bound` | असा peer जो प्रोबला किंवा `initialize` दोन्हींना उत्तर देत नाही, तो निर्धारित मर्यादेत अपयशी ठरतो आणि trace अप्रमाणितच राहतो. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | शांतपणे downgrade होणे अपयशी ठरते: 2026-07-28 आवश्यक असलेला क्लायंट `DowngradeRefusedError`उद्भवतो आणि `require_modern` उद्भवतो `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` प्रोब पाठवत नाही. जुना peer `tools/call`चालवतो, त्यानंतर SDK उत्तर नाकारतो आणि trace guard ही बाब दाखवतो. |
| `test_permission_error_on_the_probe_never_falls_back` | प्रोबवरील -32010 परवानगी त्रुटीमुळे कधीही `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | नाही. आधुनिक कालखंडात नाकारलेला कॉल म्हणजे अपयश; downgrade करण्याचे कारण नाही. टोकन दिल्यास तोच कॉल यशस्वी होतो. |
| `test_http_401_and_403_never_trigger_downgrade` | प्रोबवरील HTTP 401 आणि 403 मुळे `PermissionDeniedError` होते, legacy ला परवानगी असली तरी. |
| `test_http_empty_400_falls_back_only_when_allowed` | रिकामा HTTP 400 हा legacy चा पुरावा आहे, त्यामुळे परवानगी असेल तेव्हाच फॉलबॅक होतो. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | लॅबचे धोरण अधिक कठोर का आहे हे दस्तऐवजीकरण करते: SDK 2.3.0 `mode="auto"` फक्त 401 मिळाल्यावर downgrade करतो. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` जाहिर केलेल्या `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | विरुद्ध पडताळणी करते. नकारात्मक प्रकरण. स्कीमा मोडणारा मजकूर दोन्ही कालखंडांत नाकारला जातो. |
| `test_unsupported_feature_is_reported_not_failed` | गहाळ capability किंवा tool याची नोंद `unsupported` म्हणून होते आणि काहीही पाठवले जात नाही. |
| `test_committed_traces_prove_old_and_new` | कमिट केलेले ट्रेसेस 2025-11-25 (आधीचा), 2026-07-28 (नंतरचा)आणि हेतुपुरस्सर केलेला फॉलबॅक सिद्ध करतात. |
| `test_fresh_captures_match_the_committed_traces` | नवीन कॅप्चर कमिट केलेल्या trace शी जुळते, त्यामुळे वायरमधील कोणताही निःशब्द बदल CI मध्ये अपयशी ठरतो. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` वरील `float` पॅरामीटर नोंदणी करताना `InvalidSignature` त्रुटी देतो. |
| `test_observer_refuses_legacy_without_sending_initialize` | आधुनिक निरीक्षण अयशस्वी झाल्यास legacy हँडशेक निःशब्दपणे कधीही सुरू होत नाही. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | स्वतंत्र legacy opt-in ने negotiated revision नोंदवली जाते आणि tool न चालवता catalog पृष्ठाची यादी मिळते. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 आणि 403 या यशस्वी compatibility निरीक्षणांऐवजी त्रुटीच राहतात. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | वगळल्यास `--live` कोणतेही नेटवर्क कनेक्शन किंवा आउटपुट फाइल तयार होण्यापूर्वीच अपयश येते. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | दिनांकित Learn कॅप्चर जुलैच्या वायर-पुरावा निकषात उत्तीर्ण होऊ शकत नाहीत. |

फोल्डरचे compile-check करण्यासाठी, चालवा `python -m compileall -q .`.

परत जा [धड्याच्या आढाव्याकडे](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->