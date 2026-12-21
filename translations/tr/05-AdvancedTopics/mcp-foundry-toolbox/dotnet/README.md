# .NET örneği: Foundry Toolbox ile barındırılan ajan

**İsteğe bağlı – bulut gerekir.** Bu örnek,
[5.18. ders](../README.md)başlangıç seviyesindeki ücretsiz öğrenim yolunun dışındadır.

> [!WARNING]
> **Azure gerektirir (ücretli kaynaklar).** Bir Azure aboneliğine, bir
> toolbox içeren Microsoft Foundry projesine ve dağıtılmış bir modele ihtiyacınız var. Bu
> kaynaklar mevcut oldukları sürece ücretlendirmeye tabi olabilir. İşiniz bittiğinde
> [Temizleme](#clean-up) adımlarını izleyin.

<!-- Separate callouts. -->

> Bu ders şu hedefi kullanır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Barındırılan uç nokta hakkında uyarı:** Bu hedef, bu kursun yerel kodu
ve araçları için geçerlidir; barındırılan Foundry Toolbox uç noktası için değil. Bu örnek, uç noktanın hangi MCP sürümünü kullandığını
doğrulamaz. Herhangi bir
[5.18. ders](../README.md) davranışına güvenmeden önce uyarıyı okuyun ve `2026-07-28` ilerlemeyi
#1334 üzerinden takip edin. [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Burada neler var?

| Proje | Amaç |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Şurada çalışan barındırılan ajan: `http://localhost:8088`. Araçlarını, bir toolbox ile `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Ajan'a bir soru gönderir ve onay gerektiren herhangi bir araç çalıştırılmadan önce size sorar. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Onay kontrolü. Paket bağımlılığı yoktur; bu nedenle test etmesi kolaydır. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Onay kontrolü için çevrimdışı duman testleri. Azure gerekmez. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Ayarlarınız için şablon. Bunu `.env`konumuna kopyalayın; asla commit etmeyin. `.env`. |

`HostedAgent` kullanır `Microsoft.Agents.AI.Foundry` ve
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, yani bunlar
ön sürüm paketleridir.

## Ön koşullar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Bir Azure aboneliği, bir Foundry projesi, dağıtılmış bir sohbet modeli ve bir
  toolbox. Onay demosu için toolbox araçlarından birini
  `require_approval=always`olarak işaretleyin. Bkz.
  [Toolbox uç noktasını edinme](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Şu [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ile oturum açmış olmalı `az login`ve projeye erişimi olmalıdır.

## Kurulum

Bu komutları şu `dotnet` klasörden çalıştırın:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Düzenleyin `.env` ve şunları ayarlayın:

- `FOUNDRY_PROJECT_ENDPOINT`: projenizin uç noktası,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: model dağıtımınızın adı.
- `TOOLBOX_NAME`: toolbox adınız.

Bunlardan biri eksikse ajan hata vererek durur. `AddFoundryToolboxes`
toolbox'ın tüketici uç noktasına bağlanır; bu nedenle bu örnek her zaman
toolbox'ın varsayılan sürümünü kullanır. Yeni bir sürüm kullanmak için onu yükseltin; bkz.
[Bir toolbox sürümünü sabitleme](../README.md#pin-a-toolbox-version).

## Çevrimdışı testleri çalıştırma

```bash
dotnet run --project tests
```

Çalıştırma, her kontrol için `PASS` çıktısını verir ve herhangi bir
kontrol başarısız olursa sıfır olmayan bir kodla çıkar.

## Ajanı ve çağıranı çalıştırma

1. Barındırılan ajanı bir terminalde başlatın:

   ```bash
   dotnet run --project HostedAgent
   ```

2. İkinci bir terminalde, onay aracınızı gerektiren bir soru sorun:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Ajan onay gerektiren bir araç kullanmak istediğinde çağıran, aracın
   adını ve bağımsız değişkenlerini gösterir ve `Approve this MCP tool call? (y/N):`diye sorar. İzin vermemek için `n`
   (yazın) veya Enter'a basın. Aracın çalışmadığını doğrulayın. Çağıranı
   yeniden çalıştırın ve çalışmasına izin vermek için `y` yazın.

Girdiyi çağırana yönlendirirseniz, çağıran onay isteğinde bulunmadan tüm onay isteklerini reddeder.
Çağıran hiçbir zaman `"store": false`göndermez; çünkü ana bilgisayarın, yanıtınızı isteğiyle eşleştirmek için
saklanan duruma ihtiyacı vardır. Bkz.
[Onay vermek sizin kodunuzun işidir](../README.md#approval-is-your-codes-job).

## Temizleme

1. Ajanı Ctrl+C ile durdurun ve `.env`.
2. silin. Toolbox'ı ve oluşturduğunuz diğer kaynakları da silin. İşiniz bittiğinde
   [Temizleme adımlarını izleyin](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->