# Python में नवंबर पीयर को माइग्रेट करें

> यह पाठ लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

फ़्रोजन पुराने और नए MCP पीयर्स की जाँच करें, और 2025-11-25 पर तभी लौटें जब आप इसकी अनुमति
दें, और वायर से प्रमाणित करें कि कौन-सा संशोधन चला। पहले
[पाठ का अवलोकन](../../README.md) पढ़ें।

## पूर्वापेक्षाएँ और सेटअप

Python 3.13.17 का उपयोग करें। इस डायरेक्टरी में:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS पर/Linux पर, इसे सक्रिय करने के लिए `source .venv/bin/activate` के बजाय इसका उपयोग करें। एकमात्र
पिन MCP SDK 2.3.0 है। परीक्षणों में `jsonschema`का भी उपयोग होता है, जो SDK की निर्भरता में पहले से शामिल है। परीक्षणों को pytest से चलाने के लिए
इसे भी इंस्टॉल करें। `"pytest>=9.2.0,<10"` भी इंस्टॉल करें।

## इस फ़ोल्डर में क्या है

| फ़ाइल | भूमिका |
| --- | --- |
| `modern_peer.py` | माइग्रेट किया गया सर्वर। `MCPServer` SDK 2.3.0 से 2026-07-28 उपलब्ध कराता है और अब भी एक `initialize` हैंडशेक स्वीकार करता है। |
| `legacy_peer.py` | एक फ़्रोजन 2025-11-25 सर्वर। `--discover-error` यह चुनता है कि वह कैसे जवाब देता है `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, या `silent`. |
| `broken_peer.py` | एक ऐसा पीयर जो कभी जवाब नहीं देता (`--mode silent`) या गैर-JSON लिखता है (`--mode garbage`). |
| `auth_error_peer.py` | एक सख़्त 2026-07-28 पीयर, जो कॉल को -32010 से अस्वीकार करता है, जब तक कि `WEATHER_TOKEN=let-me-in` सेट न हो। `--guard-discover` यह प्रोब को भी अस्वीकार करता है। |
| `http_peer.py` | एक स्थानीय Streamable HTTP पीयर, जो प्रोब का जवाब 401, 403 या खाली 400 से देता है। केवल परीक्षणों के लिए। |
| `frozen_wire.py` | फ़्रोजन पीयर्स के लिए मानक लाइब्रेरी के JSON-RPC सहायक। ये SDK इम्पोर्ट नहीं करते, इसलिए अपग्रेड इनके बाइट्स नहीं बदल सकता। |
| `probe_client.py` | क्लाइंट: एक रिकॉर्डिंग ट्रांसपोर्ट, फ़ॉलबैक नीति, और `prove_revision`. |
| `observe_learn.py` | वैकल्पिक, स्पष्ट `--live` सार्वजनिक Learn एंडपॉइंट का अवलोकन: डिस्कवरी या स्वतंत्र रूप से चुनी गई पुरानी कैटलॉग सूची, कभी भी टूल कॉल नहीं। |
| `traces/*.jsonl` | कमिट किए गए पहले, बाद के और फ़ॉलबैक ट्रेसेज़। |
| `test_migration.py` | 25 ऑफ़लाइन परीक्षण, जिनमें दिनांकित रिमोट साक्ष्य की व्याख्या भी शामिल है। |

## चलाएँ

हर पीयर को आज़माएँ। डिफ़ॉल्ट प्रोब टाइमआउट 10 सेकंड है, क्योंकि ठंडा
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
किसी भी कमांड में, ताकि उसका JSON Lines ट्रेस बना रहे।

कमिट किए गए ट्रेसेज़ को फिर से लिखने के लिए चलाएँ `python -W error probe_client.py --record-traces`.
आउटपुट बाइट-स्थिर है, इसलिए `git diff traces` तब तक खाली रहता है, जब तक SDK या कोई
पीयर वायर पर भेजी जाने वाली चीज़ को न बदल दे।

वैकल्पिक [रिमोट अवलोकन](../../remote-observations/README.md) की तुलना करता है
दिनांकित सार्वजनिक एंडपॉइंट से फ़्रोजन पीयर्स की। इसके नेटवर्क कमांड के लिए
`--live`ज़रूरी है; नीचे दिए गए परीक्षणों में से कोई भी उस सेवा से संपर्क नहीं करता।

## सत्यापित करें

```powershell
python -W error -m unittest -v test_migration
```

या, pytest इंस्टॉल होने पर, `python -m pytest -q`। अपेक्षा करें
`Ran 25 tests` और `OK`।
सुइट को लगभग 20–60 सेकंड लगते हैं, जिसका अधिकांश समय पीयर प्रक्रियाएँ शुरू करने में जाता है। हर पीयर
स्थानीय रूप से चलता है, इसलिए उसे नेटवर्क की ज़रूरत नहीं होती। किसी शांत पीयर का इंतज़ार करने वाले परीक्षण
0.5-सेकंड का टाइमआउट इस्तेमाल करते हैं, जिसे परीक्षण पास करता है; कोई प्रतीक्षा नहीं की जाती।

| परीक्षण | यह क्या साबित करता है |
| --- | --- |
| `test_discover_success_runs_modern` | (a) एक `DiscoverResult` 2026-07-28 चुनता है, और टूल का उपयोग करने से पहले एकमात्र अनुरोध `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) पहचाना गया `-32022` के साथ `data.supported` एक बार फिर प्रयास करता है, किसी साझा संस्करण पर, और कभी नहीं भेजता `initialize`। यह SDK पीयर और सख़्त पीयर, दोनों पर चलता है। |
| `test_no_mutual_version_never_falls_back` | (b) एक `-32022` जिसमें कोई साझा संस्करण नहीं है, वह `NoMutualVersionError`उत्पन्न करता है, फ़ॉलबैक नहीं करता। |
| `test_other_modern_errors_never_fall_back` | `-32020` और `-32021` साबित करते हैं कि पीयर आधुनिक है, इसलिए वे कभी फ़ॉलबैक शुरू नहीं करते। |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 और गैर-डिस्कवर परिणाम—सभी फ़ॉलबैक करते हैं, इसलिए फ़ॉलबैक किसी एक त्रुटि कोड पर निर्भर नहीं है। |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) डाली गई टाइमआउट अवधि के भीतर जवाब न मिलने पर, अनुमति होने पर फ़ॉलबैक होता है; अन्यथा इसे अस्वीकार कर दिया जाता है। |
| `test_dead_peer_fails_within_the_bound` | ऐसा पीयर जो न प्रोब का जवाब देता है, न `initialize` सीमा के भीतर विफल होता है, और ट्रेस अप्रमाणित रहता है। |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | चुपचाप डाउनग्रेड होना विफल रहता है: 2026-07-28 की माँग करने वाला क्लाइंट `DowngradeRefusedError`उत्पन्न करता है, और `require_modern` उत्पन्न करता है `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` कोई प्रोब नहीं भेजता। पुराना पीयर `tools/call`चलाता है, SDK फिर जवाब अस्वीकार करता है, और ट्रेस गार्ड इसे चिह्नित करता है। |
| `test_permission_error_on_the_probe_never_falls_back` | प्रोब पर -32010 अनुमति त्रुटि कभी भी `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | अस्वीकृत कॉल आधुनिक दौर में विफलता है, डाउनग्रेड करने का कारण नहीं। टोकन के साथ वही कॉल सफल होता है। |
| `test_http_401_and_403_never_trigger_downgrade` | प्रोब पर HTTP 401 और 403 `PermissionDeniedError` उत्पन्न करते हैं, भले ही पुराने संस्करण की अनुमति हो। |
| `test_http_empty_400_falls_back_only_when_allowed` | खाली HTTP 400 पुराने संस्करण का साक्ष्य है, इसलिए फ़ॉलबैक केवल अनुमति होने पर होता है। |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | बताता है कि लैब की नीति अधिक सख़्त क्यों है: SDK 2.3.0 `mode="auto"` सिर्फ़ 401 मिलने पर डाउनग्रेड करता है। |
| `test_structured_content_matches_the_output_schema` | `structuredContent` प्रचारित `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | के विरुद्ध सत्यापन करता है। नकारात्मक मामला। स्कीमा को तोड़ने वाली सामग्री दोनों दौरों में अस्वीकार की जाती है। |
| `test_unsupported_feature_is_reported_not_failed` | अनुपस्थित क्षमता या टूल की सूचना `unsupported` के रूप में दी जाती है और कुछ भी नहीं भेजा जाता। |
| `test_committed_traces_prove_old_and_new` | कमिट किए गए ट्रेसेज़ 2025-11-25 को साबित करते हैं (पहले), 2026-07-28 (बाद में), और एक जानबूझकर किए गए फ़ॉलबैक को। |
| `test_fresh_captures_match_the_committed_traces` | नया कैप्चर कमिट किए गए ट्रेस से मेल खाता है, इसलिए वायर में कोई छिपा बदलाव CI को विफल कर देता है। |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` किसी `float` पैरामीटर पर `InvalidSignature` उत्पन्न करता है, जब आप टूल रजिस्टर करते हैं। |
| `test_observer_refuses_legacy_without_sending_initialize` | आधुनिक अवलोकन विफल होने पर चुपचाप पुराना हैंडशेक शुरू नहीं होता। |
| `test_explicit_legacy_observer_lists_without_calling_tools` | पुराने संस्करण के लिए अलग ऑप्ट-इन, नेगोशिएट किए गए संशोधन को रिकॉर्ड करता है और टूल चलाए बिना कैटलॉग का एक पृष्ठ सूचीबद्ध करता है। |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 और 403 त्रुटियाँ ही रहते हैं; इन्हें सफल संगतता-अवलोकन नहीं माना जाता। |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | को छोड़ने पर `--live` किसी भी नेटवर्क कनेक्शन या आउटपुट फ़ाइल से पहले विफलता होती है। |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | दिनांकित Learn कैप्चर जुलाई के वायर-साक्ष्य गेट को पास नहीं कर सकते। |

फ़ोल्डर का कंपाइल-जाँच करने के लिए चलाएँ `python -m compileall -q .`.

पर लौटें [पाठ का अवलोकन](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->