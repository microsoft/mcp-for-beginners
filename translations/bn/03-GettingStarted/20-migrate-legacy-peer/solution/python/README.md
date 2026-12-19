# Python-এ November peer মাইগ্রেট করুন

> এই পাঠে লক্ষ্য করা হয়েছে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

পুরোনো ও নতুন MCP peer-কে স্থিরভাবে পরীক্ষা করুন, অনুমতি দিলেই কেবল 2025-11-25-এ ফিরে যান
এবং wire থেকে প্রমাণ করুন কোন revision চলেছে। প্রথমে পড়ুন
[পাঠের সারসংক্ষেপ](../../README.md) ।

## পূর্বশর্ত ও সেটআপ

Python 3.13.17 ব্যবহার করুন। এই ডিরেক্টরিতে:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-এ/Linux-এ, চালু করুন `source .venv/bin/activate` এর পরিবর্তে। একমাত্র
পিন হলো MCP SDK 2.3.0। পরীক্ষাগুলোতে আরও ব্যবহৃত হয়েছে `jsonschema`, যা SDK-র নির্ভরতাতালিকায় আগে থেকেই
রয়েছে। pytest দিয়ে চালাতে চাইলে এটিও ইনস্টল করুন `"pytest>=9.2.0,<10"` ।

## এই ফোল্ডারে যা আছে

| ফাইল | ভূমিকা |
| --- | --- |
| `modern_peer.py` | মাইগ্রেট করা সার্ভার। `MCPServer` SDK 2.3.0 থেকে 2026-07-28 পরিবেশন করে এবং এখনও একটি `initialize` হ্যান্ডশেক গ্রহণ করে। |
| `legacy_peer.py` | 2025-11-25-এ স্থির করা সার্ভার। `--discover-error` এটি কীভাবে উত্তর দেবে তা বেছে নেয় `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, অথবা `silent`. |
| `broken_peer.py` | এমন একটি peer, যে কখনও উত্তর দেয় না (`--mode silent`) বা অ-JSON লেখে (`--mode garbage`). |
| `auth_error_peer.py` | একটি কঠোর 2026-07-28 peer, যা -32010 দিয়ে কল প্রত্যাখ্যান করে, যদি না `WEATHER_TOKEN=let-me-in` সেট করা থাকে। `--guard-discover` এটিও প্রোব প্রত্যাখ্যান করে। |
| `http_peer.py` | একটি স্থানীয় Streamable HTTP peer, যা প্রোবের উত্তরে 401, 403 বা খালি 400 দেয়। শুধু পরীক্ষার জন্য। |
| `frozen_wire.py` | স্থির peer-গুলোর জন্য স্ট্যান্ডার্ড লাইব্রেরির JSON-RPC সহায়ক। এগুলো SDK ইমপোর্ট করে না, তাই আপগ্রেডে এদের বাইট বদলাতে পারে না। |
| `probe_client.py` | ক্লায়েন্ট: একটি রেকর্ডিং ট্রান্সপোর্ট, ফ্যালব্যাক নীতি এবং `prove_revision`. |
| `observe_learn.py` | ঐচ্ছিক, সুস্পষ্ট `--live` সর্বজনীন Learn endpoint পর্যবেক্ষণ: discovery অথবা স্বাধীনভাবে বেছে নেওয়া legacy catalog তালিকা; কখনও tool কল নয়। |
| `traces/*.jsonl` | কমিট করা আগের, পরের এবং ফ্যালব্যাক ট্রেস। |
| `test_migration.py` | তারিখযুক্ত দূরবর্তী প্রমাণের ব্যাখ্যাসহ ২৫টি অফলাইন পরীক্ষা। |

## চালান

প্রতিটি peer পরীক্ষা করে দেখুন। ডিফল্ট প্রোব টাইমআউট ১০ সেকেন্ড, কারণ একটি ঠান্ডা
`MCPServer` চালু হতে কয়েক সেকেন্ড লাগতে পারে।

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

প্রত্যাশিত আউটপুট, ক্রমানুসারে:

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

দ্বিতীয় ও চতুর্থ কমান্ড 1 কোড দিয়ে প্রস্থান করে। যোগ করুন `--trace my-run.jsonl` যেকোনো কমান্ডের সঙ্গে
যাতে তার JSON Lines ট্রেস রাখা হয়।

কমিট করা ট্রেসগুলো নতুন করে লিখতে চালান `python -W error probe_client.py --record-traces`.
আউটপুট বাইট-স্থিতিশীল, তাই `git diff traces` SDK বা কোনো
peer wire-এ পাঠানো বিষয়বস্তু না বদলালে এটি খালিই থাকে।

ঐচ্ছিক [দূরবর্তী পর্যবেক্ষণ](../../remote-observations/README.md) তুলনা করে
স্থির peer-গুলোর সঙ্গে তারিখযুক্ত একটি সর্বজনীন endpoint-কে। এর নেটওয়ার্ক কমান্ডগুলোর জন্য প্রয়োজন
`--live`; নিচের কোনো পরীক্ষাই ওই পরিষেবার সঙ্গে যোগাযোগ করে না।

## যাচাই করুন

```powershell
python -W error -m unittest -v test_migration
```

অথবা, pytest ইনস্টল করা থাকলে, `python -m pytest -q`। প্রত্যাশা করুন
`Ran 25 tests` এবং `OK`।
সুইটটি চালাতে প্রায় ২০–৬০ সেকেন্ড লাগে, যার বেশিরভাগই peer প্রক্রিয়া চালু করতে ব্যয় হয়। প্রতিটি peer
স্থানীয়ভাবে চলে, তাই নেটওয়ার্কের প্রয়োজন হয় না। নীরব peer-এর জন্য অপেক্ষা করা পরীক্ষাগুলোতে
পরীক্ষা নিজে সরবরাহ করা ০.৫-সেকেন্ডের টাইমআউট ব্যবহার হয়; কোনো sleep নেই।

| পরীক্ষা | এটি কী প্রমাণ করে |
| --- | --- |
| `test_discover_success_runs_modern` | (ক) একটি `DiscoverResult` 2026-07-28 বেছে নেয়, এবং tool ব্যবহারের আগে একমাত্র অনুরোধটি হলো `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (খ) শনাক্ত করা `-32022` একটি `data.supported` পারস্পরিক সংস্করণে একবার পুনরায় চেষ্টা করে এবং কখনও পাঠায় না `initialize`। এটি SDK peer এবং কঠোর peer—দুটোর বিরুদ্ধেই চলে। |
| `test_no_mutual_version_never_falls_back` | (খ) একটি `-32022` যার কোনো পারস্পরিক সংস্করণ নেই, সেটি ত্রুটি তোলে `NoMutualVersionError`, ফ্যালব্যাকে যায় না। |
| `test_other_modern_errors_never_fall_back` | `-32020` এবং `-32021` প্রমাণ করে যে peer আধুনিক; তাই এগুলো কখনও ফ্যালব্যাক ঘটায় না। |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (গ) -32601, -32602, -32000 এবং একটি non-discover ফল—সব ক্ষেত্রেই ফ্যালব্যাক হয়, তাই ফ্যালব্যাক কোনো একটি error code-এর ওপর নির্ভরশীল নয়। |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (ঘ) সন্নিবেশিত টাইমআউটের মধ্যে কোনো উত্তর না এলে অনুমতি থাকলে ফ্যালব্যাক হয়, অন্যথায় তা প্রত্যাখ্যান করা হয়। |
| `test_dead_peer_fails_within_the_bound` | যে peer প্রোবের উত্তরও দেয় না, এমনকি `initialize` ও দেয় না, সেটি নির্ধারিত সময়সীমার মধ্যে ব্যর্থ হয়, এবং ট্রেসটি অপ্রমাণিতই থাকে। |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | নীরবে downgrade করা ব্যর্থ হয়: 2026-07-28 আবশ্যক এমন ক্লায়েন্ট ত্রুটি তোলে `DowngradeRefusedError`, এবং `require_modern` ত্রুটি তোলে `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` কোনো প্রোব পাঠায় না। পুরোনো peer চলে `tools/call`, এরপর SDK উত্তরটি প্রত্যাখ্যান করে, এবং ট্রেস গার্ড এটি শনাক্ত করে। |
| `test_permission_error_on_the_probe_never_falls_back` | প্রোবে -32010 অনুমতি-সংক্রান্ত ত্রুটি কখনও `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | ঘটায় না। আধুনিক যুগে প্রত্যাখ্যাত কল একটি ব্যর্থতা, downgrade করার কারণ নয়। টোকেন থাকলে একই কল সফল হয়। |
| `test_http_401_and_403_never_trigger_downgrade` | প্রোবের সময় HTTP 401 ও 403 ত্রুটি তোলে `PermissionDeniedError` legacy অনুমোদিত থাকলেও। |
| `test_http_empty_400_falls_back_only_when_allowed` | খালি HTTP 400 হলো legacy-র প্রমাণ, তাই অনুমতি থাকলেই কেবল ফ্যালব্যাক হয়। |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | ল্যাবের নীতি কেন আরও কঠোর, তা নথিভুক্ত করে: SDK 2.3.0 `mode="auto"` সাধারণ 401 পেলেই downgrade করে। |
| `test_structured_content_matches_the_output_schema` | `structuredContent` বিজ্ঞাপিত `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | এর সঙ্গে যাচাই করে। নেতিবাচক ক্ষেত্র। স্কিমা ভঙ্গ করে এমন বিষয়বস্তু উভয় যুগেই প্রত্যাখ্যাত হয়। |
| `test_unsupported_feature_is_reported_not_failed` | কোনো capability বা tool অনুপস্থিত থাকলে তা জানানো হয় `unsupported` এবং কিছুই পাঠানো হয় না। |
| `test_committed_traces_prove_old_and_new` | কমিট করা ট্রেসগুলো 2025-11-25-কে প্রমাণ করে (আগের), 2026-07-28 (পরের)এবং একটি ইচ্ছাকৃত ফ্যালব্যাকসহ। |
| `test_fresh_captures_match_the_committed_traces` | নতুন ক্যাপচার কমিট করা ট্রেসের সঙ্গে মেলে, তাই wire-এ নীরব পরিবর্তন হলেও CI ব্যর্থ হয়। |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` একটি `float` প্যারামিটার নিবন্ধনের সময় ত্রুটি তোলে `InvalidSignature` । |
| `test_observer_refuses_legacy_without_sending_initialize` | আধুনিক পর্যবেক্ষণ ব্যর্থ হলে নীরবে legacy হ্যান্ডশেক শুরু হয় না। |
| `test_explicit_legacy_observer_lists_without_calling_tools` | আলাদা legacy opt-in সমঝোতাকৃত revision রেকর্ড করে এবং tool চালানো ছাড়াই catalog-এর একটি পৃষ্ঠা তালিকাভুক্ত করে। |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ও 403 সফল সামঞ্জস্য-পর্যবেক্ষণ নয়, ত্রুটি হিসেবেই থাকে। |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | বাদ দিলে `--live` কোনো নেটওয়ার্ক সংযোগ বা আউটপুট ফাইল তৈরির আগেই ব্যর্থ হয়। |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | তারিখযুক্ত Learn ক্যাপচারগুলো July wire-evidence gate পাস করতে পারে না। |

ফোল্ডারটির compile-check করতে চালান `python -m compileall -q .`.

ফিরে যান [পাঠের সারসংক্ষেপ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->