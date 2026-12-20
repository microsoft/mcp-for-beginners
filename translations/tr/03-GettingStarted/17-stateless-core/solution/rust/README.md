# Rust'ta durum bilgisi olmayan çekirdek

> Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Keşif, çağrı başına meta veriler, açık tanıtıcılar ve kopyalar arası
resmi Rust SDK'siyle yetkilendirmeyi öğrenin (`rmcp`). Çalıştırmadan önce
[dersi ve yalnızca yerel kimlik uyarısını](../../README.md) HTTP'yi çalıştırmadan önce
modu. Bu port, Python,
TypeScript ve C# çözümleriyle aynı araçlara, tel davranışına ve testlere sahiptir.

## Ön koşullar ve kurulum

Rust 1.100.1 (edition 2024'ü `rust-version = "1.100"`)kullanın. Crate,
`rmcp = "=3.12.1"`; `Cargo.lock` sabitlenmiştir; bu nedenle her zaman `--locked`iletin. Bu
dizinde:

```powershell
cargo build --locked
```

İstemciyi çalıştırmadan önce derleyin: kardeş `server` ikili dosyasını
aynı `target` klasörden başlatır. Python 3.13.17 ve `mcp==2.3.0` yalnızca
içindeki ortak protokol testleri için gereklidir: [Doğrula](#verify).

## Çalıştır

```powershell
cargo run --locked --quiet --bin client
```

Beklenen çıktı:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP için bu sunucuyu çalışır durumda tutun. Sunucu şunu yazdırır
`{"url":"http://127.0.0.1:8017/mcp"}`; geçici bir bağlantı noktası için `--port 0` kullanın.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Başka bir terminalde:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Aynı satırları bekleyin; ancak `Created on A; continued on B` (sıra
tersine çevrilebilir). Sunucuyu Ctrl+C ile durdurun.

## Doğrula

Bunları bu klasörden, `cargo build --locked`sonrasında çalıştırın. macOS veya Linux'ta,
kullanın `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Şunları bekleyin: `4 passed` (birim) ve `2 passed` (`tests/wire.rs`) Cargo'dan; beş
başarılı protokol testi, bir başarılı döküm testi, (dokuz tel adımı)ve iki
listelenen araç. Sonuç `tools/call` bir `basket_id` ve
`"replica": "stdio"`.

Python test düzeneklerini derlenmiş ikili dosyaya yönlendirin, `cargo run`öğesine değil. Her test düzeneği
her yanıt için 15 saniye bekler ve soğuk bir `cargo run` derleme süresi de bu
bekleme süresine dahildir.

## rmcp burada ne yapar, ne yapmaz

rmcp 3.12.1, bu örnekte ek kod yazmadan şunları sağlar:

- `server/discover` ve istek başına `_meta` denetimleri. Desteklenmeyen bir sürüm
  döndürür `-32022`; eksik meta veriler `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`önbellek ipucu alanlarını ve `Mcp-Method`/`Mcp-Name`
  başlık doğrulamasını döndürür. (`-32020`).
- İstemci yaşam döngüsünü, istek başına meta verileri,
  `RunningService::call_tool`içindeki MRTR turlarını ve standart HTTP başlıklarını.
- Geri döngü `Host` ve `Origin` denetimleri; yalnızca `localhost` ve `127.0.0.1` kaynaklarına
  HTTP kullanan bağlantılara izin verilir.

Bu örnek şunları uygular:

- **Araç sıralaması.** `ToolRouter::list_all()` araçları ada göre sıralar
  (`handler/server/router/tool.rs`), bu nedenle `list_tools` şunu korumak için elle yazılmıştır:
  `create_basket` öncesinde `add_document`. Şunu ayarlar: `ttlMs: 0` ve
  `cacheScope: "private"`.
- **Kasıtlı `1900-01-01` yoklama.** STDIO üzerinden istemci, bir istek için
  `_meta` değerini `PeerRequestOptions::with_meta`ile geçersiz kılar. HTTP üzerinden ise
  ham bir POST gönderir: SDK aktarımı `Mcp-Method` yalnızca
  2026-07-28 veya sonraki sürümler için ekler (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Kimlik, kopyalar ve ağ geçidi.** axum ara katmanı,
  öğretim amaçlı belirteçleri zorunlu kılar ve yalnızca geri döngü Origin'lerine izin verir. rmcp, HTTP isteğini
  `Parts` istek bağlamına kopyalar; işleyici çağıranı bu şekilde okur.
  İki kopya ve dönüşümlü ağ geçidi rmcp değil, axum kullanır.
- **Tanıtıcılar.** Depo, 24 baytlık rastgele tanıtıcılar, beş dakikalık süre sonu ve
  100 sepet sınırı `Store`içinde bulunur ve bir `Arc`.

Bu örnek kaynakları sunmaz; bu nedenle `resources/read`
yanıtını `-32602` eksik bir kaynak için denetlemez. Ayrıca MRTR
`input_required` sonuçlarını, `subscriptions/listen`veya Tasks uzantısını da çalıştırmaz. rmcp
bunların tümü için türler içerir, ancak bu ders bunları doğrulamaz.

### Windows GNU araç zinciri notları

Şununla doğruladık: `x86_64-pc-windows-gnu`; çünkü MSVC araç zinciri
Visual Studio Build Tools gerektirir. GNU araç zinciriyle:

- Bağımlılık `windows-link` gerektirir; bu da bir assembler `dlltool`gerektirir
  (`as.exe`) Rust GNU araç zincirinde bulunmaz. Araç zincirinin
  `dlltool` şunu çalıştırır: `as` kendi klasöründen; `PATH`içinden değil. Bu nedenle bir MinGW-w64
  binutils kopyasını `as.exe` (ve DLL'leri yanına) yerleştirin. Yeniden çalıştırma
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`sonucu
  dosyasını `as.exe` yalnızca `PATH` üzerine koyduğunda `CreateProcess`.
- hatasıyla başarısız oldu. `dlltool` MinGW, 260 karakterden uzun yollarla başarısız olur. Derleme
  şunu bildirirse: `Can't open def file`, kısa bir `CARGO_TARGET_DIR`değer ayarlayın; örneğin
  `C:\t`. İkili dosyalar bunun yerine orada oluşturulur. `target\debug`.

Bu adımlar yalnızca Windows GNU araç zinciri için geçerlidir. Linux, macOS ve MSVC
derlemeleri bu örnek için çalıştırılmadı.

## Geçiş farkları

Bunlar, rmcp 2.x dönemindeki (2025-11-25) bir sunucu ve istemciden bu
2026-07-28 örneğine yapılan değişikliklerdir. rmcp 3.0.0, 2026-07-28 desteği sunan ilk sürümdü.

- **İstemci başlangıcı.** rmcp 2.x'te, `client_config.serve(transport)` çalıştırılır
  `initialize`ve ardından `notifications/initialized`. Bu istemci
  `serve_with_lifecycle` çağrısını
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  gönderir `server/discover` ve sunucunun listelediği ilk tercih edilen sürümü seçer.
  sunucunun listelediği
- **El sıkışma.** 2025-11-25 oturumu bir kez anlaşmayla kurulur. 2026-07-28'de
  el sıkışma yoktur. Bu sunucu yalnızca 2026-07-28'i listeler; bu nedenle rmcp eski bir
  `initialize` isteği `-32022`.
- **istek meta verileri.** 2025-11-25'te oturum sürümü ve
  yetenekleri taşır. Artık her istek `_meta` protokol sürümüyle birlikte
  istemci bilgilerini ve istemci yeteneklerini taşır. Sunucu desteklenmeyen bir
  sürümü (`-32022`) veya eksik alanları (`-32602`).
- **HTTP.** 2025-11-25 sunucuları `Mcp-Session-Id`bir GET akışı ve
  `with_stateful_mode`kullanır. Bu sunucu oturum başlığı göndermez. Şunu kullanır:
  `with_legacy_session_mode(false)` (adını `with_stateful_mode`) ve
  `with_stateless_protocol_metadata_required(true)`.
- **Sunucu durumu.** İşleyici durumu daha önce bir oturum boyunca korunurdu. HTTP üzerinden rmcp
  artık her istek için yeni bir işleyici oluşturur; bu nedenle sepet deposu
  dışında tutulur.
- **Araç sonuçları.** `call_tool` daha önce `CallToolResult`döndürürdü. Artık
  MRTR farkındalıklı sonucu `CallToolResponse`; `.into()` şuna dönüştürür:
  `CallToolResult`.
- **Sürüm ilkesi.** Sürüm daha önce örtük olarak belirlenirdi. Artık
  `supported_protocol_versions()` ve `get_info().with_protocol_version(...)`
  2026-07-28'i belirtir. İstemci `Discover`kullanır; `Auto`değil. Bu nedenle eski bir eş
  sessizce daha alt bir sürüme geçmek yerine hata verir.

Nasıl olduğunu `Discover` ve `Auto` bir protokol seçtiğini öğrenmek için
[Rust geçiş kartına](../../../20-migrate-legacy-peer/cards/rust.md)bakın. Modları kendiniz
karşılaştırmak için `lifecycle` örneği bir eşe karşı çalıştırın:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Şunu bekleyin: `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Modlar
şunlardır: `initialize`, `discover`, `auto`ve `auto-pinned`. Bir HTTP
eşi için `http <url>` komut yerine iletin.

Kaynaklar:

- [rmcp-v3.0.0 sürüm notları](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ve [RMCP 3.0 geçiş kılavuzu](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 sürümü](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  ve [değişiklik günlüğü](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- belirtim [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [yaşam döngüsü](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  ve [Streamable HTTP aktarımı](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->