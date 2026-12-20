# GitHub Copilot uygulamasında MCP sunucularını kullanma

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Önceki:** [12. modüle genel bakış](../README.md)

**Düzey:** Orta. **Süre:** 45–90 dakika; kurulum,
bağımlılık indirmeleri ve bulut kaynaklarının sağlanması hariç.

Bir belge sunucusunu ve yerel bir hesap makinesini
[GitHub Copilot uygulamasına](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Uygulama **ana bilgisayardır;**: MCP istemcisi her sunucuya bağlanır ve seçilen
araçları aracıya sunar. Bir **araç** sunucunun sunduğu bir işlemdir; örneğin
iki sayıyı toplamak gibi. Tek başına bir istem, aracın çalıştığını kanıtlamaz; inceleyin
araç çağrısını ve sonucunu.

Alıştırmalarda iletişim kurmanın iki yolu kullanılır; bunlara **taşıma yöntemleri**. HTTP bir ağ uç noktasına
veya URL'ye bağlanır. stdio ile **stdio**, uygulama yerel bir sunucu
işlemi başlatır ve standart girdi/çıktısı üzerinden mesaj alışverişi yapar.

## Öğrenme hedefleri

- Uygulamada MCP sunucularını bulup yönetin.
- Barındırılan bir belge sunucusuna bağlanın ve araç sonuçlarını kontrol edin.
- Çalıştırılabilir dosya ve bağımsız değişkenlerle yerel bir stdio sunucusu kaydedin.
- Taşıma ayarlarını, kimlik doğrulamayı ve protokol uyumluluğunu birbirinden ayırın.

## Başlamadan önce

Şunlara ihtiyacınız var: [GitHub Copilot uygulaması](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
uygulamayı kullanma izni olan oturum açılmış bir hesap ve MCP sunucuları ekleme izni.
Microsoft Learn alıştırması internet erişimi gerektirir. Hesap makinesi alıştırması
yerel bir oturum, bu deponun bir kopyası ve CPython 3.13.17 gerektirir.
Bulut kaynakları ve API anahtarları gerekmez.

Yerel alıştırma için sanal ortam oluşturun ve
[hesap makinesi örneğinin bağımlılıklarını](../../03-GettingStarted/samples/python/README.md).
uygulama, terminalinizde etkinleştirilmiş ortamı veya çalışma
dizinini devralmayabilir; bu nedenle Python çalıştırılabilir dosyasının ve
`mcp_calculator_server.py`.

Adımlar, [uygulama özelleştirme talimatlarını](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
izler. Ekran görüntüleri eski bir düzeni gösteriyor. Uygulamanın mevcut arayüzü ve bu sunucularla bağlantısı
burada test edilmediğinden etiketler ve istemler farklı olabilir.
Kuruluş politikanız nedeniyle ilerleyemiyorsanız yöneticinize danışın.

## 1. Adım: MCP denetimlerini bulun

1. Uygulamanın kenar çubuğunda **Özelleştir'i**, ve ardından **MCP'yi**.
2. seçin. Kullanılabilir sunuculara göz atın veya özel sunucu ekleme seçeneğini belirleyin.
3. Önceden yüklenmiş bir sunucuyu yönetmek için **Yüklü**.

Resmî talimatlara göre, depo ve CLI yapılandırmalı MCP sunucuları da uygulamada
kullanılabilir. Yapılandırmayı değiştirmeden önce kapsamını kontrol edin: kişisel
bir kurulum ile depoda tanımlanan bir sunucu aynı ayar değildir. VS Code ayarlarını
uygulamaya kopyalamayın ve her istemcinin aynı yapılandırma şemasını kullandığını
varsaymayın.

Kurulumdan önce sunucunun yayıncısını, kaynağını, istediği erişimi ve başlatma komutunu
inceleyin. Yerel sunucu, onu başlatan makinede kod çalıştırır.
Alıştırma için gereken araçları etkinleştirin ve çalıştırmaya izin vermeden önce
araç izinlerini inceleyin. Sunucu eklemenin sınırsız erişim verdiğini
veya her uygulama sürümünün yeniden başlatma gerektirdiğini varsaymayın; durumunu ve yeniden yükleme
talimatlarını kontrol edin.

## 2. Adım: Microsoft Learn'e bağlanın

Sunucu [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
resmî belgelerde arama yapar, makaleleri ve kod örneklerini getirir. Yayınlanan
uç noktası Streamable HTTP kullanır ve kimlik doğrulaması gerektirmez.
Streamable HTTP, yanıtı olay akışı olarak döndürebilir. Sunucu tarafından gönderilen olaylar
(SSE) böyle bir akışta kullanılan biçimdir; eski SSE taşıma yöntemi ise
ayrı bir seçenektir.

1. Uygulamada **Özelleştir** > **MCP**, bölümünde Microsoft Learn'ü arayın. Listede varsa
   seçip kurulum istemlerini inceleyin. Listede yoksa aşağıdaki değerlerle özel
   bir sunucu ekleyin:

   | Ayar | Değer |
   | --- | --- |
   | Ad | `Microsoft Learn` |
   | Taşıma yöntemi | HTTP (Streamable HTTP); eski SSE taşıma yöntemi değil |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Kimlik doğrulama | Yok; kimlik bilgisi eklemeyin |

2. Uç noktayı onaylayıp kurulumu tamamlayın. Ardından **Yüklü**, bölümünde
   bağlantı durumunu ve bildirilen hataları inceleyin.
3. Sunucunun kullanılabildiği bir sohbette şunu gönderin:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Araç çağrısını, bağımsız değişkenlerini ve döndürülen belge
   bağlantılarını inceleyin. Araç sonucu olmadan modelin verdiği yanıt,
   bu bağlantının çalıştığının kanıtı değildir. Araç kullanılamıyorsa yanıtı başarı saymak yerine sunucu durumunu,
   politika kısıtlamalarını ve hataları inceleyin.

Uç nokta, eski `2025-03-26` sürümünü kullanarak sonuç döndürdü.
Uç noktanın `2026-07-28` desteği doğrulanmamıştır; başarılı bir arama, uygulamanızın hangi sürümü kullandığını
göstermez.

Uç noktayı tarayıcıda açmak MCP testi değildir. Learn belgeleri, tarayıcı erişiminin
HTTP 405 döndürebileceğini belirtiyor. Başarısız bir bağlantı, bu herkese açık uç nokta için TLS doğrulamasını devre dışı bırakma veya kimlik bilgisi ekleme
gerekçesi de değildir.

## 3. Adım: Kendi stdio sunucunuzu bağlayın

Şu örneği kullanın: [Python calculator](../../03-GettingStarted/samples/python/README.md).
Şunları sunar: `add`, `subtract`, `multiply`, ayrıca `divide`; API anahtarı gerektirmez
ve veritabanı kullanmaz.

1. Bir terminalde `03-GettingStarted/samples/python` deponuzdaki dizine geçin,
   örnek README dosyasında açıklanan sanal ortamı etkinleştirin ve şunu çalıştırın:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Ortamı etkinleştirdikten sonra aynı komutlar macOS ve Linux'ta da çalışır.
   Şunu bekleyin: `1 passed`. Test, hesap makinesini Python'un `-u` seçeneğiyle
   başlatarak arabelleğe alınmamış çıktıyı sağlar. Test hesap makinesini stdio üzerinden denetler; uygulamaya
   bağlantısını denetlemez. Devam etmeden önce bağımlılık veya test hatalarını giderin.
2. Uygulamada **Özelleştir** > **MCP**, bölümünden aşağıdaki ayarlarla özel bir sunucu ekleyin.
   Alan adları uygulama sürümüne göre değişebilir; aşağıdaki eski ekran görüntüsünde
   stdio taşıma yöntemi **Yerel**.

   | olarak adlandırılmıştır. | Değer |
   | --- | --- |
   | Ad | `Calculator` |
   | Taşıma yöntemi | stdio (Yerel); HTTP veya eski SSE değil |
   | Komut | Sanal ortamınızdaki Python çalıştırılabilir dosyasının mutlak yolu |
   | Bağımsız değişkenler | `-u`, ardından `mcp_calculator_server.py`için mutlak yol; iki ayrı bağımsız değişken olarak |
   | Ortam değişkenleri | Bu örnek için gerekmez |

   Örneğin Windows'ta komut şu olabilir:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   komut dosyası bağımsız değişkeni ise şu olabilir:
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Her ikisini de kendi yollarınızla değiştirin. Bir yolda boşluk varsa
   çalıştırılabilir dosyayı bağımsız değişkenlerinden ayrı tutun. Komut dosyası yolundan önce `-u` ekleyin;
   ve formun bağımsız değişken girme kurallarına uyarak komut dosyası yolunu tek bir bağımsız değişken olarak koruyun.
   Bu yapılandırma, uygulamanın sunucu işlemini testten ayrı olarak ayarlar.

   ![Yerel taşıma yöntemi, komut, bağımsız değişkenler ve ortam değişkenlerini gösteren eski bir özel sunucu formunun ekran görüntüsü.](../../../../translated_images/tr/config-stdio.7f605ca4d41a23a1.webp)

   Ekran görüntüsündeki dosya sistemi sunucusuna ait yer tutucular bu
   hesap makinesi alıştırmasında kullanılacak değerler değildir. Ana bilgisayar stdio işlemini başlatır; ayrı bir
   HTTP dinleyicisi başlatmayın veya URL girmeyin. Windows dışında, işletim sisteminize uygun sanal
   ortam Python çalıştırılabilir dosyasını seçin.

3. Yapılandırmayı kaydedin ve sunucu durumuyla sunulan araçları inceleyin.
4. Sunucunun kullanılabildiği bir sohbette şunu gönderin:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Şunları doğrulayın: `add` çağrı gerçekten bu bağımsız değişkenlerle çalıştı ve
   şunu döndürdü: `8`. İsteğe bağlı olarak `divide`ile tekrarlayın; `a=10` ve `b=0`kullanarak
   araç hatasını geçerli bir sonuç olarak yorumlamak yerine inceleyin.

stdio için MCP mesajları stdout üzerinden taşınır. Sunucu tanılama bilgileri ise stderr'e
yazılmalıdır. Bir terminalde MCP girdisi bekleyen işlem, başarısızlığı veya başarıyı kanıtlamaz;
keşif, listeleme ve çağrıyı denetlemek için MCP istemcisi kullanın.

Uygulama ile hesap makinesi arasındaki bağlantı ve hataların sunuluş biçimi burada
test edilmedi. Bağımsız test, yüklediğiniz uygulamanın hangi sürümü
kullanacağını göstermez.

## 4. Adım: Kimlik doğrulamayı ve ortam değişkenlerini yapılandırın

Kimlik doğrulama gerektiren bir HTTP sunucusu için sağlayıcının
talimatlarını izleyin. Sağlayıcı OAuth gerektiriyorsa ana bilgisayarın desteklediği OAuth oturum açma akışını tercih edin. OAuth, bir hizmete sınırlı erişim vermeye yönelik
bir protokoldür. OAuth
istemci kimliği, istemciyi tanımlar; erişim
belirteci değildir ve tek başına girilmesi yetkilendirme işlemini tamamlamaz.

Sağlayıcı açıkça API anahtarı başlığı gerektiriyorsa bunu yalnızca
ilgili sunucu yapılandırmasına girin ve ana bilgisayarın nasıl sakladığını doğrulayın. Belirteçleri
istemlere, ekran görüntülerine, kaynak koda veya paylaşılan yapılandırmaya yapıştırmayın. Uzak uç noktalar için
HTTPS kullanın; geliştirme amaçlı HTTP dinleyicilerini istemciyi çalıştıran makinedeki
loopback arayüzüne bağlayın.

![URL'yi, başlıkları ve isteğe bağlı OAuth istemci kimliği alanını gösteren eski bir HTTP sunucusu formunun ekran görüntüsü.](../../../../translated_images/tr/config-http.b30537274d2c549a.webp)

Bu eski form, taşıma yöntemine özgü alanları gösterir; her sağlayıcının OAuth akışının
desteklendiğini doğrulamaz. Kimlik bilgilerinin saklanması, OAuth kaydı,
belirteç yenileme ve kimliği doğrulanmış bağlantılar burada test edilmedi.

stdio için gerekli ortam değişkenlerini, komut bağımsız değişkenlerine
gizli bilgiler koymak yerine alt sürece iletin. Etkileşimli kabuktaki rastgele değişkenlerin
devralındığını varsaymayın. Hesap makinesi gizli bilgi gerektirmez.
Kimlik bilgisi gerekmese bile sunucu izinlerini inceleyin.

## Protokol uyumluluğunu ayrıca kontrol edin

MCP [2026-07-28 belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/)
temel alınan referanstır; her ana bilgisayar ve harici hizmet için genel bir uyumluluk iddiası değildir.

- [Sürüm oluşturma](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  her modern istekte protokol meta verisi bulunur; el sıkışma `initialize`
  yoktur. Sunucular şu yöntemi uygular: `server/discover`; istemciler desteklenen sürümleri ve yetenekleri öğrenmek için bunu kullanabilir.
  öğrenmek için kullanabilir.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  isteklerinde POST, sürüm ve yöntem başlıkları ile eşleşen istek meta verileri kullanılır.
  `tools/call` Ayrıca `Mcp-Name`gerekir. Protokol oturumları ve eski GET SSE
  akışı kaldırılmıştır. Bununla birlikte bir isteğin yanıtı hâlâ SSE akışı olabilir.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  yerel bir alt sürecin stdin ve stdout üzerinden iletişim kurmasıdır. stdio'yu
  seçmek tek başına modern protokolü seçmez.

Eski **SSE** taşıma seçeneği, bir
Streamable HTTP isteğine verilen SSE yanıtıyla aynı değildir. Bu seçeneği yalnızca uyumlu bir istemciyle
eski bir hizmete bilerek bağlanırken kullanın. Eski bağlantıları eski olarak kaydedin;
modern uyumluluğun kanıtı olarak göstermeyin.

Hesap makinesinin bağımsız testi modern keşif ve çağrıları denetler; uygulamanın hangi
sürümü seçtiğini kanıtlamaz. Kendi bağlantınız için ana bilgisayar
derlemesini, sunucu sürümünü, taşıma yöntemini, gözlemlenen protokol sürümünü, araç bağımsız değişkenlerini
ve sonucu veya hatayı kaydedin. SDK sürümleri ve yeşil bağlantı göstergesi, ağ üzerinden iletilen verilerin
kanıtı değildir.

## Sorun giderme

| Belirti | Kontrol edilecekler |
| --- | --- |
| Microsoft Learn listede görünmüyor | Yukarıdaki URL'yi kullanarak özel bir HTTP sunucusu olarak ekleyin; kuruluş politikasını ve ağ erişimini kontrol edin. |
| Hesap makinesi başlatılamıyor | Python ve komut dosyası için mutlak yolları, seçilen stdio taşıma yöntemini ve bağımlılıkların bu Python ortamına yüklenip yüklenmediğini kontrol edin. pytest komutunu yeniden çalıştırın. |
| Hesap makinesi testi şu noktada zaman aşımına uğruyor: `server/discover` | Python ve SDK sürümlerinizi kontrol edip testi tekrarlayın. Test sunucuyu şu seçenekle başlatır: `-u`; sorun devam ederse bağlantının çalıştığını varsaymak yerine hatayı kaydedin. |
| Uygulamanın hesap makinesi bağlantısı zaman aşımına uğruyor | Uygulamanın sunucu bağımsız değişkenlerinde komut dosyası yolundan önce `-u` geldiğini kontrol edin. Bağlantı yine başarısız olursa sunucu durumunu ve hatayı inceleyin. |
| Araç sohbette kullanılamıyor | Sunucu durumunu ve etkin araçları **Yüklü**, bölümünde kontrol edin; ardından izin istemlerini veya hataları inceleyin. Sohbetin sunucunun kullanılabildiği ortamı kullandığını doğrulayın. |
| Yanıtta araç çağrısı yok | Belirtilen aracı açıkça isteyin ve çağrıyı inceleyin. Yardım almadan üretilmiş bir yanıtı başarılı bağlantı olarak değerlendirmeyin. |
| Sıfıra bölme hata veriyor | Bu beklenen bir durumdur: örnek, böleni sıfır olan işlemleri reddeder. Başarılı sonuç için sıfır olmayan bir bölen deneyin. |

Bir hatayı aşmak için TLS doğrulamasını devre dışı bırakmayın veya kimlik bilgilerini paylaşmayın.

## Özet

Barındırılan bir HTTP sunucusunu ve yerel bir stdio sunucusunu nasıl yapılandıracağınızı,
ardından gerçek bir araç çağrısını doğrulanmamış bir yanıttan nasıl ayıracağınızı öğrendiniz. Kendi hizmetlerinizi bağlarken
kimlik doğrulamayı, araç izinlerini ve protokol uyumluluğunu ayrı ayrı
kontrol edin.

Son bir kontrol olarak, başarılı bir `add` sonucun uygulamanın
kullandığını `2026-07-28`kanıtlamadığını açıklayın: uyumlu eski bir bağlantı da aynı sonucu verebilir.
İşiniz bittiğinde, artık gerekmiyorsa hesap makinesi sunucusunu **Özelleştir** >
**Yüklü** bölümünden devre dışı bırakın veya kaldırın.

Şuraya dönün: [modüle genel bakış](../README.md#finish-the-journey) bir
sonraki proje seçmek veya öğrendiklerinizi paylaşmak için.

## Ek kaynaklar

- [GitHub Copilot uygulamasını özelleştirme](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Uygulama deposu yapılandırma başvurusu](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Uygulama deposu ayarları için `.github/github-app.yml` kullanır; bunun bir MCP sunucusu yapılandırma şeması
  olduğunu varsaymayın.
- [Microsoft Learn MCP Sunucusu](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP topluluk iletişim kanalları](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->