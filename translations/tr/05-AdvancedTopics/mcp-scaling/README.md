# Durumsuz bir MCP uygulamasını ölçeklendirme

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Çalıştırılabilir örneklerde Python kullanılır **3.13.17**, `mcp` **2.3.0**, ve modülün
[sabitlenmiş bağımlılıkları](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri düzey · Tahmini süre: 60–120 dakika**, kurulum ve indirmeler hariç,
bulut kaynaklarının sağlanması hariç. Şu modülü tamamlayın: [Modül 09](../../09-CaseStudy/README.md)
ve hazırlık yapın: [yerel test ortamı](../README.md#run-and-validate).
Ölçeklendirme, kaynak veya hizmet kopyaları ekleyerek kapasiteyi artırır (replikalar).
Örneğin p95 gecikmesi, ölçülen isteklerin %95'inin tamamlandığı yanıt süresi eşiğidir
; ölçülen isteklerin %95'i bu sürede tamamlanır.
Yaşam süresi (TTL) önbelleğe alınmış bir sonucun yeniden kullanılabileceği zaman aralığıdır.
İdempotent bir işlem, ek bir etkiye neden olmadan tekrarlanabilir.
Sunucu tarafından gönderilen olaylar (SSE) sunucu olaylarını HTTP üzerinden taşır. JSON-RPC, istekler ve yanıtlar için kullanılan
ileti biçimidir.

## Öğrenme hedefleri

- MCP bağlantı durumuna bağlı kalmadan replikaları ölçeklendirin.
- CPU ve G/Ç'yi,/eşzamanlılığı ve sağlayıcı maliyetini sınırlayın.
- Yetkilendirme sınırlarını aşmadan önbellek ipuçlarından yararlanın.
- Hata işleme tasarlayın; verimi ve kuyruk gecikmesini ölçün.

## Gerçek protokolle başlayın

Şunu kullanın: [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Bu, aritmetik bir
araç sunar, Streamable HTTP kullanır ve
yalnızca geri döngü arayüzüne bağlanır; Host ve Origin denetimleri yapar.

Şu dosyadan: `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Sunucu şu bağlantı noktasında dinler: `http://127.0.0.1:8000` ve siz
Ctrl+C tuşlarına basana kadar çalışır. Tek başına çalışan bir süreç, ölçeklenebilirliği göstermez. Bağlantı noktası
zaten kullanılıyorsa, yeniden denemeden önce diğer yerel hizmeti durdurun veya örnek dosyanın
bir kopyasında boş bir bağlantı noktası seçin.

Bu, herkese açık veriler kullanan **yerel bir örnektir;**, kimlik doğrulamalı bir dağıtım değildir.
Korumalı iş yükleri için önce
[OAuth örneğini](../mcp-oauth2-demo/README.md) ve
[güvenlik gereksinimlerini](../mcp-security/README.md) hizmeti kullanıma açmadan önce inceleyin.

## Yatay ve dikey ölçeklendirme

Her mevcut istek protokol sürümünü ve istemci özelliklerini taşır;
başlatma el sıkışması veya `Mcp-Session-Id`yoktur. Durumsuz
replikalar bağımsız istekleri işleyebilir. Keşif, yapışkan oturum oluşturma
anlamına gelmez ve katalog listeleri bağlantıya göre değişmez.

Uygulama durumunu, açıkça sunucu tarafından oluşturulan tanıtıcılarla başvurulan
yetkili bir paylaşımlı hizmette tutun.
[Bağlam örneği](../../../../05-AdvancedTopics/samples/advanced_server.py) kasıtlı olarak kısa ömürlü tanıtıcılarını
tek bir süreçte saklar: sahipliği ve sona erme süresini gösterir,
**dağıtılmış bir depoyu değil.** Bu depolamayı değiştirmeden örneği bir yük dengeleyicinin arkasına taşımak,
tanıtıcıları diğer replikalarda erişilemez hâle getirir.

Dikey ölçeklendirme için sağlayıcı bağlantılarını yeniden kullanın, I/O işlemlerinin iptalini dikkate alın,
olay döngüsünü engellemekten kaçının ve çağrı başına işi sınırlayın. Arama sunucusu
tek bir HTTP istemcisini yeniden kullanır; `stream_observations` yalnızca 1-10 kayıt kabul eder.
Sınırsız görev oluşturmak yerine CPU yoğun işler için sınırlı bir
işçi havuzu kullanın.

## Önbelleğe alma

Keşif, listeler ve kaynak okumaları şu değerleri içerir: `ttlMs` ve `cacheScope`.
Sıfır TTL değerine ve herkese açık verilerle özel veriler arasındaki ayrıma uyun.
Korumalı içerik için önbellek anahtarlarına yetkilendirme bağlamı ve
ilgili parametreler dahil edilmelidir; tek başına paylaşılan bir URI yeterli değildir.

Araçları sabit bir sırayla döndürün ve önbelleğe alınmış verileri bilinçli biçimde geçersiz kılın.
Üst hizmet zaman aşımını veya yetkilendirme hatasını boş ve başarılı bir
sonuç olarak asla önbelleğe almayın. Sağlayıcının güncellik ve lisans koşullarına uyun.

## Güvenilirlik ve gözlemlenebilirlik

Uçtan uca son tarihler ve sağlayıcı başına zaman aşımı belirleyin. Yeniden denemeleri sınırlayın,
uygun durumlarda rastgele sapma ekleyin ve yeniden denenen yan etkiler için
uygulama düzeyinde idempotency zorunlu tutun. Yanıtın bağlantısının kesilmesi, işlemin çalışmadığını kanıtlamaz.
SSE olay kimlikleri ve `Last-Event-ID` yeniden teslim, mevcut
taşıma katmanının parçası değildir; yeni bir JSON-RPC kimliğiyle uygun bir isteği yeniden gönderin.

İstek hızını, hata oranını, kuyruk derinliğini, kaynak kullanımını ve p50/p95/p99
gecikmelerini ölçün. Belirteçleri ve özel araç verilerini telemetriden uzak tutun. Kabul
hatalarını, sağlayıcı hatalarını ve protokol hatalarını birbirinden ayırın.

## Uygulama ve kanıt

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Bunlar işlevsel denetimlerdir, kapasite karşılaştırma testi değildir. Sabit bir iş yükü,
eşzamanlılık sınırı, hedef gecikme ve hata bütçesiyle bir yük testi tasarlayın.
Testi iki korumalı replika ve paylaşımlı bağlam deposuyla çalıştırın. Yerel
denetimler dağıtık yükü, otomatik ölçeklendirmeyi veya bulut devretmesini kanıtlamaz; bunlar
sağlanmış bir dağıtım ve ölçümler gerektirir.

## Denetleyin ve özetleyin

Bu örneğin bağlam tanıtıcıları iki replika arasında yazıldığı hâliyle güvenle paylaşılabilir mi? Hayır.
Tanıtıcılar tek bir süreçte tutulur. Çok replikalı bir dağıtım için
yetkili bir paylaşımlı depo, her kullanımda denetim ve ölçülmüş kapasite gerekir;
işlevsel testlerin bir verim hedefini kanıtladığı varsayılmamalıdır.

## Sırada ne var?

**Önceki:** [bir modeli doğrudan çağırma](../mcp-sampling/README.md) ·
**Sonraki:** [güvenlik](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->