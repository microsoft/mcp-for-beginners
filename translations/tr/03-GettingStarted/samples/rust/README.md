# Rust hesap makinesi örneği

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu isteğe bağlı örnek, [ilk sunucu dersinize](../../01-first-server/README.md)
eşlik eder ve resmi Rust SDK'sını kullanır `rmcp` 3.12.1.

Rust 1.100.1 kullanın (2024 sürümü).

## Öğrenecekleriniz

Yerel bir hesap makinesi çalıştırın ve geçersiz bir bölme işleminin nasıl bildirildiğini belirleyin.

## Ön koşullar

Yukarıdaki ilk sunucu dersini gözden geçirin ve Rust 1.100.1 kullanın. Inspector ayrıca
Node.js gerektirir.

Hesap makinesi kodunun bulunduğu bölüm: [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Kurulum

Şu dizinde `03-GettingStarted/samples/rust`şu komutu çalıştırın:

```bash
cargo build --locked
```

## Çalıştırma

```bash
cargo run --locked
```

Sunucu, stdin üzerinden bir istemcinin bağlanmasını bekler ve stdout'u protokol mesajları için kullanır.
Stdio, istemcinin kullandığı standart girdi ve standart çıktı bağlantısıdır.
İstemciler her isteğe protokol sürümünü ve istemci yeteneklerini ekler,
bu nedenle başlatma el sıkışması gerekmez. İstemci önce şu çağrıyı yapabilir: `server/discover`
sunucunun neleri desteklediğini öğrenmek için; ya da ... gibi sıradan bir istek gönderebilir:
`tools/list` önce; her iki yöntem de geçerlidir.

## Testler

```bash
cargo test --locked
```

Testler aritmetiği, sıfıra bölmeyi ve sunucuyu keşfeden, araçları belirleyici bir sırayla listeleyen ve her aracı çağıran resmi SDK istemcisini kapsar.
sunucuyu keşfeder, araçları belirleyici bir sırayla listeler ve her aracı çağırır.
Sıfıra bölme bir araç hatasıdır (`isError: true`), başarılı bir metin sonucu değildir.

Kaynak kodundan derlenmiş Inspector 2.18.0 CLI'ı şu yönergeleri izleyerek hazırlayın:
[ilk sunucu yönergelerini](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Bir araç çağrısını incelemek için modern protokol modunda şunu çalıştırın:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell'de `$env:INSPECTOR_CLI` yerine `"$INSPECTOR_CLI"` kullanın ve
sondaki `\` öğesini ters tırnakla değiştirin.
Toplama sonucu şunu içermelidir: `5`.

## Öğrendikleriniz

stdio üzerinden birden fazla türlenmiş araç sunun ve hesaplama hatalarını açıkça bildirin.

## Anladıklarınızı kontrol edin

Bölen sıfır olduğunda ne olur? Araç bir hata sonucu döndürür.

## Sorun giderme

Sunucu derlenmiyorsa Rust ve Cargo'nun kurulu olduğunu ve
derleme komutunu bu dizinde çalıştırdığınızı kontrol edin.

## Özet

Yerel sunucu aritmetik araçları sunar ve sıfıra bölme işlemini reddeder.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->