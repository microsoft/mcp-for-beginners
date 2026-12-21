# GitHub Copilot Agent modunda bir sunucuyu kullanma

Bu ders şu hedefe yöneliktir [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [Bir istemci oluşturma](../02-client/README.md), yerel bir MCP
sunucu, Visual Studio Code ve GitHub Copilot uzantısı.
Alıştırmada Node.js 26.14.0 LTS ve deponun tam bir klonu kullanılır.

**İzlenecek yol:** [Önceki: LLM'li istemci](../03-llm-client/README.md) |
[Sonraki: stdio aktarımı](../05-stdio-server/README.md).

GitHub Copilot ile Visual Studio Code bir MCP ana bilgisayarıdır. Ana bilgisayar,
her sunucu için bir MCP istemcisi oluşturur ve o sunucunun araçlarını
düzenleyicinizde kullanıma sunar. Örneğin, bir GitHub MCP sunucusu GitHub ile
terminalde her komutu yazmak yerine istemler aracılığıyla çalışmanızı sağlayabilir.

## Genel Bakış

Bu derste, bir MCP sunucusunun Visual Studio Code'daki bir Copilot oturumuna
nasıl bağlanacağı ele alınır.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Visual Studio Code aracılığıyla bir MCP sunucusunu kullanmak.
- GitHub Copilot üzerinden araçlar gibi işlevleri çalıştırmak.
- Visual Studio Code'u MCP sunucunuzu bulup yönetebilecek şekilde yapılandırmak.

## Kullanım

Sunucuyu bir Copilot oturumuna eklemek için VS Code arayüzünü kullanın. Sunucuyu
başlatmadan önce komutunu ve izinlerini gözden geçirin.

### Önceki arayüz örnekleri

Bu ekran görüntüleri önceki bir arayüzü göstermektedir. Copilot oturumları için
aşağıdaki güncel adımları izleyin.

![Agent seçili olan önceki sohbet modu menüsü.](../../../../translated_images/tr/chat-mode-agent.729a22473f822216.webp)
![Fetch ve memory sunucularının araçlarını listeleyen önceki araç seçicisi.](../../../../translated_images/tr/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Durdurulmuş fetch ve memory sunucularını gösteren önceki sunucu listesi.](../../../../translated_images/tr/mcp-list-servers.fce89eefe3f30032.webp)

Sonraki bölümlerde görsel arayüzü nasıl kullandığımızı daha ayrıntılı konuşalım.

## Yaklaşım

Üst düzeyde yaklaşımımız şöyle olmalı:

- MCP sunucumuzu bulacak bir dosya yapılandırmak.
- Başlatmak// sunucuyu başlatmak ve yeteneklerini listelemesini sağlamak için ona bağlanmak.
- Bu yetenekleri GitHub Copilot Sohbet arayüzü üzerinden kullanmak.

Harika, artık akışı anladığımıza göre, bir alıştırmayla Visual Studio Code üzerinden bir MCP sunucusu kullanmayı deneyelim.

## Alıştırma: Bir sunucuyu kullanma

Bu alıştırmada, GitHub Copilot Sohbet arayüzünden kullanılabilmesi için MCP sunucunuzu bulacak şekilde Visual Studio Code'u yapılandıracağız.

### -1- Sunucuyu derleme

Bu örnek, bu depoyu VS Code'da açtığınızı varsayar ve
[ilk TypeScript sunucusuyla başlar](../01-first-server/solution/typescript/README.md).
Önce bu sunucuyu kendi proje klasöründe derleyin:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Sunucuyu Copilot'a ekleme

1. VS Code sohbet oturumunda **Copilot'u** oturum hedefi olarak seçin.
1. Komut Paleti'ni açın, **MCP: Add Server**, komutunu çalıştırın ve **Command
   (stdio seçeneğini belirleyin)**.
1. Girin `node` ve ardından derlenmiş
   `01-first-server/solution/typescript/build/index.js` dosyanın deponuzdaki mutlak yolunu yazın.
   Yol boşluk içeriyorsa tırnak içine alın.
1. Sunucuya bir ad `hello-mcp`verin ve **Global** > **Copilot Global'ı seçin.**.
   Sunucuya güven istemini kabul etmeden önce gözden geçirin.

Yönlendirmeli kurulum, Copilot'un yerel yapılandırmasını kullanır. Eski
`.vscode/mcp.json` `servers` biçim düzenleyici tarafından yönetilir ve
kullanımdan kaldırılmış Local harness'a aittir; uygun mevcut girdiler aktarılabilir, ancak
yeni bir Copilot kurulumu için varsayılan olarak kullanılmamalıdır. Bkz.
[yapılandırma başvurusu](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
çalışma alanı paylaşımı ve uyumluluk hakkında bilgi için.

### -3- Bir aracı çalıştırma

1. Copilot'tan `hello-mcp` toplama aracını kullanarak 22 ile 1'i toplamasını isteyin.
1. İstenirse araç çağrısını gözden geçirip onaylayın. Aracın
   aracını kullandığını ve 23 sonucunu döndürdüğünü doğrulamak için araç çağrısı `add` ayrıntılarını kontrol edin.

Sunucu başlamazsa mutlak yolu kontrol edin, `node` öğesinin
PATH'inizde bulunduğunu doğrulayın ve sunucu çıktısını şu araç üzerinden inceleyin: **MCP: List Servers**. Daha
fazla yardım için bkz. [MCP sorun giderme](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Ödev

Sunucuyu Copilot'a ekleyin, aracını `add` çağırın ve sonucu inceleyin.
Artık ihtiyacınız kalmadığında sunucuyu devre dışı bırakın.

## Çözüm

[Çözüm](./solution/README.md)

## Önemli Noktalar

Bu bölümden çıkarılacak önemli noktalar şunlardır:

- GitHub Copilot ile Visual Studio Code, bağlandığı her MCP sunucusu için bir
  istemci oluşturan bir ana bilgisayardır.
- Sunucularla etkileşim kurmak için GitHub Copilot Sohbet arayüzü kullanılır.
- Yerel Copilot yapılandırması, eski ve düzenleyici tarafından yönetilen biçimden farklıdır.
  Paylaşılan yapılandırma dosyalarına API anahtarları koymayın.

## Anlayıp anlamadığınızı kontrol edin

Sohbet yanıtının yanı sıra araç çağrısını da neden kontrol etmelisiniz? Araç çağrısı ayrıntıları,
hangi MCP aracının çağrıldığını ve ne döndürdüğünü gösterir.

## Örnekler

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../samples/csharp/README.md)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../samples/python/README.md)

## Ek Kaynaklar

- [Visual Studio belgeleri](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Sırada Ne Var

- Sonraki: [stdio Sunucusu Oluşturma](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->