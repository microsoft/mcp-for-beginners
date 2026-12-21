# Pratik uygulama

[![MCP uygulamalarını oluşturun, test edin ve dağıtın](../../../translated_images/tr/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Videoda daha eski SDK sözdizimi gösteriliyorsa aşağıdaki sürümlenmiş kaynak kodu kullanın.

Bu bölümde MCP kavramlarını çalışan araçlara, kaynaklara, istemlere ve
istemcilere dönüştüreceğiz. Yerel bir örnekle başlayın, protokol davranışını
uygulayın ve ardından uzak dağıtım için gereken ek denetimleri değerlendirin.

Bu ders şu hedefi ele alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Orta. **Tahmini uygulama süresi:** 60–120 dakika;
kurulum, indirme ve bulut kaynaklarının sağlanması hariç.

## Başlamadan önce

Önce [test](../03-GettingStarted/08-testing/README.md) ve
[dağıtım](../03-GettingStarted/09-deployment/README.md) derslerini tamamlayın.
Yerel bir sunucuyu çalıştırabilmeli, bir aracı çağırmak için istemci kullanabilmeli ve
uzaktan erişimin neden kimlik doğrulaması ve yetkilendirme gerektirdiğini açıklayabilmelisiniz. Okuyabildiğiniz
bir dili seçin; her çalışma ortamını kurmanız gerekmez.

Bir **SDK** (yazılım geliştirme kiti) yazılım geliştirmek için kullanılan bir kitaplıklar kümesidir.
stdio **standart girdi** (çıktı/bir istemcinin mesajları) başlattığı bir süreçle alışveriş etmesini sağlar. Bir
önbellek **sonucun yeniden kullanılma olasılığı için onu saklar;** önbellek meta verileri, istemciye sonucu yeniden kullanıp kullanamayacağını ve ne kadar süreyle kullanabileceğini bildirir. Bir
ağ geçidi
**istemci ile sunucu arasında yer alır ve ağ** isteklerini denetleyebilir veya yönlendirebilir.
öğrenme hedefleri

## Bu dersin sonunda şunları yapabileceksiniz:

Resmî bir SDK ile MCP özelliklerini uygulamak.

- Gerçek istemci-sunucu etkileşimlerini hata ayıklamak ve test etmek.
- Yeniden kullanılabilir araçlar, kaynaklar ve istemler oluşturmak.
- Birden çok aracı birleştiren bir iş akışı tasarlamak.
- Sayfalandırmayı, hata işlemeyi ve uzak dağıtım sınırlarını açıklamak.
- Uygulama: bir örnek seçin

## Bir satır seçin ve kurulum ile test yönergelerini izleyin. Sunucu ve istemciyi

1. birlikte görmek istiyorsanız Python iyi bir başlangıç noktasıdır.
   Kayıtlı bir aracı bulun ve istemci çağrısından başlayarak girdilerini izleyin
2. ve sonucu inceleyin. Ardından, örnek sunuyorsa bir kaynak veya istem bulun.
   Örneğin testlerinde geçersiz girdi denetimi çalıştırın. Hatanın
3. bir doğrulama hatası mı, araç hatası mı yoksa bağlantı sorunu mu olduğunu belirleyin.
   Alıştırma ve aşağıdaki bilgi kontrolü için buraya dönün.
4. Örnek README dosyalarında PowerShell komutları kullanılır; bunları belirtilen

dizinlerden çalıştırın. Kurulum ve bağımlılıklar dile göre değişir.
Örnek

| SDK hedefi | Çalışma ortamı hedefi | Odak | C |
| --- | --- | --- | --- |
| [.NET SDK#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | HTTP sunucusu ve yerel Aspire orkestrasyonu `10.0.404` | Java |
| [Java SDK](samples/java/containerapp/README.md) | , Spring AI `2.2.0`JDK `2.1.0` | , Maven `25.0.5.1+2`Spring tümleştirmesi ve sağlayıcı sınırları `3.9.16` | JavaScript |
| [Modüler sunucu](samples/javascript/README.md) | istemcisi/Node.js `2.4.0` | Tamamlama aracı, kaynak şablonu, olaylar `26.14.0` | TypeScript |
| [Modüler sunucu](samples/typescript/README.md) | istemcisi/Node.js `2.4.0` | Türlenmiş karşılık ve paylaşılan protokol testleri `26.14.0` | Python |
| [CPython](samples/python/README.md) | `mcp` `2.3.0` | Araçlar, kaynaklar, istemler, tam istemci `3.13.17` | Sayfalandırma |
| [CPython](pagination/README.md) | `mcp` `2.3.0` | Sınırlandırılmış katalog sayfaları ve doğrulanmış imleçler `3.13.17` | Önbelleğe alma |
| [CPython](caching/README.md) | `mcp` `2.3.0` | ve `3.13.17` | `ttlMs` ipuçları, önbellek modları, paylaşılan depolar `cacheScope` Bunlar doğrulama hedefleridir; her harici ana bilgisayarın veya |

hizmetin bu sürümü destekleyeceği garantisi değildir. SDK sürümleri ile protokol sürümleri
farklı sürüm numaralarıdır. Her örneğin kendi kurulum ve kanıt yönergelerini izleyin.
Node ve Python tamamlama araçları

ve simüle edilmiş yanıtları kullanır. `demo-model` Bir sağlayıcıyı çağırmaz ve gerçek model kalitesini, gecikmeyi veya belirteç
kullanımını kanıtlamaz. Uygun durumlarda testler sağlayıcı sınırlarına sahte bağımlılıklar ekler; canlı bulut çağrıları
ayrı denetimler olarak kalır.
Resmî başvuru kaynakları:

SDK'ya genel bakış

- [C](https://modelcontextprotocol.io/docs/sdk)
- [SDK# Java SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/java-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Geçerli belirtim](https://github.com/modelcontextprotocol/python-sdk)
- [Sunucu ilkellerini uygulayın](https://modelcontextprotocol.io/specification/2026-07-28/)

## Kaynaklar

**URI'ler aracılığıyla bağlam sunar. Kaynakları veya kaynak şablonlarını listeleyin,** ardından belirli bir URI'yi okuyun. Python örneği şunları sunar:
ve bir `models://` şablonu. Veriler herkese açık değilse kaynak erişimi için yine de yetkilendirme gerekir.
`greeting://{name}` İstemler
bir uygulamanın modele sunabileceği yeniden kullanılabilir mesajlar sağlar.

**Python** isteminde sağlanan kod bir inceleme isteğine eklenir;
kodu çalıştırmaz veya incelemeyi kendisi gerçekleştirmez. `review_code` Araçlar
girdi şemalarına sahip çağrılabilir işlemler sunar. Model bir

**çağrı önerebilir; ancak yürütmeyi, kullanıcı onayını ve erişimi ana bilgisayar denetler. Bağımsız değişkenleri doğrulayın,** istenen işlemi yetkilendirin ve hata durumunda görünür bir hata döndürün.
Tek başına şema doğrulaması bir eyleme yetki vermez.
Daha eski
parçalarını, başlatma ve sunucudan istemciye geri çağrı parçalarını kopyalamak yerine bağlantılı kaynak kodunu okuyun.

Node örneklerinde modüler SDK kaydı ve modern `.tool(...)`giriş noktası kullanılır. Python istemcisi
sürümünü sabitler ve SDK'sının sentetik sabitlenmiş-keşif önbelleğini kullanmamak için keşif isteğini açıkça gönderir.
Protokol davranışını test edin `serveStdio` Modern protokolde
, veya
kullanılmaz. Her istek kendi

## sürümünü ve istemci meta verilerini taşır. Sunucular

uygular, `initialize`,
`notifications/initialized`sunucu meta verilerini döndürür ve desteklenmeyen sürümleri reddeder. `Mcp-Session-Id`Testler gerçek istemcileri ve sunucuları başlatır. Bazıları süreçler arasında
stdio üzerinden mesaj alışverişi yapar; diğerleri kendi makinenizde kalan `server/discover`döngüsel bağlantı adresine HTTP istekleri gönderir. Bazı testler, yalnızca Inspector'ın
biçimlendirilmiş görünümünü değil, sonuç türü ve önbellek meta verileri dahil

özgün mesajları da inceler.
Node paylaşılan paketi her iki dil varyantını da kurar, TypeScript'i derler
ve JavaScript'ten bir kez çalıştırır. Python paketi ayrıca sayfalandırma
ve önbelleğe alma programlarını başlatır. Kesin komutlar için README dosyalarını izleyin.
stdio sunucularında günlükleri stdout dışında tutun. Yeniden denemeden önce hatayı teşhis edin;

uygulama işlem anahtarı ve uzlaştırma olmadan bir yazma işlemini yeniden denemek yan etkisini
tekrarlayabilir. İşlem anahtarı, uygulamanın aynı yazma işleminin yeniden denemelerini tanımak için
kullandığı bir tanımlayıcıdır; bu korumanın işe yaraması için sunucunun anahtarı denetleyip kaydetmesi gerekir.

Uzlaştırma, sonraki adıma karar vermeden önce yazma işleminin
zaten etkili olup olmadığını denetlemek demektir. Daha büyük
listelemeler için
sayfalandırma alıştırmasını
izleyin.
Inspector CLI kurulumu
Inspector, bir MCP sunucusuna istek göndermek için kullanılan isteğe bağlı bir araçtır; [örnek testlerinde gerekmez. Inspector'ı derlemek için](pagination/README.md).

## kaynak koddan derleme yönergelerini

izleyin
ardından PowerShell'de CLI yolunu ayarlayın: [Seçtiğiniz örnek dizinine dönün ve belgelenen CLI komutlarını çalıştırın.](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
Her zaman `2.18.0`belirtin: geçici komutlar aksi durumda

```powershell
$env:INSPECTOR_CLI = $inspector
```

varsayılan olarak eski sürümü kullanır.
Milisaniye cinsinden süre alır. Birden çok `--protocol-era modern`bağımsız değişken için değişken sayıda değer alan tek bir
seçenek kullanın. `--connect-timeout 15000` Bu işlem CLI'yi derler, etkileşimli web uygulamasını değil. Yalnızca
`--tool-arg` hassas olmayan örnek verileri kullanın ve özel verilerle çalışmadan önce bağımlılıkları gözden geçirin. `key=value` Uzak dağıtımı güvenli hâle getirin

Yerel stdio örnekleri, güvenilir süreç başlatmaya dayanır. Bunlardan birini bir
ağ dinleyicisinin arkasına taşımak otomatik olarak kimlik doğrulaması veya yetkilendirme eklemez.

## Streamable HTTP için her isteğin eşleşen

bilgileri ve gerektiği durumlarda
başlıkları taşıması gerekir. Bir ağ geçidi gövdeyi ve gerekli
meta verileri korumalı, uygun kimlik doğrulama sorgulamasını doğrulamalı veya iletmeli ve `Mcp-Method` kaldırılmış oturum kimliği ya da eski
akışını yeniden devreye sokmamalıdır. `Mcp-Name` Azure API Management, bir ağ geçidi örneğidir. İlkeler uygulayabilir ve
istek hızlarını sınırlayabilir; ancak sunucu yine de belirtecin kendisi için verildiğini
ve çağıranın istenen işlemi gerçekleştirebileceğini denetlemelidir. Başka bir kaynağa yönelik belirteci doğrudan bir alt hizmete iletmeyin. `/sse` Kimlik bilgilerini ve hassas istek gövdelerini günlüklerden çıkarın.

Yerel örnek başarıyla çalıştıktan sonra bu dağıtım alıştırmasını uygulayın:
HTTP örneğini seçin ve gerçek bağlantı noktasını, uç noktasını ve çalışma ortamını belgeleyin.
Eski ve protokolle uyumlu olduğu varsayılan harici bir şablon yerine güncel kaynak kodu
paketleyin. Gizli bilgileri platformun gizli bilgi deposunda tutun.
Herkese açık erişimi açmadan önce HTTPS ve yetkilendirmeyi yapılandırın. Belirtecin

bu sunucu için verildiğini ve yalnızca çağıranın ihtiyaç duyduğu izinleri sağladığını denetleyin.

1. Ağ geçidinin istek
2. başlıklarını işleme biçimini ve istek boyutlarına
   yürütme süresine ve hızlara sınırlar koyun.
3. Gerçek bir SDK istemcisinden ağ geçidi üzerinden keşfi ve izin verilen bir işlemi doğrulayın.
   Ayrıca eksik belirteçlerin, yanlış hedef kitlelerin, yetersiz
   izinlerin ve çakışan yöntem
4. adı başlıklarının hata verdiğini doğrulayın./Belirteçleri veya ham özel içeriği günlüğe kaydetmeden temizleme, kimlik bilgisi döndürme ve gözlemlenebilirlik işlemlerini
   deneyin.
5. Yerel örnekler uzak dağıtım, kimlik sağlayıcısı
   veya ağ geçidi ilkesi yapılandırmaz. Bir hizmeti kullanıma açmadan önce her birini ayrı ayrı doğrulayın.
   Kaynak sağlama maliyet doğurabilir; bir test aboneliği kullanın ve/kaynakları temizleyin.
6. Dağıtımdan önce
   yetkilendirme belirtimine

ve
güvenlik derslerine
bakın.
Alıştırma

Alanınızdaki bir sorun için iş akışı tasarlayın: [Üç veya dört yararlı işlemi ve bunlar için gereken izinleri belirleyin.](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
Ana bilgisayarın, model sağlayıcısının, MCP istemcisinin ve sunucunun nasıl etkileştiğini çizin. [Çalıştırılabilir bir örneğin gerçek SDK desenini kullanarak bir işlemi uygulayın.](../02-Security/README.md) Ek yetki vermeden işlemin nasıl kullanılacağını açıklayan bir istem ekleyin.

## Başarılı yürütmeyi, geçersiz girdiyi, reddetmeyi ve yinelenen isteği test edin.

Hangi durumun açık bir tanıtıcıya, sona erme süresine veya işlem anahtarına ihtiyaç duyduğuna karar verin.

1. Anlayışınızı sınayın
2. Araç, kaynak ve istem arasındaki fark nedir?
3. Tek başına şema doğrulaması neden bir araç çağrısına yetki vermez?
4. İstemci sayfalandırma imleciyle ne yapmalıdır?
5. Yanıt
6. Araç bir işlemi gerçekleştirir, kaynak bağlam sağlar ve

## istem yeniden kullanılabilir mesajlar sağlar. Yetkilendirme, çağıranın işlemi

1. gerçekleştirip gerçekleştiremeyeceğine ayrıca karar verir. Sunucu sonraki imleci döndürmeyene kadar
2. imleci değiştirmeden geri gönderin.
3. Özet ve sonraki adımlar

**Yerel bir MCP işlemini izlediniz ve ağ:** sınırında nelerin değiştiğini değerlendirdiniz. Odaklı isteğe bağlı alıştırmalar için
sayfalandırma
ve
önbelleğe alma

## ile devam edin; ardından öğrendiklerinizi

en iyi uygulamalarda
ve [örnek olay incelemelerinde](pagination/README.md) uygulayın. Daha kapsamlı, isteğe bağlı bir konu dalı için bkz.
[ileri düzey konular](caching/README.md) .
Önceki ders
[MCP sunucularını dağıtma](../08-BestPractices/README.md) Uygulamalı uygulama
[MCP uygulamalarını oluşturun, test edin ve dağıtın](../09-CaseStudy/README.md)Videoda daha eski SDK sözdizimi gösteriliyorsa aşağıdaki sürümlenmiş kaynak kodu kullanın.
[Bu bölümde MCP kavramlarını çalışan araçlara, kaynaklara, istemlere ve](../05-AdvancedTopics/README.md).

**istemcilere dönüştüreceğiz. Yerel bir örnekle başlayın, protokol davranışını:** [uygulayın ve ardından uzak dağıtım için gereken ek denetimleri değerlendirin.](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->