# Rust'ta eski eş alıştırması

> Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu Cargo projesi, dersin eski eş/modern eş alıştırmasını
resmî Rust SDK'sı `rmcp` 3.12.1 ile çalıştırır. Testler, sabitlenmiş Python eşlerini başlatır;
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)her rmcp yaşam döngüsü moduyla bağlanır ve
her JSON-RPC mesajını kaydeder. Hangi sürümün çalıştığını kanıtlar, sessiz
sürüm düşürme durumunda başarısız olur ve desteklenmeyen bir özelliği başarısız olandan farklı biçimde bildirir.
Önce [dersi](../../README.md) ve
[Rust geçiş kartını](../../cards/rust.md) okuyun.

## Ön koşullar

- Rust 1.100.1 (2024 edition, `rust-version = "1.100"`). Crate şu sürümleri sabitler:
  `rmcp = "=3.12.1"`, ayrıca `Cargo.lock` commit edilmiş durumdadır; bu nedenle her zaman şunu iletin:
  `--locked`.
- Python 3.13 `PATH` ile `python`. Eşler yalnızca standart kitaplığı kullanır,
  bu yüzden kurulacak bir şey yoktur. Başka bir yorumlayıcı kullanmak için `PYTHON`
  ortam değişkenini onun yoluna ayarlayın.

HTTP testleri, TLS olmadan rmcp'nin reqwest aktarımını kullanır; dolayısıyla derleme
bir C derleyicisine ihtiyaç duymaz. Windows GNU araç zincirinde
[Windows GNU araç zinciri notlarını](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
17. dersten izleyin.

## Testleri çalıştırma

Bu klasörden:

```powershell
cargo test --locked
```

Her test ikilisi için bir tane olmak üzere dört sonuç satırı bekleyin:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` yaklaşık 13 saniye sürer; çünkü `Auto` sessiz bir eşe yanıt vermesi için 10 saniye
bekler ve sonra geri dönüş yapar. Her başlatma bir zaman sınırı içinde çalışır,
bu yüzden bozuk bir eş testi takılmak yerine başarısız eder.

## Projede neler var

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) yardımcıları içerir. Bunlar
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` herhangi bir rmcp istemci aktarımını sarmalar ve her mesajı bir
    `Trace`dosyasına, Python izleriyle aynı `{"dir", "message"}` biçimde yazar.
  - `connect` şunu çağırır: `serve_with_lifecycle` içinde `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28'i seçmedikçe başarısız olur.
  - `prove_revision` ve `require_modern` yalnızca izden hangi
    sürümün çalıştığına karar verir.
  - `try_tool` ve `try_resources` şunu döndürür: `ok`, `unsupported`, ya da `failed`.
  - `check_output` şunu denetler: `structuredContent` araca ait
    `outputSchema`ile karşılaştırır. Şunları kapsar: `type`, `properties`, `required`, ve `items`,
    bu dersin aracı için yeterlidir. Üretimde tam kapsamlı bir JSON Schema doğrulayıcısı
    kullanın.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) nasıl olduğunu kapsar: `Discover` ve `Auto`
  bir sürümü seçer.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP yanıtlarını kapsar.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) desteklenmeyen ve başarısız
  sonuçlarıyla çıktı şemasını kapsar.

Eşler şunlardır:

| Eş | Davranış |
| --- | --- |
| `auth_error_peer.py` ile `WEATHER_TOKEN=let-me-in` | Sıkı 2026-07-28 sunucusu. Şunu reddeder: `initialize` ile `-32022`. Belirteç olmadan, `get_forecast` şunu döndürür: `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Yalnızca `tools` özelliğine sahip, sabitlenmiş 2025-11-25 sunucusu. `<reply>` nasıl yanıt vereceğini belirler: `server/discover`. |
| `broken_peer.py --mode silent` | İstekleri okur ve hiçbirine yanıt vermez. |
| `http_peer.py --discover-status <status>` | Yanıt veren, sabitlenmiş 2025-11-25 Streamable HTTP sunucusu: `server/discover` ile `<status>`. |

## Her testin kanıtladıkları

| Test | Kanıtladığı şey | Belirtim kuralı |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28'i seçer. Tel üzerindeki ileti `server/discover`, `tools/list`, `tools/call`şeklindedir; hiçbir `initialize`. `get_forecast` döndürür: `structuredContent` ile eşleşen `outputSchema`, ve `require_modern` izi kabul eder. | Çift dönemli bir istemci "**MUST** başka herhangi bir istek göndermeden önce `server/discover` ile yoklama yapmalıdır" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Şuna karşı: `-32601`, `-32602`, ve `-32000`, `Discover` yalnızca şunu gönderdikten sonra eşin hatasını döndürür: `server/discover`. `Auto` şunu gönderir: `initialize` 2025-11-25'te ve 2025-11-25'i seçer; ayrıca `refuse_downgrade` bunu yakalar. Bir `{}` sonucu her iki modu da şununla durdurur: `ExpectedInitResult`. Modern eşe karşı, `Auto` 2026-07-28'i de seçer. | "Geri dönüş **MUST NOT** belirli bir hata koduna bağlı olmalıdır" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Eski bir sunucuya karşı modern özelliklerle sınırlı bir istemci başarısız olur: "stdio'da istemciler **SHOULD** önce şunu göndermelidir: `server/discover` öngörülebilir şekilde başarısız olmak için; istemci daha sonra kullanıcıya uygulanabilir bir hata gösterir" ([sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | olmadan, `legacy_version`geri dönüş `initialize` 2026-07-28'i ister; ancak `ClientConfig` eski eş yine de 2025-11-25 yanıtını verir. | SDK davranışı. Bkz. [kart](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | İz koruması, araç çağrısı çalışmış olsa bile 2025-11-25 izini reddeder. Başarısız bir `Discover` kanıtlanmamış bir iz bırakır; koruma bunu da reddeder. | Aynı sürümleme kuralı: uygulanabilir bir hata gösterin, sessizce çalıştırmayın. |
| `silent_peers_are_bounded` | `Auto` 10 saniyelik sessizliğin ardından geri dönüş yapar. `Discover` kendi başına asla dönmez, bu nedenle çağıranın sınırı (burada 3 saniye) onu durdurur. Geri dönüş yaptıktan sonra `Auto` sınırsız biçimde şurada bekler: `initialize` kendi zaman sınırı yoktur; dolayısıyla yanıt vermeyen bir eş yalnızca çağıranın sınırıyla durdurulur (burada 13 saniye). | "makul bir zaman aşımı içinde yanıt vermeyen" bir eş eski kabul edilir ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Şuradaki 401 veya 403 yanıtı: `server/discover` her iki modu da durdurur; `WWW-Authenticate` şuradaki challenge ile: `auth_challenge()`. Hiçbiri şunu göndermez: `initialize`. | 401 ve 403 şuradan kaynaklanır: [yetkilendirme](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), sürümlemeden değil; bu nedenle dönem kanıtı sayılmazlar (ders politikası). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp boş bir 400 yanıtını şuna dönüştürür: `-32600`. `Discover` onu döndürür; `Auto` 2025-11-25'e geri dönüş yapar. | Çift dönemli bir istemci "**MAY** önce modern bir istek göndermeyi deneyerek sunucunun hangi dönemi uyguladığını saptayabilir. Şurada: `400 Bad Request`, istemci **SHOULD** geri dönüş yapmadan önce yanıt gövdesini incelemelidir" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Eski eşte şu özellik yoktur: `resources` özelliği ve şu `get_alerts` aracı. İkisi de `unsupported`durumundadır ve tel üzerinde `resources/list` yoktur, yalnızca bir `tools/call`vardır; `get_forecast`. | Her iki taraf da **MUST** "Yalnızca başarıyla anlaşmaya varılan özellikleri kullanın" ([2025-11-25 yaşam döngüsü](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Belirteç olmadan, `get_forecast` şunu döndürür: `-32010`. Sonuç `failed`şeklindedir; istemci 2026-07-28'de kalır ve hiçbir şey şunu göndermez: `initialize`, her iki modda da. | Dönemi yalnızca yoklama belirler. Başarısız bir çağrı, araştırmanın başarısız olmasıdır (ders politikası). |
| `a_guarded_discover_fails_both_modes` | Eş şunu reddettiğinde: `server/discover` ile `-32010`, `Discover` şunu döndürür: `-32010`. `Auto` bunu eski sürüm olarak değerlendirir, şunu gönderir: `initialize`ve şunu döndürür: `LegacyFallbackFailed` ile `-32010` ve katı eşin `-32022`. | Tanınan bir modern hata dışındaki her şey "eski bir sunucuyu tanımlar" ([sürümleme](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Dersin politikası izin hatasında geri dönüş yapmaz; Rust'ta bunun için şunu kullanın: `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | ile `--bad-output`, rmcp'nin `call_tool` hatalı olanı döndürür `structuredContent` başarı olarak. `try_tool` şunu bildirir: `failed`, her iki dönemde de. | "Sunucular **MUST** bu şemaya uygun yapılandırılmış sonuçlar sağlamalıdır. İstemciler **SHOULD** yapılandırılmış sonuçları bu şemaya göre doğrulamalıdır" ([araçlar](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Şuradaki iki birim testi: `src/lib.rs` şunları denetler: `check_output` ve şunun
`prove_revision` 2026-07-28 sürümü olmadan gönderilen bir isteği işaretlediğini `_meta` .

## rmcp ne yapar, ne yapmaz

Bu davranışları rmcp 3.12.1'de gözlemledik. Kaynak satırları şurada:
[Rust geçiş kartı](../../cards/rust.md).

- `Discover` asla geri dönüş yapmaz. Eşin hatasını döndürür ve kendi
  zaman aşımı yoktur.
- `Auto` Yoklama isteğine verilen her JSON-RPC hatasında geri dönüş yapar; modern
  hatalar `-32022`, `-32021`ve `-32020`hariç. Testler bunu şunlar için gösterir: `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)ve `-32010`. Ayrıca
  10 saniyelik sessizliğin ardından da geri dönüş yapar. Bu zaman aşımı yapılandırılamaz.
- Şuna geri dönüş yaptıktan sonra: `Auto` , `initialize` isteğinin zaman aşımı yoktur. Sarmalayın:
  başlatmayı `tokio::time::timeout` her iki modda da.
- Şu olmayan bir başarı yanıtı: `DiscoverResult`örneğin `{}`, her iki modu da durdurur
  şununla: `ExpectedInitResult`. Dersin stdio tablosu bu yanıtı
  eski sürüm olarak sınıflandırır; dolayısıyla `Auto` dersin izin verdiği durumda geri dönüş yapmaz.
- HTTP üzerinden 401 veya 403 bir aktarım hatası olarak kalır; bu nedenle `Auto` sürümü
  düşürmez. `auth_challenge()` şunu döndürür: `WWW-Authenticate` değeri her ikisi için de; ancak
  şu `is_authorization_required()` yalnızca 401 için geçerlidir. `true` .
- rmcp şunu doğrulamaz: `structuredContent` şuna göre `outputSchema` şuradaki
  istemcide. Bunu kendiniz doğrulayın; `try_tool` da bunu yapar.

## DOĞRULANMADI

- **Diğer platformlar.** Testleri yalnızca şu araç zinciriyle Windows üzerinde çalıştırdık:
  `x86_64-pc-windows-gnu` . Linux, macOS ve MSVC derlemeleri
  çalıştırılmadı.
- **Biçimlendirme ve lint denetimleri.** `rustfmt` ve `clippy` doğrulama araç zincirinde yüklü değildi; bu nedenle
  ve `cargo fmt --check` çalıştırılmadı. `cargo clippy` ve
  çalıştırılmadı.
- **Kapsanmayanlar.** Testler şunları kapsamıyor: `-32022` yeniden deneme,
  `-32020` veya `-32021` yoklama sırasında, MRTR `input_required` turları ya da
  Tasks uzantısı. Bu dersteki sabitlenmiş eşlerin hiçbiri bu yanıtları üretmez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->