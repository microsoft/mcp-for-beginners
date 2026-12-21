# Lab 2: Bir tarayıcı aracısını modern MCP araçlarına bağlama

Araçları keşfeden, bir sayfada
Playwright ile gezinen ve isteğe bağlı olarak araç sonuçlarını bir Microsoft Foundry modeline gönderen bir tarayıcı otomasyon aracısı oluşturun.
Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Seviye:** Orta. **Süre:** Kurulum, indirmeler
ve bulut kaynaklarının hazırlanması hariç 45–90 dakika.

## Öğrenme hedefleri

- Aracı ana bilgisayarını, MCP istemcisini, sunucuyu ve model sağlayıcısı API'sini birbirinden ayırt edin.
- Eski başlatma el sıkışması olmadan sunucu özelliklerini keşfedin.
- Gerçek bir başsız tarayıcıyla bir sayfada gezinin ve görünür içeriği ayıklayın.
- Türlü MCP araç şemalarını ve sonuçlarını model sağlayıcısı mesajlarına dönüştürün.
- İzinleri, maliyetleri ve araç çağrısı döngülerini sınırlayın.

## Ön koşullar

Tamamlayın [Lab 1](../lab1/README.md), ardından CPython'ı yükleyin **3.13.17**.
Örnek, MCP SDK'sını şu sürüme sabitler: **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
ve isteğe bağlı olarak debugpy **1.8.22**. Yükleme komutları, her iki aktarım yöntemi ve testler
çalıştırılabilir [örnekte yer alır](code/README.md).

## Tarayıcı aracı nasıl çalışır?

Bu [tarayıcı sunucusu](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) Python SDK'sını kullanır ve
Playwright'ın Chromium API'sini sarmalar. Playwright, Python üzerinden bir tarayıcıyı denetler. Sunucunun
tek aracı olan `inspect_lesson_page`, Playwright istek müdahalesi aracılığıyla pakete dahil edilmiş bir sayfayı yükler;
diğer tüm tarayıcı istekleri
iptal edilir. Hesap, web sitesi kazıma, dosya yükleme veya gerçek bir sitede değişiklik yapma
gerekmez. Bu, harici Playwright MCP projesindeki tüm araçların yerine geçmek için değil, sınırları özellikle belirlenmiş
bir tarayıcı bağdaştırıcısıdır.

## Aracıyı çalıştırma ve inceleme

1. Şu yönergeleri izleyin: [örnek kurulum](code/README.md#install-and-run) ve çalıştırın `agent.py`
   olmadan `--model`.
2. Çıktıda `MCP 2026-07-28` ve `"resultType": "complete"` öğelerini bulun.
   Yapılandırılmış sonuçta başlık `MCP browser lesson` ve üç
   başlık bulunur: `Browser automation with MCP`, `Discover`, ve `Inspect`.
3. Döndürülen metni [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html)ile karşılaştırın. Şu metni
   yerel kopyanızda değiştirin, aracıyı yeniden çalıştırın ve çıktının değiştiğini gözlemleyin.
   Ardından özgün metni geri yükleyin.

Şu dosyayı açın: [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Bağlantı sürümü sabitler
`mode="2026-07-28"` ve açıkça gönderir `client.session.send_discover("2026-07-28")`
; ardından yanıtı doğrular ve kullanır. Önbelleğe alınmış veya sentetik bir
keşif sonucu, sunucudan yanıt alındığının yeterli kanıtı değildir.
SDK, her isteğe protokol sürümünü ve istemci özelliklerini ekler;
başlatma el sıkışması veya örtük protokol oturumu yoktur.

Model tümleştirmesi araçları listeler, her birini sağlayıcıya `input_schema` iletir,
asistan araç çağrısı kimliklerini kaydeder, seçilen aracı çağırır ve ardından
tam yapılandırılmış sonucu eşleşen bir araç mesajında döndürür. Bilinmeyen araçlar ve
hatalı bağımsız değişkenler açıkça hata verir. Sekiz model turu döngüyü sınırlar.

## Bir modele veya görsel ana bilgisayara bağlanın

Bu [isteğe bağlı model yolu](code/README.md#optional-microsoft-foundry-inference)
Microsoft Foundry Models'ın `/openai/v1/` API'sini sağlayın. Kendi
dağıtım adınızı şu yolla `AZURE_OPENAI_DEPLOYMENT`. Şununla çalıştırmak `--model`
çıkarım maliyetlerini üstlenir; varsayılan çalıştırma bunu yapmaz.

Masaüstü görsel bir ana bilgisayar için `browser_server.py http` ve özel bir
adresinde Streamable HTTP sunucusu `http://127.0.0.1:3001/mcp`. Şunu kullanın:
[Inspector 2.18.0](../inspector/README.md) ya da şu sürümü destekleyen bir Toolkit sürümü:
güncel protokol. Sırf bir bağlantıyı çalıştırmak için harici bir katalogdaki her aracı
seçmeyin. Keşfi doğrulayın ve yalnızca bu alıştırma için gereken aracı etkinleştirin.
bu alıştırma için.

Ana bilgisayar hâlâ `initialize`gönderiyorsa bu, bu laboratuvarın güncel protokol yolunu
kanıtlamaz. Sessizce eski sürüme geçmek yerine sabitlenmiş Python istemcisini kullanın.
Uzak, Foundry tarafından barındırılan aracılar bu loopback uç noktasına erişemez.

## Test edin ve değerlendirin

Modül dizininden, şu [tam test komutunu](../README.md#install-and-test-the-complete-module).
çalıştırın. Tarayıcı testi, birlikte sunulan fixture üzerinde gerçek Chromium'u çalıştırır; sağlayıcı testleri
türlü HTTP yanıtları ve gerçek MCP araç yönlendirmesiyle gerçek OpenAI SDK'sını kullanır.
Bulut kimlik bilgileri kullanılmaz.

Sayfa içeriğinin talimatlara dönüşmesini hangi sınırın engellediğini,
bu araçta neden rastgele bir URL parametresi bulunmadığını ve
`resultType`/`structuredContent` alanlarının sağlayıcı sohbet mesajlarından nasıl farklılaştığını açıklayın.

**Kontrol edin:** Model, sayfa metnini güvenilmeyen araç verisi olarak alırken
sunucu, gezinmeyi birlikte sunulan sayfayla sınırlar. MCP sonucu
araç çağrısını tanımlar; sağlayıcı mesajları ise konuşmayı ve araç yanıtını taşır.
Yalnızca model talimatları bir uygulama sınırı oluşturmaz.

Chromium eksikse, örnek
ortamda tarayıcı kurulum komutunu yeniden çalıştırın. Bağlantı veya sağlayıcı hataları için
[örnek sorun giderme kılavuzuna](code/README.md#troubleshooting).

Bir sunucu keşfettiniz ve sınırlandırılmış bir sayfayı incelediniz. Şuraya dönün:
önceki ders olan [Önceki ders: Lab 1](../lab1/README.md), ya da şuradan devam edin:
[Lab 3: Hava durumu sunucusu oluşturma ve hata ayıklama](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->