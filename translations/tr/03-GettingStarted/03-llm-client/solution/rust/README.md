# Bu örneği çalıştırma

Bu ders şu hedefi taşır: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu örnek resmi Rust SDK'sını kullanır `rmcp` 3.12.1.

Bir modeli yerel bir hesap makinesi sunucusuna bağlayan bir istemci çalıştırın.

## Öğrenecekleriniz

Modelin bir araç seçmesini ve son yanıt için araç sonucunu döndürmesini sağlayın.

## Ön koşullar

Rust 1.100.1 kullanın (edition 2024); bkz. [resmi kurulum kılavuzu](https://www.rust-lang.org/tools/install).
Yanındaki Rust sunucusunu ve bir Microsoft
Foundry model dağıtımını içeren tam bir depo klonu kullanın. Komutları bu dizinden çalıştırın. Sağlayıcı istekleri
ücretlendirmeye tabi olabilir.
Sabit aritmetik istemi ve araç tanımları sağlayıcıya gönderilir; model bir araç seçerse araç sonucu da
gönderilir. İstemi değiştirirseniz hassas olmayan örnekler
kullanın.

İstemci, dağıtılmış bir Microsoft Foundry modelini Azure OpenAI
v1 uç noktası üzerinden çağırır.

> [!NOTE]
> Şu şekilde aktarılan değer `model` mutlaka
> temel modelin adı değil, Foundry dağıtımınızın adıdır.

## -0- Microsoft Foundry'yi yapılandırma

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Örneği derleme

```bash
cargo build --locked
```

## -2- Örneği çalıştırma

```bash
cargo run --locked
```

İstemci, hesap makinesi MCP sunucusunu `01-first-server/solution/rust`
dosyanın kendisinden (ile `cargo run`)başlatır, araç listesini alır ve dağıtılmış modelden
iki sayıyı toplamasını ister. Model `add`önerilen
adı ve bağımsız değişkenleri onay için gösterir. Çalıştırmak için `y` yanıtını
girin; başka herhangi bir yanıt ya da etkileşimli bir terminal olmadan çalıştırma, çağrıyı reddeder.
Onay vermek, bir aracın güvenli olduğunu kanıtlamaz. Onaylanırsa istemci
sonucu modele geri gönderir ve son yanıtı yazdırır. İfade biçimi ve modelin
davranışı değişebilir. Çıktı şu şekilde olabilir:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP bağlantısı `server/discover` başlatma el sıkışması olmadan kullanır.
SDK, her isteğe sürüm ve istemci yeteneklerini ekler.

## -3- Bulut kimlik bilgileri olmadan test etme

```bash
cargo test --locked
```

Testte, model uç noktasının yerel bir taklidi ve gerçek Rust MCP sunucusu kullanılır.
Modelin seçtiği bir aracın, girdi etkileşimli olmadığında reddedildiğini denetler.
Onay yardımcısı ayrıca onaylanmış, reddedilmiş ve boş yanıtlarla da test edilir.
Azure'u çağırmaz veya anahtar gerektirmez. Canlı bir Foundry
çalıştırması için kendi dağıtımınız ve kimlik bilgileriniz gerekir.

## Öğrendikleriniz

MCP araç şemalarını model işlev tanımlarına dönüştürün ve araç sonuçlarını modele geri gönderin.

## Sorun giderme

Sunucu başlatılamıyorsa tam klonun yanındaki Rust
sunucusunu içerdiğini denetleyin. Sağlayıcı hatalarında uç noktayı, dağıtımı ve anahtarı aynı
terminalde denetleyin; anahtarı paylaşmayın.

## Anladıklarınızı sınayın

Acaba `cargo test` bulut modeline bağlanıyor mu? Hayır. Yerel bir model taklidi kullanır.

## Özet

İstemci, modelin seçtiği aracı çalıştırır ve sonucu modele geri gönderir.

## Sırada ne var?

Şununla devam edin: [VS Code'da bir sunucu kullanma](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->