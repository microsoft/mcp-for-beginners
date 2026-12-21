# Rust Streamable HTTP istemcisi

Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir Rust istemcisini ayrı bir yerel hesap makinesi sunucusuna bağlayıp çalıştırın.

## Bu derste öğrenecekleriniz

Streamable HTTP üzerinden bir MCP aracını keşfedip çağırın.

## Ön koşullar

Resmî Rust SDK'sı olan `rmcp` 3.12.1 sürümünü ve
kardeş sunucuyu içeren tam bir depo klonunu kullanın.
Rust 1.100.1 sürümünü (2024 sürümü).
inceleyin: [Streamable HTTP dersi](../../../README.md).

## -1- Streamable HTTP sunucusunu çalıştırın

Bu istemci dizininde bir terminal açın ve şunu çalıştırın:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Sunucunun çalıştığı terminali açık bırakın. Bu istemci dizininde başka bir terminal
açıp sonraki adımları uygulayın.

## -2- Bağımlılıkları yükleyin ve projeyi derleyin

```bash
cargo build --locked
```

## -3- Örneği çalıştırın

```bash
cargo run --locked
```

İstemci `add` aracını listeler ve `Result: 5`sonucunu bildirir. Diğer keşif
ayrıntıları sunucuya bağlıdır.

Varsayılan uç nokta `http://127.0.0.1:8000/mcp`. Başka bir yerel sunucu seçmek için
URL'sini iletin: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

İstemci, keşif modunu açıkça seçer. SDK, protokol
sürümünü ve istemci yeteneklerini her isteğin `_meta`başlığında gönderir; ayrıca standart
`Mcp-Method` ve `Mcp-Name` başlıkları da gönderilir. Başlatma el sıkışması veya oturum kimliği
kullanılmaz.

## -4- Örneği sınayın

```bash
cargo test --locked
```

Test, bu istemciyi döngü geri besleme adresindeki bir fikstüre bağlayıp gerçek
istek meta verilerini ve başlıklarını, keşfi, listelemeyi ve toplama işlemini denetler.

## Öğrendikleriniz

Durumsuz Streamable HTTP üzerinden araçları keşfedip çağırın.

## Sorun giderme

İstemci bağlanamıyorsa kardeş sunucunun istemciye verilen URL'de çalıştığını ve
bağlantı noktasının başka bir işlem tarafından kullanılmadığını kontrol edin.

## Anladığınızı kontrol edin

HTTP istemcisi sunucuyu başlatır mı? Hayır. İstemciyi çalıştırmadan önce sunucuyu ayrı bir
terminalde başlatın.

## Özet

İstemci, HTTP üzerinden bir hesap makinesi sunucusunu keşfedip çağırır.

## Sırada ne var?

Şununla devam edin: [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->