# Bu örneği çalıştırma

Bu ders şu hedefe yöneliktir: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu istemci, bir sağlayıcının büyük dil modelini (LLM) kullanır: MCP sunucusunun araçlarını listeler, bunları modele iletir ve
modelin seçtiği aracı çağırır.

## Neler öğreneceksiniz?

MCP araç tanımlarını bir modele iletmeyi ve modelin seçtiği aracı çalıştırmayı.

## Ön koşullar

Şunlara ihtiyacınız var: [Node.js](https://nodejs.org/) 26.14.0 LTS sürümü ve
Microsoft Foundry (Azure OpenAI). Desteklenen bir Node.js LTS sürümü kullanın.
Aşağıdaki komutları bu dizinden çalıştırın. Sağlayıcı istekleri ücrete tabi olabilir.

## -1- Bağımlılıkları yükleme

```bash
npm ci
```

## -2- Microsoft Foundry'yi yapılandırma

Çevrimdışı bir kontrol için şunu çalıştırın: `npm test`. Bu komut örneği derler, model uç noktasını
localhost üzerinde taklit eder ve onaylama ile etkileşimsiz reddetme davranışlarını test eder. Bu
canlı bir Microsoft Foundry dağıtımını doğrulamaz.

Microsoft Foundry'de şu gibi etkin bir model dağıtın: `gpt-5.1` ardından şunları ayarlayın:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

PowerShell'de aynı değerleri şu komutla ayarlayın:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Yer tutucuları kendi değerlerinizle değiştirin. `AZURE_OPENAI_DEPLOYMENT` şu
dağıtım adıdır; model adından farklı olabilir. Anahtarları depoya göndermeyin.
Sağlayıcı istemi ve araç açıklamalarını alır. Hassas olmayan
örnekler kullanın ve sağlayıcınızın veri işleme politikalarını inceleyin.

## -3- Örneği derleme

```bash
npm run build
```

## -4- İstemciyi çalıştırma

```sh
npm run client
```

İstemci sunucuyu başlatır (`build/index.js`) standart giriş ve
çıkış (stdio) üzerinden iletişim kurar ve işi bittiğinde çıkar. Şuna benzer bir sonuç görmelisiniz:
Model bir araç seçerse, adını ve bağımsız değişkenlerini gözden geçirin ve onaylamak için `y` tuşuna basın.
Reddetme veya etkileşimsiz giriş, işlemin varsayılan olarak reddedilmesine neden olur. Model
bir araç seçmeden de yanıt verebilir.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Bu örnek araç sonucunu yazdırır; bu sonucu nihai bir yanıt oluşturması için modele
geri göndermez. Günlükler araç bağımsız değişkenlerini ve sonuçlarını içerir; bu nedenle
hassas olmayan girdiler kullanın ve günlükleri paylaşmadan önce inceleyin.

## Sorun giderme

İstemci şunu bildirirse: `AZURE_OPENAI_ENDPOINT` ve
`AZURE_OPENAI_API_KEY` gereklidir, istemciyi çalıştırdığınız terminalde her ikisini de ayarlayın. Dağıtım bulunamazsa uç noktayı ve
değerini Foundry dağıtımınızla karşılaştırarak denetleyin.
`AZURE_OPENAI_DEPLOYMENT` değerinin Foundry dağıtımınızla eşleştiğini kontrol edin.

## Anladıklarınızı kontrol edin

Çevrimdışı test, Foundry dağıtımınızın çalıştığını kanıtlar mı? Hayır. Test
model uç noktasını taklit eder ve bulut yetkilendirmesini denetlemez.

## Özet

Model bir araç seçer ve MCP istemcisi bu aracı çalıştırır.

## Sıradaki adım

Şununla devam edin: [VS Code'da bir sunucu kullanma](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->