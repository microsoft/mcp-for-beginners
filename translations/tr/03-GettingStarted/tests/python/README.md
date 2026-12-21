# Modül 03 Python örneklerini doğrulayın

Bu ders şunları hedefler&#58; [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17** ve MCP Python SDK kullanın&#46; **2.3.0**.

## Neler öğreneceksiniz

Bu isteğe bağlı, orta düzey başvuru kaynağını şu dersle birlikte kullanın&#58;
[Test etme ve hata ayıklama](../../08-testing/README.md).
Bu, kurulum süresi hariç, söz konusu dersin 45–90 dakikalık tahminine dahildir&#46;
Python örnek kontrollerini çalıştıracak ve gerçek MCP trafiğini
simüle edilmiş sağlayıcı yanıtlarından ayırt edeceksiniz&#46;

## Ön koşullar

Şunları tamamlayın&#58; [İlk Python sunucusu](../../01-first-server/solution/python/README.md)
ve okuyun&#58; [Modül 02](../../../02-Security/README.md) yetkilendirme
örneklerine geçmeden önce&#46; İstemciler, araçlar ve aktarımlarla ilgili bilgilerinizi tazelemek için şuraya bakın&#58;
[Temel kavramlar](../../../01-CoreConcepts/README.md)&#46; Depo
kök dizininde, ilk sunucu dersinin sanal ortamı etkin durumdayken başlayın&#46; Yorumlayıcıyı doğrulamak için
`python --version` çalıştırın&#46;

## Kontroller nasıl çalışır?

Bir *test fikstürü* bir testi hazırlar ve sonrasında temizler&#46; Bu fikstürler
yerel makinede sunucular başlatır ve geçici imzalama anahtarları oluşturur&#46; Model
sağlayıcısı simüle edilir; MCP sunucularına yapılan istekler gerçektir&#46; Bir bulut hesabına
veya erişim belirtecine ihtiyacınız yoktur&#46;

## Test paketini çalıştırın

### 1&#46; adım&#58; Test paketlerini yükleyin

Etkin ortamınızda şunu çalıştırın&#58;

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 2&#46; adım&#58; Her iki test grubunu da çalıştırın

Örnekleri ve hesap makinesini denetlemek için her iki dizini de pytest&#39;e verin&#58;

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Başarılı bir çalıştırma, pytest&#39;in `passed` sayımını gösterir ve hiç başarısızlık olmaz&#46; Eğer
pytest bir paketi içe aktaramazsa, ortamı denetlemek için `python -m pip --version` kullanın ve ardından
1&#46; adımı tekrarlayın&#46; Bir test başarısız olursa, ilk başarısızlıkta durmak ve adını görmek için 2&#46; adımı
`-x` ile yeniden çalıştırın&#46;

## Örnek köklerine göre kapsam

Aşağıdaki tüm yollar `03-GettingStarted`göreli yollardır&#46; Belirteç terminolojisi için
(JWT ve bir JWT&#39;yi doğrulamak için kullanılan açık anahtarlar), şuraya bakın&#58;
[Basit kimlik doğrulama](../../11-simple-auth/README.md).
MRTR, [çok turlu istek][mrtr]anlamına gelir&#58;
sunucu, istemcisinden daha fazla girdi isteyebilir&#46;

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Örnek kökü | Kapsam |
| --- | --- |
| `01-first-server/solution/python` | Keşif, her iki araç ve bir şablon |
| `02-client/solution/python` | Kendi dizininin dışından başlatılan istemci; stdio üzerinden isteğe bağlı kod arama |
| `03-llm-client/solution/python` | Simüle edilmiş bir modele döndürülen araç sonucu |
| `05-stdio-server/solution/python` | Dört araç ve geçersiz bağımsız değişkenler |
| `06-http-streaming/solution/python` | İlerleme, yönlendirme ve HTTP üstbilgileri |
| `10-advanced/code/python` | Araç tanımları, doğrulama ve istemci |
| `11-simple-auth/code/basic/python` | Belirteç doğrulama ve `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Belirteç imzalama; MCP sunucusu yok |
| `11-simple-auth/solution/python` | Belirteç doğrulama ve `Admin.Write` |
| `16-foundry-toolbox/python` | Yerel bir muadil üzerinden Bearer üstbilgisi, araç listesi ve onay meta verileri; Azure yok |
| `samples/python` | Hesap makinesi araçları, sıfıra bölme ve istemci |

Bazı örnekler yardımcıları paylaşır&#58; iki kimlik doğrulama örneği de aynı
belirteç kontrollerini kullanır&#46;
Paylaşılan kodun yanı sıra
hesap makinesini de çalıştırmak için 2&#46; adımda her iki yolu da izleyin&#46; Test paketi ayrıca seçili derslerdeki Python kod parçacıklarını derler
ve test örneğiyle Toolkit hesap makinesini çevrimdışı çalıştırır&#46;

## Protokol ve güvenlik kontrolleri

Keşif, sunucuya neleri desteklediğini sorar&#46; İstemciler `mode="2026-07-28"`,
gerçek bir `server/discover` gönderir
`client.session.send_discover("2026-07-28")`doğrular `DiscoverResult`ve
bu SDK&#39;da bunu benimser&#46; Tek başına `session.discover()` sabitlenmiş mod tarafından yüklenen sentetik
önbelleğe alınmış sonucu döndürür&#46; Otomatik eski sürüm geri dönüşü ve sentetik bir sonuç,
modern desteğin kanıtı değildir&#46;
Diğer testler iletileri doğrudan inceler&#46; Sonuç türünü,
sonuçların yeniden kullanılıp kullanılamadığını, yinelenen araç listelerinin aynı
sırada kalıp kalmadığını ve desteklenmeyen bir sürümün `-32022`.
döndürüp döndürmediğini denetler&#46; Testler araçları, kaynakları ve kaynak şablonlarını kullanır&#46; Bu
sunucular istem sunmaz&#46;

HTTP kontrolleri, eşleşen sürüm/yöntem/adı meta verilerini içeren POST istekleri gerektirir; ayrıca
eski başlatma, oturum üstbilgileri veya bağımsız GET akışı olmamalıdır&#46;
Yetkilendirme testleri, eksik veya geçersiz kimlik bilgilerini (401)
işlem için izni olmayan kimlik bilgilerinden (403)ayırt eder&#46; Ayrıca
imzaları, sona erme zamanını ve belirtecin düzenleyicisiyle hedeflenen alıcısını denetler&#46;
MRTR testleri, kaldırılan Örnekleme örnekleri yerine [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)yalnızca test amaçlı bir
istem sunucusu kullanır&#46; Testler
gerçek stdio ve HTTP çağrılarını, onaylamayı,/reddetmeyi,/iptal etmeyi, kurcalamayı, sürenin dolmasını,
değiştirilen bağımsız değişkenleri, araçlar ve çağıranlar arası devamın reddedilmesini ve
özdeş tekrar oynatmayı sınar&#46; Kimliği doğrulanmış özne testi hâlâ kimlik doğrulama çözümündeki gerçek JWT
doğrulayıcısını kullanır&#46;

## Sınırlamalar

Test paketi gerçek bir model sağlayıcısını, oturum açmayı veya dağıtımı denetlemez&#46;
Test fikstürü kayıtları bellekte tutar; yeniden başlatma bu verileri siler&#46;
Mühürlü durum, aynı isteğin tekrar oynatılarak başka bir kayıt oluşturmasını
engellemez&#46; Üretim ortamındaki değişiklikler kalıcı, çağırana bağlı idempotency ve
işlem başına yetkilendirme gerektirir&#46; Fikstür, dağıtım örneği değildir&#46;

Ek okumalar&#58; [resmî SDK testi](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
ve [yetkilendirme](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Anladıklarınızı kontrol edin

Bir model&#45;istemci testi başarılı olursa hangi yolu denetlemiş olur? Simüle edilmiş model,
gerçek bir MCP istemcisi ve sunucusu üzerinden bir araç isteyip sonucunu alabilir&#46;
Canlı sağlayıcı hesabınızı test etmiş olmaz&#46;

## Özet ve sonraki adım

Sağlayıcıya veri göndermeden araçları, aktarımları ve yetkilendirmeyi denetlemek için yerel kontrolleri
kullanabilirsiniz&#46; Şuraya dönün&#58;
[Test etme ve hata ayıklama](../../08-testing/README.md) kendi kontrolünüzü tasarlamak için&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->