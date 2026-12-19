# הסבת עמית MCP מנובמבר ב-Python

> השיעור הזה מיועד למפרט [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

בדקו עמיתי MCP ישנים וחדשים שהוקפאו, וחזרו לגרסה
2025-11-25 רק אם מתירים זאת, והוכיחו מתוך התעבורה איזו גרסה הופעלה. קראו תחילה את
[סקירת השיעור](../../README.md) .

## דרישות מוקדמות והגדרה

השתמשו ב-Python 3.13.17. בספרייה הזו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/וב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת. התלות היחידה
המקובעת היא MCP SDK 2.3.0. הבדיקות משתמשות גם ב- `jsonschema`, שה-SDK כבר
תלוי בו. כדי להריץ אותן עם pytest, התקינו גם את `"pytest>=9.2.0,<10"` זה.

## מה יש בתיקייה הזו

| קובץ | תפקיד |
| --- | --- |
| `modern_peer.py` | השרת שעבר הסבה. `MCPServer` מגיש מ-SDK 2.3.0 את 2026-07-28 ועדיין מקבל לחיצת יד מסוג `initialize` . |
| `legacy_peer.py` | שרת 2025-11-25 שהוקפא. `--discover-error` קובע כיצד הוא משיב `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, או `silent`. |
| `broken_peer.py` | עמית שאינו משיב לעולם (`--mode silent`) או כותב תוכן שאינו JSON (`--mode garbage`). |
| `auth_error_peer.py` | עמית קפדני מסוג 2026-07-28 שמסרב לקריאות עם -32010 אלא אם `WEATHER_TOKEN=let-me-in` מוגדר. `--guard-discover` מסרב גם לבדיקה. |
| `http_peer.py` | עמית Streamable HTTP מקומי שמשיב לבדיקה ב-401, ב-403 או ב-400 ריק. לבדיקות בלבד. |
| `frozen_wire.py` | עזרי JSON-RPC מהספרייה הסטנדרטית לעמיתים שהוקפאו. הם אינם מייבאים את ה-SDK, ולכן שדרוג לא יכול לשנות את הבתים שהם שולחים. |
| `probe_client.py` | הלקוח: תעבורה מתעדת, מדיניות חזרה לאחור ו- `prove_revision`. |
| `observe_learn.py` | תצפית אופציונלית ומפורשת `--live` על נקודת הקצה הציבורית של Learn: גילוי או רישום קטלוג מדור קודם שנבחר בנפרד, לעולם לא קריאה לכלי. |
| `traces/*.jsonl` | עקבות שנשמרו עבור לפני, אחרי וחזרה לאחור. |
| `test_migration.py` | 25 בדיקות לא מקוונות, כולל פרשנות של ראיות מרוחקות מתוארכות. |

## הרצה

נסו כל עמית. ברירת המחדל של פסק הזמן לבדיקה היא 10 שניות, כי תהליך קר
`MCPServer` עשוי להימשך כמה שניות עד שיעלה.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

הפלט הצפוי, לפי הסדר:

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

הפקודות השנייה והרביעית מסתיימות בקוד 1. הוסיפו את `--trace my-run.jsonl` לכל פקודה
כדי לשמור את עקבת שורות ה-JSON שלה.

כדי לשכתב את העקבות שנשמרו, הריצו `python -W error probe_client.py --record-traces`.
הפלט זהה ברמת הבתים, ולכן `git diff traces` נותר ריק אלא אם ה-SDK או עמית
משנים את התעבורה.

התצפית [המרוחקת](../../remote-observations/README.md) משווה בין
העמיתים שהוקפאו לבין נקודת קצה ציבורית מתוארכת. פקודות הרשת שלה דורשות
`--live`; אף אחת מהבדיקות שלהלן אינה פונה לשירות הזה.

## אימות

```powershell
python -W error -m unittest -v test_migration
```

או, אם pytest מותקן, `python -m pytest -q`. צפו ל-
`Ran 25 tests` ול- `OK`. ה
חבילה נמשכת כ-20–60 שניות, בעיקר בגלל הפעלת תהליכי העמיתים. כל עמית
פועל מקומית, ולכן אין צורך ברשת. בדיקות שממתינות לעמית שאינו משיב משתמשות בפסק זמן של
0.5 שניות שמועבר לבדיקה, ואין המתנות יזומות.

| בדיקה | מה היא מוכיחה |
| --- | --- |
| `test_discover_success_runs_modern` | (א) עמית `DiscoverResult` בוחר ב-2026-07-28, והבקשה היחידה לפני השימוש בכלי היא `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (ב) תשובה מזוהה `-32022` עם `data.supported` מנסה שוב פעם אחת בגרסה משותפת ולעולם אינו שולח `initialize`. הבדיקה פועלת מול עמית ה-SDK ומול העמית הקפדני. |
| `test_no_mutual_version_never_falls_back` | (ב) לקוח `-32022` ללא גרסה משותפת מעלה `NoMutualVersionError`, ולא מבצע חזרה לאחור. |
| `test_other_modern_errors_never_fall_back` | `-32020` ו- `-32021` מוכיחים שהעמית מודרני, ולכן לעולם אינם מפעילים חזרה לאחור. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (ג) ‎-32601, ‎-32602, ‎-32000 ותוצאה שאינה תוצאת גילוי מובילים כולם לחזרה לאחור, כך שהחזרה לאחור אינה תלויה בקוד שגיאה יחיד. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (ד) היעדר תשובה עד לפסק הזמן שהוזן מוביל לחזרה לאחור כשהיא מותרת, ולסירוב אחרת. |
| `test_dead_peer_fails_within_the_bound` | עמית שאינו משיב לבדיקה וגם לא ל- `initialize` נכשל בתוך מגבלת הזמן, והעקבה נותרת ללא הוכחה. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | הורדה שקטה לגרסה ישנה נכשלת: לקוח שדורש את 2026-07-28 מעלה `DowngradeRefusedError`, וגם `require_modern` מעלה `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` אינו שולח בדיקה. העמית הישן מריץ את `tools/call`, ה-SDK דוחה אז את התשובה, ושומר העקבות מזהה זאת. |
| `test_permission_error_on_the_probe_never_falls_back` | שגיאת הרשאה -32010 בבדיקה לעולם אינה מפעילה `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | קריאה שנדחתה היא כישלון בעידן המודרני, ולא סיבה לעבור לגרסה ישנה. עם האסימון, אותה קריאה מצליחה. |
| `test_http_401_and_403_never_trigger_downgrade` | תשובות HTTP 401 ו-403 לבדיקה מעלות `PermissionDeniedError` גם כאשר מותר להשתמש בגרסה הישנה. |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 ריק הוא ראיה לגרסה ישנה, ולכן מתבצעת חזרה לאחור רק כשהיא מותרת. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | מתעד מדוע המדיניות במעבדה קפדנית יותר: SDK 2.3.0 `mode="auto"` עובר לגרסה ישנה בעקבות 401 ללא פרטים נוספים. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` מאמת מול הערך המפורסם של `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | מקרה שלילי. תוכן שאינו תואם לסכמה נדחה בשני העידנים. |
| `test_unsupported_feature_is_reported_not_failed` | יכולת או כלי חסרים מדווחים בתור `unsupported` ואינם שולחים דבר. |
| `test_committed_traces_prove_old_and_new` | העקבות שנשמרו מוכיחות את 2025-11-25 (לפני), 2026-07-28 (אחרי), וכן חזרה מכוונת לגרסה ישנה. |
| `test_fresh_captures_match_the_committed_traces` | לכידה חדשה זהה לעקבה שנשמרה, ולכן שינוי שקט בתעבורה מכשיל את CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` ב- `float` פרמטר גורם להעלאת `InvalidSignature` בעת רישום הכלי. |
| `test_observer_refuses_legacy_without_sending_initialize` | תצפית מודרנית שנכשלה לעולם אינה מתחילה בשקט לחיצת יד לגרסה ישנה. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | הצטרפות נפרדת לגרסה הישנה מתעדת את הגרסה שנקבעה ומציגה דף קטלוג בלי להפעיל כלים. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ו-403 נשארים שגיאות, ולא נחשבים לתצפיות תאימות מוצלחות. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | השמטת `--live` נכשלת לפני כל חיבור לרשת או יצירת קובץ פלט. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | לכידות Learn המתוארכות אינן יכולות לעבור את סף הראיות לתעבורה של יולי. |

כדי לבדוק שהקוד בתיקייה מתקמפל, הריצו `python -m compileall -q .`.

חזרה אל [סקירת השיעור](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->