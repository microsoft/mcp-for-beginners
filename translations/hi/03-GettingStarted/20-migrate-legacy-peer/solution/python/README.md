# Python में नवंबर के peer को माइग्रेट करें

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

जमे हुए पुराने और नए MCP peer की जाँच करें, और 2025-11-25 पर तभी वापस जाएँ जब आप इसकी अनुमति दें
; फिर वायर से प्रमाणित करें कि कौन-सा संशोधन चला। पहले
[पाठ का अवलोकन](../../README.md) पढ़ें।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux, इसे सक्रिय करने के लिए `source .venv/bin/activate` इसके बजाय उपयोग करें। केवल
पिन MCP SDK 2.3.0 है। परीक्षणों में `jsonschema`का भी उपयोग होता है, जो SDK की निर्भरता
है। इन्हें pytest से चलाने के लिए `"pytest>=9.2.0,<10"` भी इंस्टॉल करें।

## इस फ़ोल्डर में क्या है

| फ़ाइल | भूमिका |
| --- | --- |
| `modern_peer.py` | माइग्रेट किया गया सर्वर। `MCPServer` SDK 2.3.0 से 2026-07-28 उपलब्ध कराता है और अब भी एक `initialize` हैंडशेक स्वीकार करता है। |
| `legacy_peer.py` | जमा हुआ 2025-11-25 सर्वर। `--discover-error` तय करता है कि यह कैसे जवाब देता है `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, या `silent`. |
| `broken_peer.py` | एक peer जो कभी जवाब नहीं देता (`--mode silent`) या गैर-JSON लिखता है (`--mode garbage`). |
| `auth_error_peer.py` | एक सख्त 2026-07-28 peer, जो कॉल को -32010 से अस्वीकार करता है, जब तक `WEATHER_TOKEN=let-me-in` सेट न हो। `--guard-discover` जाँच को भी अस्वीकार करता है। |
| `http_peer.py` | एक स्थानीय Streamable HTTP peer, जो जाँच का जवाब 401, 403 या खाली 400 से देता है। केवल परीक्षणों के लिए। |
| `frozen_wire.py` | जमे हुए peer के लिए मानक-लाइब्रेरी JSON-RPC सहायक। ये SDK आयात नहीं करते, इसलिए अपग्रेड इनके बाइट नहीं बदल सकता। |
| `probe_client.py` | क्लाइंट: एक रिकॉर्डिंग ट्रांसपोर्ट, फ़ॉलबैक नीति, और `prove_revision`. |
| `observe_learn.py` | वैकल्पिक, स्पष्ट `--live` सार्वजनिक Learn endpoint का अवलोकन: डिस्कवरी या स्वतंत्र रूप से चुनी गई लेगेसी कैटलॉग सूची, कभी भी टूल कॉल नहीं। |
| `traces/*.jsonl` | पहले, बाद और फ़ॉलबैक के लिए कमिट किए गए ट्रेस। |
| `test_migration.py` | 25 ऑफ़लाइन परीक्षण, जिनमें दिनांकित रिमोट साक्ष्य की व्याख्या भी शामिल है। |

## चलाएँ

हर peer आज़माएँ। डिफ़ॉल्ट जाँच टाइमआउट 10 सेकंड है, क्योंकि ठंडा
`MCPServer` शुरू होने में कुछ सेकंड ले सकता है।

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

अपेक्षित आउटपुट, क्रम से:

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

दूसरी और चौथी कमांड कोड 1 के साथ बाहर निकलती हैं। जोड़ें `--trace my-run.jsonl` को
JSON Lines ट्रेस बनाए रखने के लिए किसी भी कमांड में।

कमिट किए गए ट्रेस फिर से लिखने के लिए, चलाएँ `python -W error probe_client.py --record-traces`.
आउटपुट बाइट-स्थिर है, इसलिए `git diff traces` तब तक खाली रहता है, जब तक SDK या कोई
peer वायर पर भेजी जाने वाली चीज़ न बदल दे।

वैकल्पिक [रिमोट अवलोकन](../../remote-observations/README.md) की तुलना करता है
जमे हुए peer की दिनांकित सार्वजनिक endpoint से। इसके नेटवर्क कमांड के लिए
`--live`ज़रूरी है; नीचे दिए गए परीक्षणों में से कोई भी उस सेवा से संपर्क नहीं करता।

## सत्यापित करें

```powershell
python -W error -m unittest -v test_migration
```

या, pytest इंस्टॉल होने पर, `python -m pytest -q`। अपेक्षा करें
`Ran 25 tests` और `OK`।
टेस्ट सूट में लगभग 20–60 सेकंड लगते हैं, जिसका अधिकांश समय peer प्रक्रियाएँ शुरू करने में जाता है। हर peer
स्थानीय रूप से चलता है, इसलिए नेटवर्क की आवश्यकता नहीं है। मौन peer की प्रतीक्षा करने वाले परीक्षण
0.5-सेकंड का टाइमआउट इस्तेमाल करते हैं, जिसे परीक्षण पास करता है; कहीं भी प्रतीक्षा नहीं की जाती।

| परीक्षण | यह क्या सिद्ध करता है |
| --- | --- |
| `test_discover_success_runs_modern` | (a) एक `DiscoverResult` 2026-07-28 चुनता है, और टूल के उपयोग से पहले एकमात्र अनुरोध है `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) पहचाना गया `-32022` के साथ `data.supported` एक बार फिर कोशिश करता है, पारस्परिक संस्करण पर, और कभी भी नहीं भेजता `initialize`। यह SDK peer और सख्त peer—दोनों पर चलता है। |
| `test_no_mutual_version_never_falls_back` | (b) एक `-32022` जिसका कोई पारस्परिक संस्करण नहीं है, वह `NoMutualVersionError`उठाता है, फ़ॉलबैक नहीं करता। |
| `test_other_modern_errors_never_fall_back` | `-32020` और `-32021` सिद्ध करते हैं कि peer आधुनिक है, इसलिए ये कभी फ़ॉलबैक शुरू नहीं करते। |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000, और डिस्कवरी का नतीजा न मिलना—सभी फ़ॉलबैक करते हैं, इसलिए फ़ॉलबैक किसी एक त्रुटि कोड पर निर्भर नहीं है। |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) इंजेक्ट किए गए टाइमआउट के भीतर जवाब न मिलने पर, अनुमति होने पर फ़ॉलबैक होता है; अन्यथा इसे अस्वीकार कर दिया जाता है। |
| `test_dead_peer_fails_within_the_bound` | ऐसा peer जो न जाँच का जवाब देता है, न `initialize` सीमा के भीतर विफल होता है, और ट्रेस अप्रमाणित बना रहता है। |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | मौन डाउनग्रेड विफल होता है: 2026-07-28 की आवश्यकता रखने वाला क्लाइंट `DowngradeRefusedError`उठाता है, और `require_modern` उठाता है `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` कोई जाँच नहीं भेजता। पुराना peer `tools/call`चलाता है, फिर SDK जवाब अस्वीकार कर देता है और ट्रेस गार्ड इसे चिह्नित करता है। |
| `test_permission_error_on_the_probe_never_falls_back` | जाँच पर -32010 अनुमति त्रुटि कभी भी `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | अस्वीकृत कॉल आधुनिक युग में विफलता है, डाउनग्रेड करने का कारण नहीं। टोकन के साथ वही कॉल सफल होता है। |
| `test_http_401_and_403_never_trigger_downgrade` | जाँच पर HTTP 401 और 403 `PermissionDeniedError` उठाते हैं, भले ही लेगेसी की अनुमति हो। |
| `test_http_empty_400_falls_back_only_when_allowed` | खाली HTTP 400 लेगेसी साक्ष्य है, इसलिए फ़ॉलबैक केवल अनुमति होने पर होता है। |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | दस्तावेज़ बताता है कि लैब की नीति अधिक सख्त क्यों है: SDK 2.3.0 `mode="auto"` साधारण 401 पर डाउनग्रेड करता है। |
| `test_structured_content_matches_the_output_schema` | `structuredContent` विज्ञापित `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | के अनुसार मान्य करता है। नकारात्मक मामला। स्कीमा को बिगाड़ने वाली सामग्री दोनों युगों में अस्वीकार कर दी जाती है। |
| `test_unsupported_feature_is_reported_not_failed` | अनुपलब्ध क्षमता या टूल की सूचना `unsupported` के रूप में दी जाती है और कुछ भी नहीं भेजा जाता। |
| `test_committed_traces_prove_old_and_new` | कमिट किए गए ट्रेस 2025-11-25 को सिद्ध करते हैं (पहले), 2026-07-28 (बाद)और जानबूझकर किए गए फ़ॉलबैक को। |
| `test_fresh_captures_match_the_committed_traces` | नई कैप्चर कमिट किए गए ट्रेस से मेल खाती है, इसलिए वायर में कोई मौन बदलाव CI को विफल कर देगा। |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` किसी `float` पैरामीटर पर `InvalidSignature` उठाता है, जब आप टूल रजिस्टर करते हैं। |
| `test_observer_refuses_legacy_without_sending_initialize` | आधुनिक अवलोकन विफल होने पर लेगेसी हैंडशेक चुपचाप शुरू नहीं होता। |
| `test_explicit_legacy_observer_lists_without_calling_tools` | अलग से लेगेसी चुनने पर नेगोशिएट किया गया संशोधन दर्ज होता है और टूल चलाए बिना कैटलॉग पृष्ठ सूचीबद्ध होता है। |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 और 403 त्रुटियाँ ही रहते हैं, सफल संगतता अवलोकन नहीं। |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | छोड़ने पर `--live` किसी भी नेटवर्क कनेक्शन या आउटपुट फ़ाइल से पहले ही विफल होता है। |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | दिनांकित Learn कैप्चर जुलाई के वायर-साक्ष्य द्वार को पार नहीं कर सकते। |

फ़ोल्डर का कंपाइल-चेक करने के लिए, चलाएँ `python -m compileall -q .`.

वापस जाएँ [पाठ के अवलोकन पर](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->