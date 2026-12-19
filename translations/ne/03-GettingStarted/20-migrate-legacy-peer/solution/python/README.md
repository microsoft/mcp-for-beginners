# नोभेम्बरको peer लाई Python मा माइग्रेट गर्नुहोस्

> यो पाठ लक्षित छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

फ्रिज गरिएका पुराना र नयाँ MCP peer हरू जाँच्नुहोस्, अनुमति दिनुभएको अवस्थामा मात्र 2025-11-25 मा फर्कनुहोस्
र कुन revision चल्यो भनेर wire बाट प्रमाणित गर्नुहोस्।
[पाठको अवलोकन](../../README.md) पहिले पढ्नुहोस्।

## पूर्वापेक्षाहरू र सेटअप

Python 3.13.17 प्रयोग गर्नुहोस्। यस डाइरेक्टरीमा:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS मा/Linux मा, यससँग सक्रिय गर्नुहोस् `source .venv/bin/activate` यसको सट्टा। एक मात्र
pin MCP SDK 2.3.0 हो। परीक्षणहरूले `jsonschema`पनि प्रयोग गर्छन्, जुन SDK मा पहिले नै
निर्भर छ। तिनलाई pytest बाट चलाउन `"pytest>=9.2.0,<10"` पनि स्थापना गर्नुहोस्।

## यस फोल्डरमा के छ

| फाइल | भूमिका |
| --- | --- |
| `modern_peer.py` | माइग्रेट गरिएको सर्भर। `MCPServer` SDK 2.3.0 बाट 2026-07-28 सेवा दिन्छ र अझै पनि `initialize` handshake स्वीकार गर्छ। |
| `legacy_peer.py` | फ्रिज गरिएको 2025-11-25 सर्भर। `--discover-error` यसले कसरी जवाफ दिने भन्ने छान्छ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`वा `silent`. |
| `broken_peer.py` | कहिल्यै जवाफ नदिने peer (`--mode silent`) वा गैर-JSON लेख्ने peer (`--mode garbage`). |
| `auth_error_peer.py` | कडा 2026-07-28 peer, जसले निम्न सेट नभएसम्म कलहरू -32010 सहित अस्वीकार गर्छ `WEATHER_TOKEN=let-me-in` सेट गरिएको छ। `--guard-discover` यसले पनि probe अस्वीकार गर्छ। |
| `http_peer.py` | probe को जवाफ 401, 403 वा खाली 400 सहित दिने स्थानीय Streamable HTTP peer। परीक्षणका लागि मात्र। |
| `frozen_wire.py` | फ्रिज गरिएका peer हरूका लागि मानक-लाइब्रेरी JSON-RPC सहायकहरू। तिनले SDK आयात गर्दैनन्, त्यसैले अपग्रेडले तिनका byte हरू बदल्न सक्दैन। |
| `probe_client.py` | क्लाइन्ट: रेकर्डिङ transport, fallback नीति र `prove_revision`. |
| `observe_learn.py` | ऐच्छिक, स्पष्ट रूपमा अनुरोध गरिएको `--live` सार्वजनिक Learn endpoint को अवलोकन: discovery वा स्वतन्त्र रूपमा छानिएको पुरानो catalog सूची, tool call कहिल्यै होइन। |
| `traces/*.jsonl` | पहिले, पछिको र fallback को कमिट गरिएका trace हरू। |
| `test_migration.py` | मिति भएका remote प्रमाणको व्याख्यासहित 25 वटा अफलाइन परीक्षण। |

## चलाउनुहोस्

प्रत्येक peer प्रयोग गरेर हेर्नुहोस्। पूर्वनिर्धारित probe timeout 10 सेकेन्ड हो, किनकि नयाँ
`MCPServer` सुरु हुन केही सेकेन्ड लाग्न सक्छ।

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

अपेक्षित आउटपुट, क्रमअनुसार:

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

दोस्रो र चौथो कमान्ड code 1 सहित बाहिरिन्छन्। थप्नुहोस् `--trace my-run.jsonl` मा
JSON Lines trace सुरक्षित राख्न कुनै पनि कमान्डमा।

कमिट गरिएका trace हरू पुनर्लेखन गर्न, चलाउनुहोस् `python -W error probe_client.py --record-traces`.
आउटपुट byte-स्थिर छ, त्यसैले `git diff traces` SDK वा
peer ले wire मा पठाइने कुरा नबदलेसम्म खाली नै रहन्छ।

ऐच्छिक [remote अवलोकन](../../remote-observations/README.md) तुलना गर्छ
फ्रिज गरिएका peer हरूलाई मिति भएको सार्वजनिक endpoint सँग। यसको network कमान्डहरूलाई
`--live`आवश्यक पर्छ; तलका कुनै पनि परीक्षणले त्यो सेवा सम्पर्क गर्दैन।

## प्रमाणित गर्नुहोस्

```powershell
python -W error -m unittest -v test_migration
```

वा, pytest स्थापना गरिएको छ भने, `python -m pytest -q`। अपेक्षा गर्नुहोस्
`Ran 25 tests` र `OK`।
सम्पूर्ण suite लाई करिब 20–60 सेकेन्ड लाग्छ, जसको धेरैजसो समय peer process सुरु गर्न लाग्छ। प्रत्येक peer
स्थानीय रूपमा चल्छ, त्यसैले network आवश्यक पर्दैन। मौन peer कुर्ने परीक्षणहरूले परीक्षणले दिएको
0.5-सेकेन्डको timeout प्रयोग गर्छन्, र कुनै sleep हुँदैन।

| परीक्षण | यसले के प्रमाणित गर्छ |
| --- | --- |
| `test_discover_success_runs_modern` | (एउटा) एक `DiscoverResult` ले 2026-07-28 छान्छ, र tool प्रयोग गर्नुअघि पठाइने एक मात्र अनुरोध `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (बी) चिनिएको `-32022` मार्फत `data.supported` एकपटक पुनः प्रयास गर्छ र कहिल्यै पठाउँदैन `initialize`। यो SDK peer र कडा peer दुवैमा चल्छ। |
| `test_no_mutual_version_never_falls_back` | (बी) एउटा `-32022` आपसी version नभएको अवस्थामा `NoMutualVersionError`उत्पन्न गर्छ, fallback गर्दैन। |
| `test_other_modern_errors_never_fall_back` | `-32020` र `-32021` peer आधुनिक भएको प्रमाणित गर्छन्, त्यसैले तिनले कहिल्यै fallback गराउँदैनन्। |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (सी) -32601, -32602, -32000 र discover नभएको नतिजा सबैले fallback गराउँछन्, त्यसैले fallback एउटा मात्र error code मा निर्भर छैन। |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (डी) दिइएको timeout भित्र जवाफ नआएमा अनुमति हुँदा fallback हुन्छ, अन्यथा अस्वीकार हुन्छ। |
| `test_dead_peer_fails_within_the_bound` | probe वा `initialize` दुवैको जवाफ नदिने peer निर्धारित समयभित्र विफल हुन्छ, र trace अप्रमाणित नै रहन्छ। |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | मौन downgrade विफल हुन्छ: 2026-07-28 आवश्यक ठान्ने क्लाइन्टले `DowngradeRefusedError`उत्पन्न गर्छ, र `require_modern` उत्पन्न गर्छ `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` कुनै probe पठाउँदैन। पुरानो peer `tools/call`चलाउँछ, त्यसपछि SDK ले जवाफ अस्वीकार गर्छ र trace guard ले समस्या देखाउँछ। |
| `test_permission_error_on_the_probe_never_falls_back` | probe मा आएको -32010 अनुमति त्रुटिले कहिल्यै `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | अस्वीकार गरिएको call आधुनिक युगमा विफलता हो, downgrade गर्ने कारण होइन। token प्रयोग गर्दा उही call सफल हुन्छ। |
| `test_http_401_and_403_never_trigger_downgrade` | probe मा HTTP 401 र 403 ले `PermissionDeniedError` उत्पन्न गर्छन्, पुरानो संस्करण अनुमति भए पनि। |
| `test_http_empty_400_falls_back_only_when_allowed` | खाली HTTP 400 पुरानो संस्करणको प्रमाण हो, त्यसैले अनुमति हुँदा मात्र fallback हुन्छ। |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | यसले lab को नीति किन अझ कडा छ भन्ने अभिलेख गर्छ: SDK 2.3.0 `mode="auto"` साधारण 401 आएमा downgrade गर्छ। |
| `test_structured_content_matches_the_output_schema` | `structuredContent` प्रचार गरिएको `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | नकारात्मक अवस्था। Schema बिगार्ने सामग्री दुवै युगमा अस्वीकार हुन्छ। |
| `test_unsupported_feature_is_reported_not_failed` | हराएको capability वा tool लाई `unsupported` भनी रिपोर्ट गरिन्छ र केही पनि पठाइँदैन। |
| `test_committed_traces_prove_old_and_new` | कमिट गरिएका trace हरूले 2025-11-25 लाई प्रमाणित गर्छन् (अघिको), 2026-07-28 (पछिको)र जानाजानी गरिएको fallback। |
| `test_fresh_captures_match_the_committed_traces` | नयाँ capture कमिट गरिएको trace सँग मिल्छ, त्यसैले wire मा भएको मौन परिवर्तनले CI विफल पार्छ। |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` को `float` प्यारामिटरले tool दर्ता गर्दा `InvalidSignature` त्रुटि उत्पन्न गर्छ। |
| `test_observer_refuses_legacy_without_sending_initialize` | आधुनिक अवलोकन असफल हुँदा पुरानो handshake चुपचाप सुरु हुँदैन। |
| `test_explicit_legacy_observer_lists_without_calling_tools` | छुट्टै पुरानो-version opt-in ले मिलाइएको revision अभिलेख गर्छ र tool नचलाइकन catalog पृष्ठ सूचीबद्ध गर्छ। |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 र 403 सफल compatibility अवलोकन होइनन्, त्रुटि नै रहन्छन्। |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | छोड्दा `--live` कुनै पनि network जडान वा आउटपुट फाइल बन्नुअघि नै विफल हुन्छ। |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | मिति भएका Learn capture हरूले जुलाईको wire-evidence gate पार गर्न सक्दैनन्। |

फोल्डर compile-जाँच गर्न, चलाउनुहोस् `python -m compileall -q .`.

फर्कनुहोस् [पाठको अवलोकन](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->