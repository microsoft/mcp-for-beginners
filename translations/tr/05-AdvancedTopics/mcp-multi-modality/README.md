# Çok modlu MCP içeriğini döndürme

Bu ders şunları hedefler: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17** ve `mcp` **2.3.0**, şu dosyada sabitlenmiş
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri düzey · Tahmini süre: 60–120 dakika**, kurulum, indirmeler
ve bulut sağlama süreci hariç. Önce [Modül 09'u](../../09-CaseStudy/README.md),
tamamlayın, ardından [yerel test ortamını](../README.md#run-and-validate).
hazırlayın. Çok modlu içerik; metin, görüntü ve ses gibi biçimleri bir araya getirir.
MIME türü, örneğin `image/png`.
Sunucu tarafı istek sahteciliği ((SSRF)) bir sunucunun istenmeyen bir
ağ hedefine istek göndermesine neden olur.
Darbe kod modülasyonu ((PCM)) sesi bir dizi dijital örnek olarak temsil eder.

## Öğrenme hedefleri

- Görüntü ve/ses aktarımını model analizinden veya üretiminden ayırt edin.
- Tek bir araçtan birden fazla türde içerik bloğu döndürün.
- MIME türlerini koruyun ve yük boyutunu ve kaynağını doğrulayın.
- Metin dışı çıktılar için erişilebilir bir metin alternatifi tasarlayın.

## Örneği çalıştırma

Dosyadaki `media_preview` aracı [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
gerçek bir `CallToolResult` metin, base64 kodlu bir PNG ve
kısa bir PCM WAV içeren içerik döndürür. SDK, `mimeType` ve gerekli
`resultType: "complete"` alanını serileştirir.

Medya açıkça **sentetiktir:**: tek piksellik bir görüntü ve 0,1 saniyelik
sessizlik. Bu; görüntü anlama, konuşma tanıma veya canlı sağlayıcı üretimi iddiası değildir. Ekteki metin, döndürülen içeriği tam olarak açıklar.
döndürülen içeriği tam olarak açıklar.

Şuradan `05-AdvancedTopics`çalıştırın:

```powershell
python -m pytest tests\test_advanced.py -q
```

Resmî SDK istemcisi aracı çağırır; test, döndürülen görüntünün ve WAV dosyasının kodunu çözer, PNG imzasını denetler
ve ses karelerinin sayısını okur. Sunucuyu etkileşimli olarak keşfetmek için MCP ana makinenizi
aynı Python ortamını kullanarak başlatacak şekilde yapılandırın.
`samples\advanced_server.py` ile
pytest'in başarılı/başarısız özetini bekleyin; başarılı bir test, bu fikstürün
yüklerini doğrular; modelin bunları anladığını değil. Eğer `mcp` içe aktarılamıyorsa,
ortamı [modül kurulumundaki](../README.md#run-and-validate).

## Analiz ve üretim sınırları

MCP içerik blokları, türü belirtilmiş verileri taşır. Bir sağlayıcı yine de görüntü
analizi, metne dönüştürme veya sentez işlemlerini gerçekleştirmelidir. İlgili
kipi ve belgelenmiş API'sini destekleyen yapılandırılmış bir dağıtım kullanın. Herhangi bir sohbet veya
Responses modelinin ses ya da görüntü üretimini desteklediğini varsaymayın.

Şu [doğrudan sağlayıcı dersi](../mcp-sampling/README.md) kimlik bilgisi yalıtımını
ve test edilmiş bir metin üretimi aracıyla sağlayıcı eklemeyi gösterir. Medya sağlayıcısı eklerken
bu sınırları uygulayın: tam istek biçimini,
modelin/dağıtımının yeteneklerini, yanıt dönüştürmeyi ve hata yolunu test edin. Yerel
örnek canlı görüntü veya ses analizi ve üretimini çalıştırmaz; bunlar
yapılandırılmış bir sağlayıcı gerektirir.

## Güvenlik ve kullanılabilirlik

Desteklenen MIME türlerini izin listesine alın; yüklerin kodunu çözün ve/işlemden önce doğrulayın.
Kodlanmış boyut, çözümlenmiş boyutlar, ses süresi ve sağlayıcı
maliyeti için sınırlar belirleyin. Yetkilendirme ve SSRF denetimleri olmadan rastgele yolları yüklemeyin veya modelin sağladığı medya URL'lerini izlemeyin.
Dağıtımınızın gerektirdiği şekilde güvenilmeyen kodekleri tarayın veya yalıtın.
Dağıtımınızın gerektirdiği şekilde.

Gömülü metni ve konuşma dökümlerini güvenilmeyen girdi olarak değerlendirin. Bunlar
talimatlar içerebilir, ancak bu talimatlar uygulama politikasını geçersiz kılmaz.
Hassas medyayı günlüklerden uzak tutun ve harici bir sağlayıcıya göndermeden önce
izin alın. Anlamlı bir metin alternatifi döndürün; uygun olduğunda kaynak
atıflarını ve zaman damgalarını koruyun.

## Alıştırma

Sentetik görüntüyü izin verilen yerel bir fikstürle değiştirin. Boyut
sınırı ekleyin ve geçersiz bir yük ile MIME türü için testler yazın. Ardından
veri saklama ve onay gereksinimleri açıkça belirtilmiş, sağlayıcı destekli bir metne dönüştürme aracı tasarlayın; canlı API'yi çalıştırıp doğrulayana kadar bunu doğrulanmış olarak etiketlemeyin.
gereksinimleri; canlı API'yi denemeden aracı doğrulanmış olarak etiketlemeyin.

## Kontrol ve özet

PNG içerik bloğu almak, modelin görüntüyü yorumladığı anlamına gelir mi? Hayır.
MCP, türü belirtilmiş içeriği taşır; analizi ayrı bir model veya sağlayıcı gerçekleştirir.
Fikstür, sentetik tek bir piksel, sessizlik ve bunları açıklayan bir
metin alternatifi içerir.

## Sırada ne var?

**Önceki:** [entegrasyon](../mcp-integration/README.md) ·
**Sonraki:** [açık bağlam](../mcp-root-contexts/README.md).
Yetkilendirmeyi tazelemek için [Aşama 3 OAuth dersini](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->