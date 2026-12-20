# Rust Streamable HTTP sunucusu

Bu ders şu spesifikasyonu temel alır: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Streamable HTTP üzerinden yerel bir Rust hesap makinesi sunucusu çalıştırın.

## Öğrenecekleriniz

HTTP üzerinden bir toplama aracını sunmayı ve test etmeyi.

## Ön koşullar

Resmî Rust SDK'sı `rmcp` 3.12.1 sürümünü ve Inspector için Node.js'i kullanın.
Rust 1.100.1'i kullanın (2024 sürümü).
Aşağıdaki komutları bu dizinden çalıştırın.
Gözden geçirin: [Streamable HTTP dersi](../../../README.md).

## -1- Bağımlılıkları yükleyin ve projeyi derleyin

```bash
cargo build --locked
```

## -2- Örneği çalıştırın

```bash
cargo run --locked
```

Sunucu şu adreste dinler: `http://127.0.0.1:8000` ve MCP'yi Streamable HTTP üzerinden sunar
şu adreste: `/mcp`. Kaynak kodundan derlenmiş Inspector 2.18.0 CLI'ını, ilk sunucu talimatlarında anlatıldığı şekilde hazırlayın
[ilk sunucu talimatları](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
ardından modern protokol modunda test edin:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Araç çağrısı şu metni döndürür: `6` şu değerle `isError: false`. PowerShell'de şunu kullanın:
`$env:INSPECTOR_CLI` yerine `"$INSPECTOR_CLI"` ve sondaki her
`\` öğesini ters tırnak işaretiyle değiştirin.

Bu, yerel kullanım için hazırlanmış, kimlik doğrulaması olmayan bir öğrenme örneğidir; üretim ortamına yönelik değildir.
Yalnızca loopback arabirimine bağlanır ve şu başlığı denetler: `Host` başlığı içeren tarayıcı istekleri reddedilir;
`Origin` başlığını içermeyen komut satırı istemcilerine izin verilir. `Origin` başlığı

Her istek, kendi protokol bağlamını şu alanda taşır: `_meta` ve standart
`Mcp-Method` başlığı (`Mcp-Name` araç çağrıları için). Sunucu, başlatma el sıkışması, oturum kimlikleri veya GET olay akışı yerine durumsuz yanıtlar kullanır.
yanıtlar

## -3- Örneği test edin

```bash
cargo test --locked
```

Testler kullanılmayan bir loopback bağlantı noktası kullanır; keşif, listeleme ve toplama işlemlerini
resmî Rust istemcisi ve ham HTTP istekleriyle sınar. Sonuç türlerini,
liste önbelleği ipuçlarını, desteklenmeyen sürümleri, reddedilen tarayıcı kaynaklarını ve ana makineleri
ve oturum kimliğinin ve GET uç noktasının bulunmadığını denetler.

## Öğrendikleriniz

İstek başına bağlam kullanarak durumsuz Streamable HTTP üzerinden bir hesap makinesi aracı sunun.

## Sorun giderme

Inspector bağlanamıyorsa sunucunun 8000 numaralı bağlantı noktasında çalıştığını ve
bağlantı noktasını başka bir işlemin kullanmadığını kontrol edin.

## Anladıklarınızı sınayın

Loopback sunucusu bir üretim dağıtımı mıdır? Hayır. Çağıranların kimliğini doğrulamaz
ve yerel öğrenme amacıyla tasarlanmıştır.

## Özet

Sunucu, HTTP üzerinden yerel ve kimlik doğrulaması olmayan bir toplama aracı sunar.

## Sırada ne var?

Şununla devam edin: [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->