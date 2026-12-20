# Yerel bearer kimlik doğrulaması

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bearer kimlik bilgisiyle korunan yerel bir sunucu çalıştırın.

## Öğrenecekleriniz

Bir istekle öğretim amaçlı bir belirteç gönderin ve geçersiz bir belirtecin reddedildiğini görün.

## Ön koşullar

Node.js 26.14.0 LTS kullanın. Bu, öğretim amaçlı yerel bir kimlik bilgisidir; bir OAuth
yetkilendirme sunucusu veya üretim ortamına yönelik bir kimlik doğrulama tasarımı değildir. Uzak dağıtımlar
HTTPS ve belirtimdeki yetkilendirme akışını gerektirir.
Önce [kimlik doğrulama dersini](../../../README.md) inceleyin.

## Kurulum ve çalıştırma

Bu dizinde bağımlılıkları yükleyin ve örneği derleyin:

```sh
npm ci
npm run build
```

PowerShell'de rastgele bir öğretim belirteci oluşturun ve sunucuyu başlatın:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Görüntülenen belirteci özel olarak kopyalayın; depoya kaydetmeyin veya terminal çıktısını paylaşmayın.
Bu dizindeki ikinci bir PowerShell terminalinde şunu ayarlayın
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` ve çalıştırın
`npm run client`.
Sabitlenmiş istemci sunucuyu keşfeder ve şunu çağırır `get-current-time`.
Çıktıda bu araç listelenir ve geçerli UTC saati gösterilir; saat değişkenlik gösterir.
Sunucu yalnızca şuna bağlanır `127.0.0.1:8000`, Host ve Origin başlıklarını denetler ve
her istekte bearer kimlik bilgisini doğrular. Bir MCP oturumu oluşturmaz.

Doğrulamak için istemcinin ortam değerini `401 Unauthorized`olarak değiştirin.
Eksik kimlik bilgileri ve `Bearer` önekini içermeyen kimlik bilgileri de reddedilir.

## Kavramlar

Bearer kimlik bilgisi, onu sunan herkese erişim sağlar. Gizli tutun.
Bu örnek yerel bir belirteci karşılaştırır; OAuth belirteçleri oluşturmaz veya doğrulamaz.

## Sorun giderme

İstemci bağlanamıyorsa sunucunun hâlâ çalıştığını, her iki
terminalde de aynı belirtecin kullanıldığını ve 8000 numaralı bağlantı noktasının başka bir işlem tarafından kullanılmadığını kontrol edin.

## Anladığınızı kontrol edin

Öğretim belirteci, üretim ortamına yönelik bir OAuth uygulaması mıdır? Hayır. Bu örnek
yerel bir bearer kimlik bilgisi kullanır ve bir yetkilendirme sunucusu uygulamaz.

## Özet

İstemci, her istekte sunucuya yerel bir öğretim belirteci gönderir.

## Sırada ne var?

Şununla devam edin: [kimlik doğrulama çözümü](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->