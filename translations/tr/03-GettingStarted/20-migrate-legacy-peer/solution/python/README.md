# Kasım tarihli bir eşle Python'da geçiş yapın

> Bu ders şu hedefi alır [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dondurulmuş eski ve yeni MCP eşlerini yoklayın, yalnızca izin verdiğinizde 2025-11-25'e geri dönün
bunu ve hangi sürümün çalıştığını kablodan kanıtlayın. Önce
[ders özetini](../../README.md) okuyun.

## Önkoşullar ve kurulum

Python 3.13.17 kullanın. Bu dizinde:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS'ta/Linux'ta, şu komutla etkinleştirin `source .venv/bin/activate` yerine. Tek
sabitleme MCP SDK 2.3.0'dır. Testler ayrıca `jsonschema`kullanır; bu, SDK'nın zaten
bağımlı olduğu bir pakettir. Bunları pytest ile çalıştırmak için `"pytest>=9.2.0,<10"` da yükleyin.

## Bu klasörde neler var

| Dosya | Rol |
| --- | --- |
| `modern_peer.py` | Taşınan sunucu. `MCPServer` SDK 2.3.0'dan, 2026-07-28 sürümünü sunar ve yine de bir `initialize` el sıkışmasını kabul eder. |
| `legacy_peer.py` | Dondurulmuş 2025-11-25 sunucusu. `--discover-error` nasıl yanıt vereceğini belirler `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, veya `silent`. |
| `broken_peer.py` | Hiç yanıt vermeyen bir eş (`--mode silent`) ya da JSON olmayan veri yazan (`--mode garbage`). |
| `auth_error_peer.py` | Katı bir 2026-07-28 eşi; çağrıları -32010 ile reddeder, şu ayarlanmadıkça `WEATHER_TOKEN=let-me-in` ayarlanır. `--guard-discover` yoklamayı da reddeder. |
| `http_peer.py` | Yoklamaya 401, 403 veya boş bir 400 ile yanıt veren yerel Streamable HTTP eşi. Yalnızca testler için. |
| `frozen_wire.py` | Dondurulmuş eşler için standart kitaplıktan JSON-RPC yardımcıları. SDK'yı içe aktarmazlar; dolayısıyla yükseltme baytlarını değiştiremez. |
| `probe_client.py` | İstemci: kayıt yapan bir aktarım, geri dönüş politikası ve `prove_revision`. |
| `observe_learn.py` | İsteğe bağlı, açık `--live` herkese açık Learn uç noktasını gözlemleme: keşif ya da bağımsız olarak seçilmiş eski katalog listelemesi; hiçbir zaman bir araç çağrısı değil. |
| `traces/*.jsonl` | Önceki, sonraki ve geri dönüş için kaydedilmiş izler. |
| `test_migration.py` | Tarihli uzak kanıtın yorumlanması da dahil 25 çevrimdışı test. |

## Çalıştır

Her eşi deneyin. Varsayılan yoklama zaman aşımı 10 saniyedir; çünkü soğuk
`MCPServer` başlatılması birkaç saniye sürebilir.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Beklenen çıktı, sırasıyla:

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

İkinci ve dördüncü komutlar 1 çıkış koduyla sonlanır. Ekleyin `--trace my-run.jsonl` herhangi bir komuta
JSON Lines izini korumak için.

Kaydedilmiş izleri yeniden yazmak için şunu çalıştırın `python -W error probe_client.py --record-traces`.
Çıktı bayt düzeyinde kararlı olduğundan, `git diff traces` SDK veya bir
eş kablo üzerinden gönderilenleri değiştirmedikçe boş kalır.

İsteğe bağlı [uzaktan gözlem](../../remote-observations/README.md) karşılaştırır
dondurulmuş eşleri tarihli bir herkese açık uç noktayla. Ağ komutları
`--live`gerektirir; aşağıdaki testlerin hiçbiri bu hizmetle iletişim kurmaz.

## Doğrulayın

```powershell
python -W error -m unittest -v test_migration
```

Veya pytest kuruluysa, `python -m pytest -q`. Şunu bekleyin
`Ran 25 tests` ve `OK`.
Test paketi yaklaşık 20–60 saniye sürer; bunun çoğu eş süreçlerini başlatmaya harcanır. Her eş
yerel olarak çalışır, bu nedenle ağ gerekmez. Sessiz bir eşi bekleyen testler
testin sağladığı 0,5 saniyelik zaman aşımını kullanır ve hiç uykuya geçmez.

| Test | Kanıtladığı şey |
| --- | --- |
| `test_discover_success_runs_modern` | (bir) Bir `DiscoverResult` 2026-07-28'i seçer ve araç kullanımdan önceki tek istek `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Tanınan bir `-32022` ile `data.supported` karşılıklı bir sürümde bir kez yeniden dener ve hiçbir zaman göndermez `initialize`. SDK eşi ve katı eş üzerinde çalışır. |
| `test_no_mutual_version_never_falls_back` | (b) Bir `-32022` karşılıklı sürüm olmadığında hata verir `NoMutualVersionError`, geri dönüş yapmaz. |
| `test_other_modern_errors_never_fall_back` | `-32020` ve `-32021` eşin modern olduğunu kanıtlar; bu nedenle hiçbir zaman geri dönüşü tetiklemezler. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ve keşif sonucu olmayan bir yanıtın tümü geri dönüşe yol açar; dolayısıyla geri dönüş tek bir hata koduna bağlı değildir. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Eklenen zaman aşımı içinde yanıt gelmezse, izin verildiğinde geri dönüş yapılır; aksi takdirde reddedilir. |
| `test_dead_peer_fails_within_the_bound` | Ne yoklamaya ne de `initialize` yanıt veren bir eş, süre sınırı içinde başarısız olur ve iz kanıtlanmamış olarak kalır. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Sessiz düşürme başarısız olur: 2026-07-28'i gerektiren istemci hata verir `DowngradeRefusedError`, ve `require_modern` hata verir `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` hiç yoklama göndermez. Eski eş `tools/call`çalıştırılır, SDK ardından yanıtı reddeder ve iz koruması bunu işaretler. |
| `test_permission_error_on_the_probe_never_falls_back` | Yoklamadaki -32010 izin hatası hiçbir zaman tetiklemez `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Reddedilen çağrı modern dönemde bir başarısızlıktır; sürümü düşürme nedeni değildir. Belirteçle aynı çağrı başarılı olur. |
| `test_http_401_and_403_never_trigger_downgrade` | Yoklamadaki HTTP 401 ve 403 hata verir `PermissionDeniedError` eski sürüme izin verilse bile. |
| `test_http_empty_400_falls_back_only_when_allowed` | Boş bir HTTP 400 eski sürüm kanıtıdır; bu nedenle yalnızca izin verildiğinde geri dönüş yapar. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Laboratuvarın politikasının neden daha katı olduğunu belgeler: SDK 2.3.0 `mode="auto"` yalın bir 401'de sürümü düşürür. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` duyurulanı doğrular `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Olumsuz durum. Şemayı bozan içerik her iki dönemde de reddedilir. |
| `test_unsupported_feature_is_reported_not_failed` | Eksik bir yetenek veya araç şu şekilde bildirilir `unsupported` ve hiçbir şey gönderilmez. |
| `test_committed_traces_prove_old_and_new` | Kaydedilmiş izler 2025-11-25'in kanıtını sunar (öncesinde), 2026-07-28 (sonrasında), ve kasıtlı bir geri dönüş. |
| `test_fresh_captures_match_the_committed_traces` | Yeni bir yakalama kaydedilmiş izle aynıdır; böylece kablodaki sessiz bir değişiklik CI'ı başarısız kılar. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` bir `float` parametresi hata verir `InvalidSignature` aracı kaydettiğinizde. |
| `test_observer_refuses_legacy_without_sending_initialize` | Başarısız bir modern gözlem, eski el sıkışmasını sessizce başlatmaz. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Ayrı bir eski sürüm etkinleştirmesi, anlaşmaya varılan sürümü kaydeder ve araç yürütmeden bir katalog sayfasını listeler. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ve 403, başarılı uyumluluk gözlemleri değil, hata olarak kalır. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Atlanması `--live` herhangi bir ağ bağlantısı veya çıktı dosyası olmadan önce başarısız olur. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Tarihli Learn yakalamaları Temmuz ayındaki kablo kanıtı eşiğini geçemez. |

Klasörün derleme denetimini yapmak için şunu çalıştırın `python -m compileall -q .`.

Şuraya dönün [ders özetine](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->