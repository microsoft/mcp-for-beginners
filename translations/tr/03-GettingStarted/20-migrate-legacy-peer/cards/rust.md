# Rust geçiş kartı

> Bu dersin hedefi [MCP spesifikasyonu 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu kartı, bir Rust MCP eşini 2025&#45;11&#45;25 sürümünden
resmî SDK ile 2026&#45;07&#45;28&#39;e `rmcp` 3&#46;12&#46;1&#46; İstemcinin nasıl
bir sürüm seçtiğini, MRTR&#39;yi dikkate alan yanıt türlerini ve sunucu durumunun
nerede tutulduğunu kapsar&#46; Ek alıştırma içermez&#46;

Kaynak bağlantıları şu
[`rmcp-v3.12.1` etikete](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Yollar, `crates/rmcp/src`.

## Giriş noktasını seçin

- **İstemci.** `ServiceExt::serve` eski `initialize`
  el sıkışmasını (`service/client.rs`, satır 746)&#46; 2026&#45;07&#45;28 ile iletişim kurmak için
  `ClientServiceExt::serve_with_lifecycle` (satır 768) ile
  `ClientLifecycleMode` (749–762&#46; satırlar)&#46;
  [rmcp&#45;v3&#46;0&#46;0 sürüm notları](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  istemcilerin bu yaşam döngüsünü şu seçeneklerle etkinleştirdiğini söylüyor&#58; `serve_with_lifecycle` ve
  `ClientLifecycleMode::Discover` ya da `Auto`".
- **Sunucu.** Desteklediğiniz sürümleri şuradan döndürün&#58;
  `ServerHandler::supported_protocol_versions`&#46; Listede el sıkışmasıyla eşleşen bir sürüm
  yoksa rmcp isteği reddeder `initialize` şu yanıtla&#58; `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, 478–505&#46; satırlar)&#46;
  HTTP üzerinden `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (şuradan yeniden adlandırılan `with_stateful_mode` kullanın&#58;
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover ve Auto bir sürümü nasıl seçer?

Her iki mod da önce `server/discover` gönderir; bu işlem `discover_startup`
(`service/client.rs`, 1070–1190&#46; satırlar):

- İsteğin `_meta` sırayla her bir girdiyi `preferred_versions` adlandırır&#46;
  Şuradaki sürüm `ClientConfig::with_protocol_version` burada kullanılmaz&#46;
- Bir `DiscoverResult`istekte rmcp, tercih edilen ve
  sunucunun listelediği (`select_protocol_version`, satır 326)ilk sürümü seçer&#46; Eşleşen sürüm yoksa
  şunu döndürür&#58; `NoCompatibleProtocolVersion` (satır 1126)Boş bir
  `preferred_versions` şunu döndürür&#58; `NoPreferredProtocolVersion` (satır 1083).
- Bir `-32022`istekte rmcp, hatanın
  `data.supported` listelediği bir sonraki tercih edilen sürümle yeniden dener ya da şunu döndürür&#58; `NoCompatibleProtocolVersion`
  (satır 1169).
- Başarılı olup `DiscoverResult`olmayan bir yanıt &#40;örneğin `{}`&#41;, şunu döndürür&#58;
  `ExpectedInitResult` (satır 1143)&#46; Her iki modda da geri dönüş yapılmaz&#46;
- İlişkilendirilmiş diğer tüm JSON&#45;RPC hataları, eşin eski sürüm olduğunu gösterir (satır 1187),
  şunlar hariç&#58; `-32021` ve `-32020`, bunlar modern sürüm reddetmeleridir
  (`is_modern_rejection_code`, satır 973)&#46; Aktarım hataları döndürülür; eski sürüm olarak
  değerlendirilmez&#46;
- Streamable HTTP üzerinden, `server/discover` için verilen 4xx yanıtı, ilişkilendirilmiş bir
  JSON&#45;RPC hatasına dönüşür&#46; rmcp, sunucunun kendi hatasını korur veya boş ya da düz metin gövde için `-32600`
  sentezler&#46; 401 ve 403, aktarım hatası olarak kalır
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  412–454&#46; satırlar).

Modlar yalnızca sonraki adımda ne olduğuna göre farklılaşır (`service/client.rs`,
886–964&#46; satırlar):

- **`Initialize`** hiçbir zaman göndermez `server/discover`&#46; El sıkışmayı `initialize`
  sürümüyle `ClientConfig` gerçekleştirir&#46;
- **`Discover { preferred_versions }`** eski bir eşin hatasını döndürür&#58;
  &#34;Discover modu geri dönüş yapmaz&#34; (satır 902)&#46; Yerleşik zaman aşımı olmadığı için
  yanıt vermeyen bir eşten yanıt beklemeyi sürdürür&#46;
- **`Auto { preferred_versions, legacy_version }`** şunu `initialize` eski sürüm yanıtından sonra çalıştırır&#46; Başarısız olursa şunu döndürür&#58;
  şunu döndürür&#58; `LegacyFallbackFailed` her iki
  hatayla birlikte (924–937&#46; satırlar)&#46; Ayrıca eş şu süre içinde yanıt vermezse de geri dönüş yapar&#58;
  10 saniye (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, satır 764); ardından
  geç gelen Discover yanıtını (yok sayar)939–951&#46; satırlar `initialize` &#46; Geri dönüşte
  `legacy_version` şunu kullanır&#58; `Some`eğer `ClientConfig` sürüm
  (926–928 ve 941–943&#46; satırlar).

Varsayılan `ClientConfig` sürüm `ProtocolVersion::LATEST`olarak ayarlanmıştır; bu da
2026-07-28 (`model.rs`satırlar 156–159 ve 176&#39;dır)&#46; Bu sürümde
el sıkışması yoktur; bu nedenle sürümü sabitlenmemiş bir `Auto` geri dönüş isteği şunu gönderir&#58; `initialize` şu sürümle&#58;
`"protocolVersion": "2026-07-28"`&#46; Şununla sabitleyin&#58;
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, satır 201)&#46; 10 saniyelik zaman aşımı şu arayüz üzerinden yapılandırılamaz&#58;
`serve_with_lifecycle` (satır 862).

### Ölçülen seçim

Dersin dondurulmuş eşlerinin her birine karşı tüm modları, şu örnekle çalıştırdık&#58; `lifecycle`
şuradaki
[Rust durum bilgisi tutmayan çekirdek çözümü](../../17-stateless-core/solution/rust/README.md).
İlk beş satır `legacy_peer.py --discover-error <reply>`kullanır&#46; HTTP
satırları ise `http_peer.py --discover-status <status>`kullanır&#46; Tarih,
tarafından bildirilen sürümdür; diğer tüm sonuçlar başlangıç `peer_info().protocol_version` hatasıdır&#46;
hatasıdır&#46; `Auto` sabitlenmiş sürümle de sabitlenmemiş sürümle de aynı sonucu verdi
`legacy_version`.

| Eş yanıtı | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 saniye içinde sonuç yok | 10 saniye sonra 2025&#45;11&#45;25 |
| HTTP 400, boş gövde | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 sunucusu | `-32022` | 2026-07-28 | 2026-07-28 |

Bu tabloda değil, ağ üzerinden yapılan iletişimde sürümü sabitlemek önemlidir&#46; Geri dönüşte, sürümü sabitlenmemiş istemci `Auto`
şunu gönderir&#58; `initialize` şu sürümle&#58; `"protocolVersion": "2026-07-28"`; sabitlenmiş istemci ise `Auto`
2025&#45;11&#45;25&#39;i gönderir&#46;

Bunun istemciniz açısından anlamı&#58;

- `Auto` şuna benzer her hatada sürüm düşürür; buna `-32602` ve
  `-32000`de dahildir; yavaş bir eşte de sürüm düşürür&#46; Başlangıçtan sonra şunu denetleyin&#58;
  `peer_info().protocol_version` ve sürüm düşürme işlemini kaydedin ya da reddedin&#46;
- `Auto` HTTP 401 veya 403&#39;te sürüm düşürmez; böylece bir kimlik doğrulama ön ucu istemciyi
  eski el sıkışmasına yönlendiremez&#46;
- `Discover` hiçbir zaman sürüm düşürmez, ancak yanıt vermeyen bir eşte zaman aşımına da uğramaz&#46;
  Şunu `serve_with_lifecycle` şununla `tokio::time::timeout`.
- sarmalayın&#58; `Initialize` istemcisi, yalnızca 2026&#45;07&#45;28&#39;i destekleyen bir sunucuya ulaşamaz&#46;

## Mevcut Rust HTTP istemcisi Discover kullanıyor

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
06&#46; derste şunu çağırıyor&#58; `serve_with_lifecycle` şununla&#58;
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
üzerinden `StreamableHttpClientTransport` (20–27&#46; satırlar)&#46; Seçilen
sürümü şuradan yazdırıyor&#58; `peer_info()` (32 ve 40&#46; satırlar)&#46;
`with_protocol_version(V_2026_07_28)` Çağrısı (14–18&#46; satırlar) Discover seçimini etkilemez&#46;
Discover seçimini etkilemez&#46;

Geri dönüşü olmadığından tüm eski eşlerde başarısız olur&#46; Şu eşe karşı çalıştırıldığında
`http_peer.py`, boş 400 yanıtı için `-32600` ile `AuthRequired` ,
401 için ve `InsufficientScope` 403 için çıkar&#46; Duman testi,
isteklerin `server/discover`, `tools/list`olduğunu, ardından `tools/call`geldiğini;
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`istek başına `_meta`geldiğini ve hiçbir
`Mcp-Session-Id`.

## MRTR&#39;yi dikkate alan yanıt türleri

- **Sunucu.** `ServerHandler::call_tool` şunu döndürür&#58; `CallToolResponse`, şunu değil&#58;
  `CallToolResult` (`handler/server.rs`, satır 639). `get_prompt` ve
  `read_resource` şunları döndürür&#58; `GetPromptResponse` ve `ReadResourceResponse`
  (511 ve 553&#46; satırlar). `CallToolResponse` şudur&#58; `Complete`, `InputRequired`ya da
  `Task` (`model/mrtr.rs`, 105–113&#46; satırlar), ve `CallToolResult` şunu kullanarak dönüştürür&#58;
  `.into()` (satır 115)&#46; rmcp, `input_required` yalnızca 2026&#45;07&#45;28 kullanan eşlere gönderir
  (`handler/server.rs`, 86–113&#46; satırlar).
- **İstemci.** `RunningService::call_tool` şunu yanıtlar&#58; `input_required` tur
  aracılığıyla, en fazla `ClientHandler`tura kadar; ardından `DEFAULT_MRTR_MAX_ROUNDS` (10)ve
  son bir `CallToolResult` (`service/client.rs`döndürür
  `model/mrtr.rs`satır 2417;). `Peer::call_tool` yalnızca bir tur gönderir ve bir
  MRTR&#39;yi ya da görev yanıtını beklenmeyen yanıt olarak değerlendirir (satır 1832)&#46; Ham yanıtı incelemek için şunu kullanın&#58;
  `call_tool_once` (satır 1583).

17&#46; dersin sunucusu yalnızca `Complete` sonuçlarını döndürür&#46; Şunları denemez&#58;
`InputRequired` ya da `Task`.

## Durumu, istek başına çalışan işleyicinin dışında tutun

rmcp&#45;v3&#46;0&#46;0 sürüm notlarında şöyle deniyor&#58; &#34;RMCP, her
istek için yeni bir işleyici oluşturur; bu nedenle kalıcı durum işleyicinin dışında tutulmalıdır&#46;&#34;
`StreamableHttpServerConfig` Belgelerde ayrıca 2026&#45;07&#45;28 isteklerinin, eski oturum ayarından bağımsız olarak, &#34;her zaman
durum bilgisi tutulmadan işlendiği&#34; belirtiliyor
(`transport/streamable_http_server/tower.rs`, 227–230&#46; satırlar).

17&#46; dersin sunucusu sepetlerini bir `Store` (içinde tutar;
`Arc<Mutex<HashMap>>`) ardından hizmet fabrikasındaki her işleyiciye bunun bir kopyasını verir
(`replica_app` içinde
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Her tutamaç, onu oluşturan çağırana bağlıdır; bu nedenle çoğaltmalar arasında geçiş yapan bir istemci sepetini korur ve diğer çağıranlar bu sepeti kullanamaz&#46;
çoğaltmalar arasında geçiş yapan bir istemci sepetini korur ve diğer çağıranlar bu sepeti kullanamaz&#46;

## Katman ve uzantılar

Rust, [SDK listesindeki](https://modelcontextprotocol.io/docs/sdk).
sayfasına göre Katman 1&#39;dedir&#46; [SDK katmanları](https://modelcontextprotocol.io/community/sdk-tiers)
sayfası, Katman 1 SDK&#39;larının &#34;deneysel olmayan her özelliği uyguladığını&#34; ve
&#34;protokol uzantılarının (Görevler ve MCP Apps gibi) herhangi bir katman için zorunlu olmadığını&#34; söylüyor&#46; rmcp 3&#46;12&#46;1&#39;de
uzantı için türler bulunur, ancak bu ders bunları sınamaz&#46; Bu kartı kullanarak Rust&#39;ın uzantı `io.modelcontextprotocol/tasks`
desteği olduğunu iddia etmeyin&#46;
desteği olduğunu iddia etmeyin&#46;

## Eski eş alıştırmasını çalıştırın

Şu [Rust eski eş alıştırması](../solution/rust/README.md) dersin
eski eş/ve modern eş testlerini dondurulmuş Python eşlerine karşı çalıştırır&#46; Şuradan
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`çalıştırın&#58;
`cargo test --locked` ve dört ikili dosyada 13 testin geçmesini bekleyin&#46;

Testler, ölçülen seçim tablosunu doğrular ve şunları ekler&#58;

- **`Discover`** eski eşin hatasını, yalnızca şunu gönderdikten sonra döndürür&#58;
  `server/discover`; bu nedenle sessizce hiçbir zaman sürüm düşürmez&#46;
- **`Auto`** gönderir `initialize` ve ... için 2025-11-25'i seçer `-32601`,
  `-32602`, `-32000`, boş bir HTTP 400 yanıtı ve 10 saniyelik sessizlik. Ayrıca
  yedek olarak kullanır `-32010` probe'dan gelen. Katı ve modern bir eşe karşı bu
  ... ile sonuçlanır `LegacyFallbackFailed` her iki hatayla da.
- ... sonrasında `Auto` yedek değere dönerse, `initialize` zaman aşımı yoktur; bu nedenle başlatmayı ... içine alın
  `tokio::time::timeout` her iki modda da.
- rmcp doğrulamaz `structuredContent` ... göre `outputSchema` ... üzerindeki
  istemci, bu nedenle alıştırmanın `try_tool` doğrular.

## Eşdeğerlik denetimini çalıştırın

Rust 1.100.1 ve Python 3.13.17 sürümlerini kullanarak `mcp==2.3.0`. Şu dizinden
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Beklenen:

- **Cargo:** `4 passed` (birim testleri) ve `2 passed` (`tests/wire.rs`).
- **Protokol testi:** `Ran 5 tests` ve `OK`.
- **Transkript testi:** `Ran 1 test` ve `OK`. Test, ortak iletişim dökümünün dokuz adımının tümünü yeniden oynatır
  ortak iletişim dökümünün.

Seçim tablosundaki bir satırı yeniden üretmek için ... örneğini `lifecycle` bir ... ile
mod (`initialize`, `discover`, `auto`, ya da `auto-pinned`) ve bir eşle:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Beklenen `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. ... ile
`discover`, ... bekleyin `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ve çıkış kodu 1'dir. Süreler değişebilir.

Bir HTTP eş için ... başlatın `http_peer.py` bir terminalde. ... yazdırır
`Serving http://127.0.0.1:<port>/mcp`. İkinci bir terminalde bu URL'yi iletin:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

06. dersin istemcisinin duman testini çalıştırmak için, ... dizininden
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Beklenen `1 passed` ... kaynağından `tests/smoke.rs`.

Bu denetimler keşfi, istek başına zarfı ve sürüm hatalarını,
sabit bir araç sırasıyla önbellek ipuçlarını, iki çoğaltma örneği boyunca çağırana bağlı bir tanıtıcıyı
ve dondurulmuş eşlere karşı yaşam döngüsü seçimini kapsar. Şunları kapsamaz:
MRTR `input_required` turları, `subscriptions/listen`, kaynakları ya da herhangi bir
uzantıyı.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->