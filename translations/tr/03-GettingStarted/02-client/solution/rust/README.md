# Rust hesap makinesi istemcisi

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu örnek resmi Rust SDK'sını kullanır `rmcp` 3.12.1.

Yerel bir Rust hesap makinesi sunucusu başlatan bir istemci çalıştırın.

## Öğrenecekleriniz

Sunucuyu keşfedin ve stdio üzerinden toplama aracını çağırın.

## Ön koşullar

Rust 1.100.1 kullanın (edition 2024). Bu istemci
[ilk Rust sunucusunu](../../../01-first-server/solution/rust/README.md) ile başlatır
`cargo run --quiet --locked`; .NET yüklemesi gerekmez.
Depoyu tümüyle klonlayın ve komutları bu dizinden çalıştırın.
İlk [istemci dersini](../../README.md).

## -1- Bağımlılıkları yükleyin ve projeyi derleyin

```bash
cargo build --locked
```

## -2- Örneği çalıştırın

```bash
cargo run --locked
```

Sunucuyu kendiniz başlatmanız gerekmez. İstemci şunları listeler: `add` araç
ve şunu bildirir: `Result: 5`; sunucu günlükleri de stderr üzerinde görünür. Diğer keşif
ayrıntıları sunucuya bağlıdır.

İstemci, SDK'nin eski
başlatma modu yerine keşif modunu açıkça seçer. Her istek kendi sürümünü ve istemci özelliklerini taşır;
sunucu desteklenmeyen sürümleri reddeder.

## -3- Örneği test edin

```bash
cargo test --locked
```

Duman testi, gerçek Rust sunucusunu keşfeden ve araçlarını listeleyen bu istemciyi başlatır;
araçlarını listeler ve `add`.

## Öğrendikleriniz

Alt süreç olarak bir sunucu başlatın ve keşif, araç listeleme ve araç çağrılarını
stdio üzerinden kullanın.

## Sorun giderme

İstemci sunucuyu başlatamıyorsa Rust ve Cargo'nun kullanılabilir olduğunu
ve bağlantı verilen ilk sunucu çözümünün depo klonunuzda bulunduğunu kontrol edin.

## Anlayıp anlamadığınızı kontrol edin

Sunucuyu ayrı olarak başlatıyor musunuz? Hayır. İstemci sunucuyu bir alt
süreç olarak başlatır.

## Özet

İstemci bir Rust sunucusu başlatır ve sunucunun toplama aracını çağırır.

## Sırada ne var?

Şu dersle devam edin: [LLM istemcisi dersi](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->