# İçerik güvenliği hesaplayıcısı

Bu ders şu sürümleri hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS kullanın (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 ve
LangChain4j 1.24.1. MCP istemcisi açıkça şunu seçer: `2026-07-28`Streamable HTTP
eski sürüme geri dönüş olmadan.

Bu,
[uygulamalı uygulama dersinin](../../../README.md)60–120 dakika süreceği tahmin edilen isteğe bağlı ileri düzey bir bölümüdür
kurulum, indirmeler ve bulut kaynaklarının hazırlanması hariç. Java konusunda rahat olmalı, bir HTTP MCP sunucusunu çalıştırabilmeli ve ortam değişkenlerini kullanabilmelisiniz.
Java konusunda rahat olmalı, bir HTTP MCP sunucusunu çalıştırabilmeli ve ortam değişkenlerini kullanabilmelisiniz.
Çevrimdışı testler Azure kaynakları gerektirmez; web alıştırması için bir Microsoft
Foundry model dağıtımı, bir Azure Content Safety kaynağı ve çalışan bir
hesap makinesi sunucusu gerekir. Bulut hizmetleri ücret doğurabilir.

Bir istemin tarama, model ve hesap makinesi aracından geçişini izleyecek ve
hangi kontrollerin kimlik doğrulama veya yetkilendirmenin yerini tutmadığını belirleyeceksiniz.
LangChain4j, modeli MCP istemcisine bağlayan bir Java kitaplığıdır. Bir
uç nokta, uygulamanın bir hizmete erişmek için kullandığı adrestir. Model
dağıtımı, bir hizmet uç noktasında kullanılabilir hâle getirilmiş bir modeldir.

## Sistem mimarisi

Bu proje, kullanıcı istemlerini Model Context Protocol aracılığıyla bir hesap makinesi hizmetine iletmeden önce içerik güvenliği denetiminden geçiren bir web uygulamasını gösterir (MCP).

![İstem taramasını, hesap makinesi çağrılarını ve yanıt taramasını gösteren sıralama diyagramı.](../../../../../../translated_images/tr/plant.b079fed84e945b7c.webp)

Diyagramdaki "Uyarıyı göster" adımı, güvenli olmayan bir yanıt için eksiktir:
gösterilen güvenlik analizinde işaretlenen yanıt metni de yer alır.

### Nasıl çalışır

1. **Kullanıcı girdisi**: Kullanıcı, web arayüzüne bir hesaplama istemi girer
2. **İçerik güvenliği taraması (Girdi)**: İstem, Azure Content Safety API tarafından analiz edilir
3. **Güvenlik kararı (Girdi)**:
   - İçerik güvenliyse (şiddet < tüm kategorilerde 2'den düşükse), hesap makinesine iletilir
   - İçerik potansiyel olarak zararlı olarak işaretlenirse işlem durur ve bir uyarı döndürülür
4. **Hesap makinesi entegrasyonu**: Güvenli içerik, MCP hesap makinesi sunucusuyla iletişim kuran LangChain4j tarafından işlenir
5. **İçerik güvenliği taraması (Çıktı)**: Botun yanıtı Azure Content Safety API tarafından analiz edilir
6. **Güvenlik kararı (Çıktı)**:
   - Botun yanıtı güvenliyse kullanıcıya gösterilir
   - Botun yanıtı potansiyel olarak zararlı olarak işaretlenirse yanıt alanında
     bir uyarı gösterilir; ancak görüntülenen güvenlik analizi yine de
     işaretlenen yanıt metnini içerir
7. **Yanıt**: Sonuçlar (güvenliyse) her iki güvenlik analiziyle birlikte kullanıcıya gösterilir

## Hesap makinesi hizmetleriyle Model Context Protocol kullanımı

Bu proje, Model Context Protocol'ün (MCP) LangChain4j'den MCP hesap makinesi hizmetlerini çağırmak için nasıl kullanılacağını gösterir. Uygulama, hesap makinesi işlemlerini sunmak üzere 8080 numaralı bağlantı noktasında çalışan yerel bir MCP sunucusu kullanır.

### Azure Content Safety'yi ayarlama

İçerik güvenliği özelliklerini kullanmadan önce bir Azure Content Safety hizmet kaynağı oluşturmanız gerekir:

1. Şurada oturum açın: [Azure Portal](https://portal.azure.com)
2. "Kaynak oluştur" seçeneğine tıklayın ve "Content Safety" araması yapın
3. "Content Safety" seçeneğini belirleyin ve "Oluştur"a tıklayın
4. Kaynağınız için benzersiz bir ad girin
5. Aboneliğinizi ve kaynak grubunuzu seçin (veya yeni bir kaynak grubu oluşturun)
6. Desteklenen bir bölge seçin (ayrıntılar için [Bölge kullanılabilirliği](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) sayfasına bakın)
7. Uygun bir fiyatlandırma katmanı seçin
8. Kaynağı dağıtmak için "Oluştur"a tıklayın
9. Dağıtım tamamlandığında "Kaynağa git" seçeneğine tıklayın
10. Sol bölmede, "Kaynak Yönetimi" altında "Anahtarlar ve Uç Nokta"yı seçin
11. Bir sonraki adımda kullanmak üzere anahtarlardan birini ve uç nokta URL'sini kopyalayın

### Ortam değişkenlerini yapılandırma

Microsoft Foundry model uç noktasını, API anahtarını ve mevcut
dağıtım adınızı uygulamayı başlatacak terminalde ayarlayın. Aşağıdaki
örnek PowerShell içindir; yer tutucuları yerel olarak değiştirin ve anahtarları asla depoya göndermeyin:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

POSIX kabuğunda şunu kullanın: `export` yerine:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

İçerik güvenliği özellikleri için şunu ayarlayın:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Uygulamanın geçerli kimlik bilgilerine ihtiyacı vardır. Eksik Content Safety ayarları
kimlik doğrulaması yapmayan yer tutucu değerlerin kullanılmasına neden olur; model uç noktası eksikse uygulama da başlatılamaz. Gizli bilgileri istemlere yapıştırmayın veya
bunları içeren terminal çıktısını paylaşmayın.
bunları içeren terminal çıktısını paylaşmayın.

### Hesap makinesi MCP sunucusunu başlatma

Ayrı bir terminalde şu yönergeleri izleyin:
[Java hesap makinesi sunucusu yönergeleri](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
sunucuyu localhost:8080 üzerinde derleyip çalıştırmak için. Uygulamayı kullanırken sunucuyu çalışır durumda tutun. İstemci şu adrese bağlanır:
uygulamayı kullanırken sunucuyu çalışır durumda tutun. İstemci şuraya bağlanır: `http://127.0.0.1:8080/mcp` Streamable
HTTP üzerinden.

## Proje açıklaması

Bu proje, Model Context Protocol'ün (MCP) LangChain4j ile bütünleştirilerek hesap makinesi hizmetlerini çağırmasını gösterir. Başlıca özellikler:

- Temel matematik işlemleri için bir hesap makinesi hizmetine bağlanmak üzere MCP kullanımı
- Hem kullanıcı istemlerinde hem de bot yanıtlarında çift katmanlı içerik güvenliği denetimi
- LangChain4j aracılığıyla dağıtılmış bir Microsoft Foundry modeliyle entegrasyon
- MCP için Streamable HTTP aktarımının kullanılması (LangChain4j `StreamableHttpMcpTransport`)
- Java 25 LTS, Spring Boot 4.1.2 ve LangChain4j 1.24.1 ile geliştirildi

## Derleme ve test

```powershell
mvn clean verify
```

Bunu şu dizinden çalıştırın: `04-PracticalImplementation/samples/java/containerapp` ve
Maven'ın çıktısında şunu görmeyi bekleyin: `BUILD SUCCESS`. Maven veya Java bulunamazsa şu öğeleri kontrol edin:
yüklü sürümleri ve terminali `PATH`; bağımlılık indirmeleri başarısız olursa şunları kontrol edin:
kayıt deposu bağlantısını kontrol edin ve hatayı inceleyip giderdikten sonra yeniden deneyin.

Çevrimdışı testler yerel bir test sunucusu başlatır ve MCP istemcisinin gerekli sürüm ile HTTP üstbilgilerini kullanarak araçları keşfedip listeleyebildiğini ve çağırabildiğini denetler.
Çevrimdışı testler yerel bir test sunucusu başlatır ve MCP istemcisinin gerekli sürüm ile HTTP üstbilgilerini kullanarak araçları keşfedip listeleyebildiğini ve çağırabildiğini denetler.
Diğer testlerde model ve Content Safety hizmetlerinin yerine test ikameleri kullanılır;
böylece Azure olmadan girdi ve çıktı taraması denetlenebilir. Hesap makinesi
araç listesi sabittir; istemci, araç listesi değişikliklerine abone olmaz.

Microsoft Entra ID, Microsoft'un kimlik ve erişim yönetimi hizmetidir.
Canlı Content Safety ve Microsoft Foundry model çağrıları, Entra ID ve Azure
dağıtımı ayrı kimlik bilgileri gerektirir ve ayrı ayrı denetlenmelidir.
Web uygulaması varsayılan olarak şu adrese bağlanır: `127.0.0.1` ; uygulamayı bilgisayarınızın dışından erişime açmadan önce kimlik doğrulamayı ve
HTTP korumalarını gözden geçirin.

## Content Safety entegrasyonu

Proje hem kullanıcı girdilerini hem de sistem yanıtlarını tarar:

1. **Girdi taraması**: Tüm kullanıcı istemleri, işlenmeden önce nefret söylemi, şiddet, kendine zarar verme ve cinsel içerik gibi zararlı içerik kategorileri açısından analiz edilir.

2. **Çıktı taraması**: Sistem, oluşturulan yanıtları şu yöntemle denetler:
   aynı içerik güvenliği filtreleri. Analizde denetlenen metin,
   işaretlenen yanıtlar da dâhil olmak üzere gösterilir.

Tarama riski azaltır ancak tüm zararlı içeriklerin tespit edileceğini
garanti etmez. Hizmetin kategorilerini ve eşiklerini kullanım durumunuza göre gözden geçirin.

## Web istemcisi

Uygulama, kullanıcıların Content Safety Calculator sistemiyle etkileşim kurmasını sağlayan, kullanımı kolay bir web arayüzü içerir:

### Web arayüzü özellikleri

- Hesaplama istemleri girmek için basit ve sezgisel form
- Çift katmanlı içerik güvenliği doğrulaması (girdi ve çıktı)
- İstem ve yanıt güvenliği hakkında gerçek zamanlı geri bildirim
- Kolay anlaşılması için renk kodlu güvenlik göstergeleri
- Çeşitli cihazlarda çalışan sade ve duyarlı tasarım
- Kullanıcılara yol gösteren güvenli istem örnekleri

### Web istemcisini kullanma

1. Uygulamayı başlatın:
   ```sh
   mvn spring-boot:run
   ```

2. Tarayıcınızı açın ve şu adrese gidin: `http://localhost:8087`

3. Sağlanan metin alanına bir hesaplama istemi girin (ör. "24,5 ile 17,3'ün toplamını hesapla")

4. İsteğinizi işlemek için "Gönder"e tıklayın

5. Şunları içerecek sonuçları görüntüleyin:
   - İsteminizin içerik güvenliği analizi
   - Hesaplanan sonuç (istem güvenliyse)
   - Bot yanıtının içerik güvenliği analizi
   - Girdi veya çıktı işaretlendiyse gösterilen tüm güvenlik uyarıları

Yukarıdaki örnekte başarılı bir yanıtın şu sonucu göstermesi gerekir: `41.8`
ve her iki güvenlik analizini de. Modelin ifade biçimi değişebilir. Başlatma başarısız olursa
ortam değişkenlerini kontrol edin ve hesap makinesinin 8080 numaralı bağlantı noktasını dinlediğinden emin olun.
Tarama veya model çağrıları başarısız olursa ilgili uç noktayı, dağıtımı, kimlik bilgilerini ve hizmet erişimini kontrol edin; hataları paylaşırken
kimlik bilgilerini yayımlamayın. Her iki yerel işlemi de durdurmak için her terminalde Ctrl+C tuşlarına basın.
Her iki yerel işlemi de durdurmak için her terminalde Ctrl+C tuşlarına basın.
Bu alıştırma için oluşturduğunuz bulut kaynaklarını işiniz bittiğinde silin.

## Kontrol et ve devam et

**Kontrol:** Girdi taramasından geçmek, oluşturulan yanıtın güvenli olduğu
veya kullanıcının bir aracı çağırmaya yetkili olduğu anlamına gelir mi? Hayır. Uygulama yanıtı
ayrıca tarar; tarama izin vermez veya güvenliği
garanti etmez.

Uygulama istemi tarar, kabul edilen girdi için model ve hesap makinesini çağırır
ve yanıtı tarar. Bu örnek yerel bir gösterimdir; bir
üretim güvenlik sınırı değildir.
Şuraya dön: [ders alıştırması](../../../README.md#exercise) veya devam et:
[en iyi uygulamalar](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->