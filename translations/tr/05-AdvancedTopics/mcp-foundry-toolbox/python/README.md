# Python örneği: Foundry Toolbox ile barındırılan ajan

**İsteğe bağlı – bulut gerekir.** Bu örnek,
[5.18. dersine](../README.md)aittir; bu ders ücretsiz başlangıç parkurunun dışındadır.

> [!WARNING]
> **Azure (ücretli kaynakları).** Bir Azure aboneliğine, bir
> toolbox içeren Microsoft Foundry projesine ve dağıtılmış bir modele ihtiyacınız var. Bu
> kaynaklar mevcut oldukları sürece ücret doğurabilir. İşiniz bittiğinde
> [Temizleme](#clean-up) adımlarını izleyin.

<!-- Separate callouts. -->

> Bu ders [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Barındırılan uç nokta uyarısı:** Bu hedef, bu kursun yerel kodu
ve araçları için geçerlidir; barındırılan Foundry Toolbox uç noktası için değil. Bu örnek,
uç noktanın hangi MCP revizyonunu kullandığını doğrulamaz. Herhangi bir davranışa güvenmeden önce
[5.18. dersindeki](../README.md) davranışa `2026-07-28` güvenmeden önce; ayrıca
ilerlemeyi şu adreste takip edin: [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## İçerik

| Dosya | Amaç |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | barındırılan ajan `http://localhost:8088`. Araçlarını şu özelliğe sahip bir toolbox'tan alır: `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Ajana bir soru gönderir ve onay gerektiren herhangi bir araç çalıştırılmadan önce size sorar. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Onay denetimi: yalnızca standart kitaplığı kullanır, bu yüzden test etmesi kolaydır. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Onay denetiminin çevrimdışı testleri. Azure gerekmez. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Ayarlarınız için şablon. Bunu şuraya kopyalayın: `.env`; asla commit etmeyin `.env`. |

## Ön koşullar

- Python 3.13 veya üzeri.
- Bir Azure aboneliği, bir Foundry projesi, dağıtılmış bir sohbet modeli ve bir
  toolbox. Onay demosu için toolbox araçlarından birini
  `require_approval=always`olarak işaretleyin. Bkz.
  [Toolbox uç noktasını alma](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  oturum açmış olmalı ve `az login`projeye erişimi bulunmalıdır.

## Kurulum

Bu komutları şu `python` klasörden çalıştırın:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Düzenleyin: `.env` ve şunları ayarlayın:

- `FOUNDRY_PROJECT_ENDPOINT`: projenizin uç noktası,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: model dağıtımınızın adı.
- `TOOLBOX_NAME`: toolbox'ınızın adı. Ajan, toolbox'ın varsayılan
  sürümünü izler.
- İsteğe bağlı `TOOLBOX_ENDPOINT`: bunu sürümlendirilmiş bir uç noktaya ayarlayarak
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) bir sürümü sabitleyebilirsiniz
  sürümünü. Bu, `TOOLBOX_NAME`.

## Çevrimdışı testleri çalıştırma

Bu testler, Azure olmadan onay kurallarını denetler:

```bash
python -m pytest -q
```

## Ajanı ve çağıranı çalıştırma

1. Barındırılan ajanı bir terminalde başlatın:

   ```bash
   python main.py
   ```

2. İkinci bir terminalde (aynı sanal ortam etkinken), bir
   onay aracınızı gerektiren soru sorun:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Ajan onay gerektiren bir araç kullanmak istediğinde, çağıran araç
   adını ve bağımsız değişkenlerini gösterir ve `Approve this MCP tool call? (y/N):`diye sorar. Şunu yazın: `n`
   (veya Enter'a basın) ; aracın çalışmadığını doğrulayın. Çağıranı
   yeniden çalıştırın ve çalışmasına izin vermek için `y` yazın.

Çağırana girdi yönlendirirseniz veya onu terminal olmadan çalıştırırsanız, her
onay isteğini sormadan reddeder. Çağıran, `"store": false`,
göndermez; çünkü ana makinenin yanıtınızı isteğiyle eşleştirmek için kayıtlı duruma ihtiyacı vardır. Bkz.
[Onay vermek sizin kodunuzun sorumluluğundadır](../README.md#approval-is-your-codes-job).

## Temizleme

1. Ajanı Ctrl+C ile durdurun, `.env`silin ve
   artık ihtiyacınız yoksa devre dışı bırakıp silin `.venv` .
2. Toolbox'ı ve oluşturduğunuz diğer kaynakları silin. İşiniz bittiğinde
   [Temizleme adımlarını izleyin](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->