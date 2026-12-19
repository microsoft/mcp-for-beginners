# ترحيل نظير من نوفمبر باستخدام Python

> يستهدف هذا الدرس [مواصفة MCP بتاريخ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اختبر نظيري MCP القديم والجديد المجمدين، ولا تستخدم الإصدار 2025-11-25 إلا إذا سمحت
بذلك، وأثبت من حركة الاتصال أي إصدار تم تشغيله. اقرأ
[نظرة عامة على الدرس](../../README.md) أولاً.

## المتطلبات الأساسية والإعداد

استخدم Python 3.13.17. في هذا الدليل:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS/وLinux، فعّل باستخدام `source .venv/bin/activate` بدلاً من ذلك. الاعتماد الوحيد
المثبت هو MCP SDK 2.3.0. وتستخدم الاختبارات أيضًا `jsonschema`، التي تعتمد عليها SDK بالفعل
لتشغيلها باستخدام pytest، ثبّت `"pytest>=9.2.0,<10"` أيضًا.

## محتويات هذا المجلد

| الملف | الدور |
| --- | --- |
| `modern_peer.py` | الخادم الذي جرى ترحيله. `MCPServer` من SDK 2.3.0 يقدّم الإصدار 2026-07-28، وما زال يقبل مصافحة `initialize` . |
| `legacy_peer.py` | خادم مجمّد بإصدار 2025-11-25. `--discover-error` يختار طريقة استجابته `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`، أو `silent`. |
| `broken_peer.py` | نظير لا يستجيب مطلقًا (`--mode silent`) أو يكتب بيانات غير JSON (`--mode garbage`). |
| `auth_error_peer.py` | نظير صارم بإصدار 2026-07-28 يرفض الاستدعاءات بالرمز -32010 ما لم يتم تعيين `WEATHER_TOKEN=let-me-in` . `--guard-discover` ويرفض أيضًا الاختبار الاستكشافي. |
| `http_peer.py` | نظير محلي يستخدم Streamable HTTP ويجيب عن الاختبار الاستكشافي بالرمز 401 أو 403 أو استجابة 400 فارغة. للاختبارات فقط. |
| `frozen_wire.py` | مساعدات JSON-RPC من المكتبة القياسية للنظائر المجمدة. لا تستورد SDK، لذا لا يمكن لترقية تغيير بايتاتها. |
| `probe_client.py` | العميل: ناقل يسجل الاتصال، وسياسة الرجوع، و `prove_revision`. |
| `observe_learn.py` | اختيارية وصريحة `--live` ملاحظة لنقطة نهاية Learn العامة: استكشاف أو عرض قائمة كتالوج قديمة مختارة بشكل مستقل، وليس استدعاء أداة مطلقًا. |
| `traces/*.jsonl` | آثار الاتصال المحفوظة قبل التغيير وبعده وعند الرجوع. |
| `test_migration.py` | 25 اختبارًا دون اتصال، بما في ذلك تفسير الأدلة البعيدة المؤرخة. |

## التشغيل

جرّب كل نظير. مهلة الاختبار الاستكشافي الافتراضية هي 10 ثوانٍ، لأن
`MCPServer` قد يستغرق بدء تشغيله بضع ثوانٍ.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

الناتج المتوقع، بالترتيب:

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

يخرج الأمران الثاني والرابع بالرمز 1. أضف `--trace my-run.jsonl` إلى
أي أمر للاحتفاظ بأثر الاتصال بتنسيق JSON Lines.

لإعادة كتابة آثار الاتصال المحفوظة، شغّل `python -W error probe_client.py --record-traces`.
الناتج ثابت على مستوى البايت، لذا `git diff traces` يبقى فارغًا ما لم تغيّر SDK أو
نظيرٌ ما يُرسل عبر الاتصال.

تقارن [الملاحظة البعيدة](../../remote-observations/README.md) الاختيارية
بين النظائر المجمدة ونقطة نهاية عامة مؤرخة. تتطلب أوامر الشبكة فيها
`--live`؛ ولا يتصل أي من الاختبارات أدناه بهذه الخدمة.

## التحقق

```powershell
python -W error -m unittest -v test_migration
```

أو، إذا كان pytest مثبتًا، `python -m pytest -q`. توقّع
`Ran 25 tests` و `OK`. تستغرق
مجموعة الاختبارات نحو 20–60 ثانية، ويعود معظم ذلك إلى بدء عمليات النظائر. يعمل كل نظير
محليًا، لذا لا يحتاج إلى شبكة. تستخدم الاختبارات التي تنتظر نظيرًا صامتًا مهلة
مدتها 0.5 ثانية يمررها الاختبار، ولا تستخدم أيًا من الاختبارات النوم.

| الاختبار | ما الذي يثبته |
| --- | --- |
| `test_discover_success_runs_modern` | (أ) يختار A `DiscoverResult` الإصدار 2026-07-28، والطلب الوحيد قبل استخدام الأدوات هو `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ب) تُعاد محاولة `-32022` معرّف `data.supported` مرة واحدة بإصدار متوافق، ولا يُرسل مطلقًا `initialize`. ويُجرى الاختبار باستخدام نظير SDK والنظير الصارم. |
| `test_no_mutual_version_never_falls_back` | (ب) إن `-32022` دون إصدار مشترك ترفع `NoMutualVersionError`، ولا تلجأ إلى إصدار بديل. |
| `test_other_modern_errors_never_fall_back` | `-32020` و `-32021` يثبتان أن النظير حديث، لذا لا يؤديان مطلقًا إلى الرجوع إلى إصدار أقدم. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (ج) تؤدي الأخطاء -32601 و-32602 و-32000، وكذلك نتيجة «غير قابل للاكتشاف»، كلها إلى الرجوع، لذا لا تعتمد سياسة الرجوع على رمز خطأ واحد. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (د) يؤدي عدم تلقي رد خلال المهلة المحددة إلى الرجوع عند السماح بذلك، وإلا فيُرفض. |
| `test_dead_peer_fails_within_the_bound` | نظير لا يجيب عن الاختبار الاستكشافي ولا عن `initialize` يفشل ضمن الحد المحدد، ويبقى أثر الاتصال غير مثبت. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | يفشل الرجوع الصامت إلى إصدار أقدم: فالعميل الذي يشترط الإصدار 2026-07-28 يرفع `DowngradeRefusedError`، و `require_modern` يرفع `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` لا يرسل أي اختبار استكشافي. يعمل النظير القديم باستخدام `tools/call`، ثم ترفض SDK الرد، ويكشف حارس أثر الاتصال ذلك. |
| `test_permission_error_on_the_probe_never_falls_back` | لا يؤدي خطأ الصلاحيات -32010 أثناء الاختبار الاستكشافي مطلقًا إلى `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | يُعد رفض الاستدعاء إخفاقًا في العصر الحديث، وليس سببًا للرجوع إلى إصدار أقدم. وينجح الاستدعاء نفسه عند استخدام الرمز المميز. |
| `test_http_401_and_403_never_trigger_downgrade` | تؤدي استجابتَا HTTP 401 و403 للاختبار الاستكشافي إلى رفع `PermissionDeniedError` حتى عندما يكون الرجوع إلى إصدار أقدم مسموحًا. |
| `test_http_empty_400_falls_back_only_when_allowed` | تُعد استجابة HTTP 400 الفارغة دليلاً على دعم الإصدار القديم، لذا لا يحدث الرجوع إلا عند السماح به. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | يوثّق سبب تشدد سياسة المختبر: إذ تُجري SDK 2.3.0 `mode="auto"` الرجوع إلى إصدار أقدم عند تلقي 401 مجردة. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` يتحقق من الصحة وفقًا لما هو معلن في `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | حالة سلبية. يُرفض المحتوى المخالف للمخطط في كلا العصرين. |
| `test_unsupported_feature_is_reported_not_failed` | يُبلّغ عن غياب قدرة أو أداة على أنه `unsupported` ولا يُرسل أي شيء. |
| `test_committed_traces_prove_old_and_new` | تثبت آثار الاتصال المحفوظة الإصدار 2025-11-25 (قبل), 2026-07-28 (بعد)، إضافة إلى رجوع مقصود. |
| `test_fresh_captures_match_the_committed_traces` | تطابق عملية الالتقاط الجديدة أثر الاتصال المحفوظ، لذا يؤدي أي تغيير صامت في الاتصال إلى فشل CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` في `float` يؤدي أحد المعاملات إلى رفع `InvalidSignature` عند تسجيل الأداة. |
| `test_observer_refuses_legacy_without_sending_initialize` | لا تؤدي ملاحظة حديثة فاشلة مطلقًا إلى بدء مصافحة قديمة بصمت. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | يسجل خيار منفصل لتفعيل الإصدار القديم الإصدار المتفاوض عليه، ويسرد صفحة من الكتالوج من دون تنفيذ أداة. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | تظل استجابتَا HTTP 401 و403 خطأين، ولا تُعدّان ملاحظتين ناجحتين للتوافق. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | يؤدي حذف `--live` إلى الفشل قبل أي اتصال بالشبكة أو إنشاء ملف إخراج. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | لا يمكن لعمليات الالتقاط المؤرخة من Learn اجتياز بوابة أدلة الاتصال لشهر يوليو. |

للتحقق من إمكانية تجميع محتويات المجلد، شغّل `python -m compileall -q .`.

ارجع إلى [نظرة عامة على الدرس](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->