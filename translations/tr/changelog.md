# Değişiklik Günlüğü: MCP'yi Yeni Başlayanlar İçin Müfredat

Bu belge, Model Context Protocol'de yapılan tüm önemli değişikliklerin kaydını tutar (MCP) Yeni Başlayanlar İçin müfredatı. Değişiklikler ters kronolojik sırayla belgelenir (en yeni değişiklikler önce).

## 10 Aralık 2026

### Araçları, model örneklerini ve bağımlılıkları yenile

- İsteğe bağlı bir [yerel kod arama alıştırması](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  geçici bir depo ve Python stdio istemcisi ile sunucusu kullanarak. Alıştırma
  süreç izinlerini, yerel önbellekleri ve model verilerinin açığa çıkmasını açıklar.
- Güncel Inspector yönergeleri ve çalıştırılabilir komutlar, yamalanmış
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Önceki 2.17.0 sürümü şu uyarıdan etkileniyor:
  [üst kaynaklı güvenlik duyurusu](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Geçmiş doğrulama kayıtlarında, test edilen sürümler korunur.
- Foundry Toolbox yapılandırmasındaki kullanım dışı model örneklerini
  ve [doğrudan üretim dersi](./05-AdvancedTopics/mcp-sampling/README.md)
  örnekleriyle değiştirdi `gpt-5.6-sol`. Üretim örneğinde temperature yerine Responses API reasoning
  effort kullanılıyor ve çıktı belirteci sınırları açıklanıyor.
- Etkilenen örneklerde OpenAI, httpx2 ve Azure Identity bağımlılıkları güncellendi.
  Modül 10 artık kilit dosyası tutarlılığını denetliyor ve CI'da dondurulmuş `uv` ve
  karma değeriyle denetlenmiş `pip` kurulumları doğruluyor.
- Modül 11'in `httpx2` sürümü `2.17.1`olarak sabitlendi; belgelenen
  Python 3.13 çalışma ortamıyla uyumlu hale getirildi ve zaman uyumsuz Azure Identity'nin gerektirdiği `aiohttp`sürümü eklendi.
- Düzeltildi: [C# istemci dersindeki](./03-GettingStarted/02-client/README.md)
  resmî istem ve kaynak örneklerine giden bağlantılar.

## 5 Aralık 2026

### Kamuya açık kullanıma hazırlık bulgularını ele al

- Değiştirilemez `cross-spawn` geçersiz kılma sürümü, üst kaynakta yayımlanan 7.1.1 sürümüne güncellendi
  işlemesine ve etkilenen npm kilit dosyalarının şu sorun için yenilenmesine
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Bu, yeni yayımlanan güvenlik duyurusu için önceki 7.1.0 azaltımının yerini alır;
  tarihli geçiş kaydı değişmeden kalır.
- Sağlayıcı isteklerini iletmeden önce onaylanmamış baggage özelliklerini kaldırdı
  ve hem yerel belirteç uç noktalarında birden fazla istemci kimlik doğrulama yönteminin kullanımını
  reddetti. Python ve TypeScript regresyon testleri düzeltmeleri kapsıyor.
- Microsoft güvenlik raporlama şablonunu güncelledi ve yerel
  ortam varyantlarını, iç içe derleme çıktılarını ve pytest önbelleklerini yok sayarken
  ortam şablonlarını korudu.
- Oluşturulmuş üç MCP Apps dosyasını kaynak denetiminden kaldırdı. Örneğin
  yönergeleri artık başlangıçtan önce arayüz paketinin derlenmesini sağlıyor; temiz derleme ve
  SDK destekli kaynak testi gerekli çıktıyı yeniden oluşturuyor.
- Güncel uygunluk özetlerini düzeltti, README'deki örnek CI
  kanıtını en son 37/37 ana dal çalıştırmasına göre yeniledi ve bozuk iki Watch
  ve Star rozet hedefini değiştirdi. Önceki tarihli denetim sonuçları değişmedi.

### istemci/sunucu uygunluk kapısını tamamla

- 32 zorunlu üst kaynak istemci senaryosunun tamamı için, başarısızlık tabanı olmadan ve senaryo başına ağ kayıtlarını koruyarak, yalnızca döngü geri beslemeli bir Python SDK sürücüsü eklendi.
  32 zorunlu üst kaynak istemci senaryosu için, başarısızlık tabanı olmadan, yalnızca döngü geri beslemeli bir Python SDK sürücüsü eklendi ve senaryo başına ağ kayıtları korundu.
- Tam olarak eksik meta veri denetiminde başarısız olması gereken olumsuz bir istemci eklendi.
  Çalıştırıcı testleri eksik kanıtları, beklenmeyen başarıları ve ilgisiz hataları reddediyor.
- Kanonik Python ağ geçidindeki abonelik yanıtlarının arabelleğe alınması düzeltildi ve
  kopya kimliği meta verileri eklendi. Dört denetim artık başarılı; taban değeri
  34'ten 30'a indi. Kalan eksiklikler açıkça belirtiliyor; uygunluğun tümüyle sağlandığı iddia edilmiyor.
- Daha sonra yapılan döngü geri beslemeli Origin düzeltmesi taban değerini 29 denetime indiriyor;
  her biri `not implemented in lesson scope`olarak etiketlenmiştir. Ayrı başvuru
  fikstürü, bir taban değer olmadan 37/37 zorunlu sunucu senaryosunu geçiyor; bu
  sonuç, sepet dersi örneğinin uygunluğunu onaylamaz.
- Güncellendi: [kapı belgeleri](./.github/conformance/README.md), test
  dersi, yetenek matrisi ve uygulama raporu. Bu,
  önceki yalnızca sunucu kapısı iddiasının yerini alır; geçmiş sonuçlar Git geçmişinde korunur.

### Tarihli uzak birlikte çalışabilirlik kanıtlarını koru

- Eklendi: [Microsoft Learn ağ gözlemleri](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  reddedilen bir Temmuz keşif yoklaması ve araçları listeleyen, 2025-06-18 tarihinde anlaşmaya varılmış ayrı ve açıkça belirtilen eski tip bir bağlantı.
  Araç çağrısı veya kimlik bilgisi yok.
- İsteğe bağlı bir gözlemleyici ve sessiz sürüm düşürmeyi reddeden, yetkilendirme hatalarını ayıran
  ve eski bir kataloğun Temmuz kanıtı olarak sunulmasını önleyen beş çevrimdışı test eklendi.
  Bir yakalama değiştiğinde örnek CI da testleri yeniden çalıştırıyor.
- Yetenek matrisi ve uygulama raporu güncellendi;
  Foundry barındırılan uç nokta uyarıları ve 3 Aralık gözlemi korundu.

## 4 Aralık 2026

### Karar özetindeki üretim eksikliklerini gider

- Her biri yerel fikstürler ve olumsuz testler içeren uygulamalı laboratuvarlar eklendi:
  - [Kalıcı Görevler](./05-AdvancedTopics/mcp-tasks/README.md): isteğe bağlı,
    kalıcı tutamaçlar, `tasks/update` girdi, iptal niyeti ve
    erişimi reddedilen farklı bir çağıran.
  - [Ağ geçidi ilkesi](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    yönlendirme ve `Mcp-Param-*` gövdeyle karşılaştırılarak denetlenen üstbilgiler, kapsam yükseltme
    ve W3C iz bağlamı.
  - [Kurumsal kimlik doğrulama seçmeli dersi](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    kullanıcı yetkilendirmesi, istemci kimlik bilgileri ve EMA ID-JAG alışverişi;
    üç farklı hedef kitleyle.
  - [Keşfetmek güvenmek değildir](./06-CommunityContributions/discover-vs-trust/README.md):
    yerel `server.json` doğrulama, aşamaya göre etiketlenmiş Beta uzantıları ve
    güvenilir bir beceriyi değiştirilmiş bir beceriyle karşılaştıran bir Skills seçmeli dersi.
  - [Kasım ayındaki bir eş uygulamaya geç](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    eski ve yeni izler, sessiz sürüm düşürmede hata ve her
    dil için bir geçiş kartı. Python, TypeScript, C#, Rust ve Java çözümleri aynı dondurulmuş eşleri kendi SDK'larıyla çalıştırır ve her biri izin
    hatasının daha eski sürümün seçilmesine asla yol açmadığını kanıtlar.
    iki gerçek kopya
  - [ve](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    araç tasarımı [iki gerçek kopya ve araç tasarımı](./08-BestPractices/tool-design/README.md).
- Mevcut dersler genişletildi:
  - 3.18'e URL modunda bir onay akışı eklendi.
  - 3.19'a uygulama düzeyinde tekilleştirme ve ağ kaydedici eklendi.
  - 5.4 artık açık bağımsız değişkenleri, kaynak URI'lerini ve yetkilendirmeyi öne çıkarıyor.
  - 5.6'nın başlığı "Doğrudan bir model çağır" olarak değiştirildi.
  - 3.2 ve 3.13'teki yaşam döngüsü cümleleri artık evrensel bir ilk
    istek olduğunu iddia etmiyor.
- Durumsuz çekirdek dersi Java ve Rust'a, çoklu gidiş-dönüş dersi ise Java'ya taşındı. Beş dilin tümü artık örnek CI'da ortak bir ağ dökümünü yeniden oynatıyor.
  Durumsuz çekirdek dersi Java ve Rust'a, çoklu gidiş-dönüş dersi ise Java'ya taşındı. Beş dilin tümü artık örnek CI'da ortak bir ağ dökümünü yeniden oynatıyor.
  Durumsuz çekirdek dersi Java ve Rust'a, çoklu gidiş-dönüş dersi ise Java'ya taşındı. Beş dilin tümü artık örnek CI'da ortak bir ağ dökümünü yeniden oynatıyor.
- TypeScript SDK 2.4.0'ın `serveStdio` ilk modern istekten sonra protokol sürümünü denetlemeyi bıraktığı bulundu.
  TypeScript durumsuz çekirdek örneğine,
  döndüren ve `-32022`sonuç veren, her istek için etiketlenmiş bir denetim eklendi.
  [TypeScript geçiş kartı](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  nedenini açıklıyor.
- C# örnekleri ve testleri `ModelContextProtocol` 2.4.0'tan 2.4.1'e güncellendi.
- Şu sürüme sabitlenmiş bir üst kaynak uygunluk iş akışı eklendi:
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. 3.17 dersindeki sunucuyu
  bilinen hataların kaydedilmiş bir taban çizgisine göre çalıştırır; fikstür
  sunucusunun gerekli her senaryoyu geçmesini ve kasıtlı olarak bozulan bir
  sunucunun sürüm denetimlerinde başarısız olmasını zorunlu kılar.
- Güncellendi: `AGENTS.md`00–12 kapsamı, tarihli SDK matrisi ve Inspector, paket geri yükleme ve uygunluk sonuçları arasındaki
  ayrım.
- TypeScript'e şu derslerin bağlantı noktaları eklendi:
  [önbelleğe alma laboratuvarı](./04-PracticalImplementation/caching/typescript/README.md),
  şu [ağ geçidi ilkesi laboratuvarı](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  ve
  [kurumsal kimlik doğrulama seçmeli dersinin](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  temel sözleşmesi. Her biri örnek CI'da çalışır.
- Yakalanmış izler şu derslere eklendi: [gerçek zamanlı akış](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  ve [güvenilirlik yan bileşenleri](./08-BestPractices/reliability-sidecars/README.md):
  "daha sonra tekrar sor", "katalog değiştiğinde bana haber ver" ve "bu
  isteğin nasıl ilerlediğini bana bildir"; her biri yan yana gösterildi ve her biri için bir hata izi eklendi.
- Bir [yetenek matrisi](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  eklendi; her dil hücresinde kanıt veya DOĞRULANMADI gerekçesi belirtiliyor.

### Abonelik ve önbelleğe alma laboratuvarları ekle

- Eklendi: [3.19 dersi](./03-GettingStarted/19-subscriptions/README.md) için
  Python: bir `subscriptions/listen` kaynak filtresi olan akış,
  onaylanmış filtre ve abonelik kimliği, `ResourceUpdated`,
  sunucunun düzgün kapanması sırasında önbelleğin boşaltılması ve kaçırılan
  olaylar yeniden oynatılmadığı için yeniden getirme amacıyla tekrar dinleme. Ani aktarım EOF'u, yeni bağlantı, eski önbelleğin uzlaştırılması ve kurtarma sonrası güncellemeler dahil sekiz SDK testi CI'da çalışıyor.
  3.19 dersi Python'da eklendi: kaynak filtresi olan bir akış, onaylanmış filtre ve abonelik kimliği, sunucunun düzgün kapanması sırasında önbelleğin boşaltılması ve kaçırılan olaylar yeniden oynatılmadığı için yeniden getirme amacıyla tekrar dinleme. Ani aktarım EOF'u, yeni bağlantı, eski önbelleğin uzlaştırılması ve kurtarma sonrası güncellemeler dahil sekiz SDK testi CI'da çalışıyor.
- Şu [önbelleğe alma laboratuvarı](./04-PracticalImplementation/caching/README.md) şuraya eklendi:
  modül 4: `ttlMs` ve `cacheScope` ipuçları, `use`/`refresh`/`bypass` önbellek
  modları, eski imleç nedeniyle önbelleğin boşaltılması ve bölümlenmiş paylaşılan depolar. Özel önbellek
  bölümleri yalnızca kullanıcı kimliğini değil, doğrulanmış kimlik bilgilerini ve etkin yetkilendirme
  bağlamını da içerir. Regresyon testleri aynı özne için azaltılmış kapsamları, belirteç yenilemeyi,
  ilke değişikliklerini ve kiracı değişikliklerini kapsar.
- Inspector ileti günlüğü düzeltildi: (önce keşif örneği; zorunlu bir
  el sıkışma değil), istemci dersinin `ping` ve keşif notları,
  güvenlik dersinin `_meta` gereksinimleri ve OAuth sağlamlaştırma maddeleri ile
  2026-07-28 kılavuzunun abonelik kurtarma ifadeleri ve uzantı aşamaları.
  En iyi uygulamalarda artık Görevler uzantısının `task` sonuç türü listeleniyor.

### Parçalı istekleri yeni ağ geçidinden ilet

- 3.17 dersindeki TypeScript ağ geçidinin geçerli parçalı isteklerde HTTP 500 döndürmesine yol açan sorun, iletmeden önce gelen transfer-encoding üstbilgisinin
  arabelleğe alınmış gövdesinden kaldırılmasıyla düzeltildi.
  Çapraz kopya testleri artık parçalı istekleri, test kaydedicisi olmadan, doğrudan her dilin ağ geçidinden gönderiyor.
  Çapraz kopya testleri artık parçalı istekleri, test kaydedicisi olmadan, doğrudan her dilin ağ geçidinden gönderiyor.

### Yeni örneklerin süreç başlatma bağımlılığına yama uygula

- Her iki yeni TypeScript örneğinin geçişli `cross-spawn` bağımlılığı
  mevcut örneklerle eşleşecek şekilde doğrulanmış üst kaynak 7.1.0 sürüm işlemesine sabitlendi.
  Bu, şu sorunları giderir: [Windows toplu iş dosyası komut enjeksiyonu](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  ve [Windows bağımsız değişken enjeksiyonu](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  MCP SDK sürümlerini değiştirmeden.

### Çoklu gidiş-dönüşlü talep örnekleri ekle

- Eklendi: [3.18 dersi](./03-GettingStarted/18-multi-round-trip/README.md) için
  Python, TypeScript ve C#: açık kullanıcı kararlarıyla hassas olmayan stil seçimi, korumalı durum, yeni deneme kimlikleri ve durumun tam yankılanması.
  3.18 dersi Python, TypeScript ve C için eklendi: açık kullanıcı kararlarıyla hassas olmayan stil seçimi, korumalı durum, yeni deneme kimlikleri ve durumun tam yankılanması.
- Yetenek, kabul/ret/iptal, hatalı girdi, kurcalama, süre sonu,
  çağıran/bağımsız değişken bağlama ve yeniden oynatma denetimleri, gerçek SDK sunucularına ve
  istemcilerine karşı uygulandı. Önizleme salt okunurdur; durum koruması tek kullanımlık olmayı zorunlu kılmaz.
- Yeni talep ve açık bağlam derslerine şu nottan bağlantı verildi:
  [Sampling'in yerini alma notu](./03-GettingStarted/14-sampling/README.md).
  Doğrudan sağlayıcı örnekleri, üretim için önerilen alternatif olmaya devam ediyor.

### Modern durumsuz örnekler ekle

- Eklendi: [3.17 dersi](./03-GettingStarted/17-stateless-core/README.md) Python'da,
  TypeScript ve C#: gerçek keşif, bağımsız istek meta verileri, açıkça
  çağırana bağlanmış sepet tutamaçları, izin verilen belgeler ve dönüşümlü bir ağ geçidinin arkasında iki SDK dinleyicisi.
  Gerçek keşif, bağımsız istek meta verileri, çağırana açıkça bağlanmış sepet tutamaçları, izin verilen belgeler ve dönüşümlü bir ağ geçidinin arkasında iki SDK dinleyicisi.
- Kopyalar arası devam, sahiplik,
  üstbilgi tutarlılığı, sürüm hataları ve özel önbellek ipuçları için ağ ve SDK istemcisi testleri eklendi. Örnek,
  döngü geri beslemeli eğitim kimliklerini ve süreç içi paylaşılan depolamayı kullanır; üretim
  kimlik doğrulaması veya dağıtık kalıcılık kullanmaz.

### Güvenlik açığı bulunan dotenv bağımlılıklarına yama uygula

- Python model istemcisi ve kapsamlı kimlik doğrulama çözümleri şu sürümden
  `python-dotenv==1.2.1` şu sürüme `1.2.2`güncellendi; bu,
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  için yayımlanan ilk yamalı sürümdür. Güvenlik duyurusu, yeniden `.env` yazma sırasında sembolik bağlantıların izlenmesiyle ilgilidir; bu
  örnekler etkilenen yazma API'lerini çağırmak yerine ortam dosyalarını yüklüyor.
- Diğer iki dotenv uyarısı, kaldırma katmanında silinen 3.14 dersi bildirim dosyalarına atıfta bulunuyordu.
  GitHub, kaldırma işlemlerinden sonra 1602/ve 1603 uyarılarını düzeltildi olarak bildiriyor;
  bunlar elle kapatılmadı.

### Geçersiz bağımsız MCP örneklerini kaldır

- Eski yaşam döngüsü ve var olmayan
  kardeş yol tanımı çalıştırılabilir şu örnekle değiştirilince başıboş Rust istemci listelemesi kaldırıldı:
  [modern Rust istemcisi](./03-GettingStarted/02-client/solution/rust/README.md).
- 3.14 dersinin bağımsız Sampling kodu, ürün ödevi ve
  yinelenen doğrudan sağlayıcı karşılaştırması kaldırıldı. Sampling, MRTR içinde bile
  kullanımdan kaldırılmıştır; [bunun yerini ne aldı](./03-GettingStarted/14-sampling/README.md)
  doğrudan sağlayıcı istemcilerine, doğrudan üretime ve güncel talep örneklerine bağlantı verir.
- Güncellenmiş gezinme ve örnek paketi üyeliği. Devamlılık bütünlüğü,
  süre sonu, istek/çağıran bağlamı ve yeniden oynatma denetimleri
  yalnızca elicitation test fikstüründe kalıyor; kullanımdan kaldırılmış Sampling yükü gerekmiyor.
- Korundu: [nelerin değiştiği dersi](./01-CoreConcepts/mcp-2026-07-28.md),
  Modül 05'in açık bağlam ve doğrudan oluşturma dersleri ile aşağıdaki tarihî
  kayıtlar. SDK sürümleri değişmedi ve yeni bir müfredat örneği eklenmedi.
- Çeviri dosyaları düzenlenmedi. Tam kaldırmalar, değiştirme bağlantıları,
  doğrulama sınırları ve yeniden oluşturma kaynakları
  [geçiş günlüğünde](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 örnek geçiş denetimi

Her örneğin [MCP 2026-07-28 belirtimiyle](https://modelcontextprotocol.io/specification/2026-07-28)
karşılaştırıldığı denetimde deponun hedef SDK'ları zaten kullandığı görüldü; bu nedenle geçiş küçük çaplı.
Tüm envanter ve sonuçlar
[çalışma dosyasında/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Veritabanı laboratuvarı sunucusu (`11-MCPServerHandsOnLabs/solution`)** artık SDK'nin kullanımdan kaldırılmış protokol günlüğü yardımcısını çağırmıyor.
  Rapor aracı, temizlenmiş satır sayısını Python'un
  modülü aracılığıyla stderr'e kaydediyor; çünkü Logging `logging` özelliği 2026-07-28'de kullanımdan kaldırılıyor. Kablo testleri ve İngilizce laboratuvar
  metni buna uyacak şekilde güncellendi; artık pakette kullanımdan kaldırma
  uyarıları hata sayıldığında da tüm testler geçiyor.
  uyarıları hata sayıldığında da tüm testler geçiyor.
- **TypeScript stdio sunucusunun (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  paket açıklaması artık 2025-11-25 yerine 2026-07-28 belirtimini adlandırıyor.
  Kod zaten modern `serveStdio` giriş noktasını kullanıyordu.
- SDK sürümleri değişmedi; mevcut sabitlemeler zaten güncel hedeflerle eşleşiyor.

## 3 Aralık 2026

Bu tarihin kayıtları en yeniden en eskiye doğru sıralanmıştır.

### Microsoft Foundry Toolbox kapsamı (1–3. aşamalar)

3 Aralık 2026'da art arda birleştirilen üç PR:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (1. aşama),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (2. aşama) ve
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (3. aşama),
her biri bir öncekinin üzerine kuruluyor.

- **3.7 ve** 5.13 numaralı derslerde Foundry Toolkit, Toolbox ve MCP köprüsü arasındaki farklar açıklandı. Foundry Toolkit, Foundry
  Toolbox ve MCP köprüsü için çapraz bağlantılı sözlük girdileri eklendi; böylece
  sözlükteki terim sayısı
  [45'e](./00-Introduction/glossary.md) çıktı (#1335).
- **İsteğe bağlı 3.16 numaralı ders eklendi:
  [Foundry Toolbox nedir?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  şu etiketle işaretlendi: *İsteğe bağlı – bulut gerektirir*. Bir toolbox'ın araçlarını MCP
  Inspector ve bir Python istemcisiyle listeliyor; ayrıca `require_approval=always`
  uç noktada çağrıyı engellemediğini açıklıyor ve temizleme adımlarını içeriyor. Çevrimdışı
  testler `03-GettingStarted/tests/python/test_toolbox.py`dosyasında; canlı çalıştırmalar
  gerçek bir toolbox'a karşı yapılmadı (#1336).
- **İsteğe bağlı 5.18 numaralı ders eklendi:
  [Foundry Toolbox ile barındırılan aracı](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  şu etiketle işaretlendi: *İsteğe bağlı – bulut gerektirir*, ve yalnızca Python ve .NET örnekleri içeriyor. Bir
  çağıran, onay gerektiren herhangi bir araç kullanılmadan önce kullanıcıya soruyor ve yanıt verebilecek kimse yoksa isteği reddediyor. Derste ayrıca sürüm sabitleme, araç arama ve
  kullanıcı adına oturum açma ele alınıyor; Önizleme özellikleri etiketleniyor ve
  temizleme adımları bulunuyor. Çevrimdışı onay testleri CI'da
  çalışıyor: Python için pytest ve bir (.NET duman testi çalıştırıcısı
  kullanılıyor); gerçek bir toolbox'a karşı canlı çalıştırmalar yapılmadı
  (#1337).
- **Her iki ders de kök README'de, *İsteğe bağlı – bulut gerektirir*** çalışma kılavuzunda ve Modül 03 ile Modül 05 ders listelerinde bu şekilde listelendi. Her liste
  dersin Azure
  ücretli kaynaklar (gerektirdiğini belirtiyor. Örnek doğrulama kayıt defterine)artık 3.16 dersinin Python örneği ve 5.18 dersinin .NET projeleri de dahil; Dependabot da
  (`.github/samples.json`) NuGet paketlerini
  denetliyor
  `05-AdvancedTopics`.
- **Ana dal doğrulaması:** şu `main` işleme göre `8c13e61`:
  [Örnek doğrulama çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  31 işin tümünü geçti: (bir seçim işi ve 30 örnek proje işi). Bunlar arasında
  3.16 dersini kapsayan Modül 03 Python testleri ile 5.18'in
  Python ve .NET işleri bulunuyor.
  [CodeQL çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  altı dil analizinin tümünü geçti. Önceki iki
  birleştirme işleminin örnek doğrulama çalıştırmaları iptal edildi; çünkü iş akışı,
  yeni bir gönderim geldiğinde devam eden çalıştırmayı iptal ediyor. Örnek testleri çevrimdışı çalışıyor; hiçbirinde canlı
  toolbox, Azure kaynağı veya dağıtılmış model kullanılmadı.
- Toolbox'ın MCP ile uyumluluğu `2026-07-28` bu
  kursta sınanmadı. Takip sorunu
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334),
  doğrulamanın Toolbox ekibiyle takip edildiği notuyla
  kapatıldı. Burada herhangi bir uyumluluk testi sonucu kaydedilmedi.
- Yeni ders ve örnek README'leri dahil olmak üzere İngilizce kaynak değişikliklerinin otomatik olarak yeniden çevrilmesi gerekiyor.
  Oluşturulmuş çeviriler ve çevrilmiş görseller
  düzenlenmedi.

### Başlangıç düzeyine yönelik öğrenme yolculuğu ve güncel durum

PR'larda birleştirildi: [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
ile [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)arasında; her alan için bir
PR. Bu, çoğunlukla bir belge değişikliğiydi; ancak PR'ların dördünde kod, not defterleri veya testler de
değiştirildi ((aşağıda listelenmiştir)).

- **Kök README,** hızlı başlangıç, öğrenme hedefleri, beş aşamalı
  öğrenme yolculuğu, seviye ve süre tahminleri ile gerekli temel bilgiler
  üzerinde odaklanacak şekilde yeniden düzenlendi. Bakımcı durumuyla ilgili içerik, öğrenci metninden çıkarılıp bu
  değişiklik günlüğüne ve [iyileştirme raporuna](./REMEDIATION_REPORT.md).
- **42 temel terimden oluşan** bir sözlük
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) eklendi ve
  öğrenme yollarını içerecek şekilde [çalışma kılavuzu](./study_guide.md) güncellendi; bunlar arasında
  hızlı geçiş rotası (00, 01, 03.01, 03.02, 03.13 ve ardından 02) için süre tahminleri de yer alıyor.
- **13 modülün tümü (00-12)** başlangıç düzeyindekiler için; daha açık hedefler,
  önkoşullar ve sonraki adımlar içerecek şekilde yenilendi. Her modül PR'ında değiştirilen İngilizce
  kaynaklar listeleniyor.
- **Derslerle birlikte kod ve testler de değiştirildi:**
  - LLM istemcisi çözümlerinde, beş dilin tümünde modelin önerdiği araç çağrıları artık onay gerektiriyor
    ve MCP Apps dersi denetimlerini etiketliyor
    (#1332).
  - Basit kimlik doğrulamalı TypeScript çözümü, belirteç dosyalarını özel bir
    modülde işliyor ve belirteç testleri içeriyor (#1332).
  - Python hesap makinesi testi
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) ve bir
    veritabanı laboratuvarı belge testi eklendi
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - İki Modül 05 not defteri yenilendi (#1323) ve örnek doğrulama
    kayıt defteri (`.github/samples.json`) ile testleri güncellendi (#1332).
- **Ana dal doğrulaması:** şu `main` işleme göre `5fea3b7`:
  [Örnek doğrulama çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  29 işin tümünü geçti: (bir seçim işi ve 28 örnek proje işi);
  [CodeQL çalıştırması](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  altı dil analizinin tümünü geçti. Bu sayılar yalnızca bu iş akışlarını kapsar.
  Her ders parçasının çalıştığını kanıtlamaz ve canlı
  sağlayıcıları, grafik araçları veya yardımcı teknolojileri, Windows belirteç dosyalarının
  gizliliğini ya da herhangi bir güvenlik uyarısının kapatılmasını kapsamaz.
- İngilizce kaynak değişikliklerinin otomatik olarak yeniden çevrilmesi gerekiyor. 2 Aralık'tan bu yana hiçbir çeviri değişikliği
  birleştirilmediğinden çevrilmiş kopyalar bu
  güncellemelerin gerisinde kalmış olabilir. Oluşturulmuş çeviriler ve çevrilmiş görseller düzenlenmedi.

### MCP 2026-07-28 geçişi, CI kapsamı ve bağımlılık güncellemeleri

3 Aralık 2026'da şu PR'larda birleştirildi:
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) ile
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **00-12 modüllerindeki birinci taraf dersler ve örnekler** MCP'ye
  `2026-07-28`durumsuz isteklere, `server/discover`istek meta verilerine,
  `resultType`gözden geçirilmiş yetkilendirme ve güvenlik kılavuzuna geçirildi. Modül
  PR'ları: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)ve
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Eskimiş veya desteklenmeyen örnekler** (uydurma API'ler, eski
  arka kanallar ile desteklenmeyen istatistik ve uygunluk iddiaları) yerine
  çalıştırılabilir, güncel örnekler kullanılarak değiştirildi.
- **Modül kapsamlı bağımlılık güncellemeleri** 02, 03, 04 ve modülleri için birleştirildi:
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)ve
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Modül 04'ün
  1301'deki tam geçişi, #1282'deki asgari #güncellemenin yerini alıyor.
- **Örnek doğrulama ve güncelleme kapsamı eklendi** şu
  [PR'da #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281):
  örnek kayıt defteri, yol filtreli yerel doğrulama, manifest keşfi ve
  Dependabot kapsamı. Ayrıca [iyileştirme raporu](./REMEDIATION_REPORT.md).
  da eklendi. Eksik komutlar, sıfır olmayan çıkış kodları ve boş test keşfi
  atlamak yerine hata veriyor.
- **Tarihî belge güncellemeleri** şu
  [PR'da birleştirildi. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Rutin bağımlılık güncellemeleri birleştirildi::** `@modelcontextprotocol/node` CIMD'de 2.1.0,
  ve/DCR kimlik doğrulama örneğinde (#1304), Spring Boot starter parent 4.2.0 (#1313),
  ile pydantic, httpx ve python-dotenv (#1314 üzerinden #1317).
- Birleştirilmiş yamalar, GitHub güvenlik uyarılarının kapatıldığını kanıtlamaz.
  Bakımcılar, yetkili Güvenlik sekmesi erişimiyle uyarı durumlarını, gizli bilgi taramasını ve etkin
  CodeQL ayarlarını doğrulamalıdır. Ayrıntılar bu
  herkese açık dosyada yer almıyor.

### Tarihî temel durum ve iyileştirme gezinmesi

- şu [denetim raporu](./AUDIT_REPORT.md) 2 Aralık tarihli tarihî bir
  temel durum olarak işaretlendi; özgün sayılar veya örnek sonuçları yeniden yazılmadı.
- Sonraki [değişiklikler, güncel doğrulama kapsamı ve kalan engeller için](./REMEDIATION_REPORT.md) iyileştirme raporuna
  bağlantı verildi. Bu
  eşlik eden belge
  [PR'da birleştirildi. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Kök README ve çalışma kılavuzunda barındırıcı, istemci, sunucu ve modelin sorumlulukları netleştirildi. Tek başına SDK sürümleri uygunluğu kanıtlamaz.
  SDK sürümleri tek başına uygunluğu kanıtlamaz.
- 3 Aralık'ın başlarında alınan, sayfalandırılmış Dependabot uyarı anlık görüntüsü (185
  kayıt döndürdü; bunlardan biri zaten düzeltilmişti. Bu görüntü) mevcut uyarı durumu değil, tarihî bir kayıt olarak işlendi.
  Açık yamalar, sorunların fiilen kapatıldığı anlamına gelmez; erişilemeyen gizli bilgi taraması
  ve güvenlik ayarları hâlâ doğrulanmamış durumda.

## 2 Aralık 2026

### Doğrulama denetimi ve protokol açıklamaları

- Tarihli bir [denetim raporu](./AUDIT_REPORT.md) resmî kaynaklara dayalı bir
  temel durum, örnek envanteri, gözlemlenen komut sonuçları, kapsam boşlukları ve
  önceliklendirilmiş takip çalışmalarını içerecek şekilde eklendi. Bu, kısmi bir denetimdir; güvenlik onayı
  veya her örneğin çalıştığı iddiası değildir.
- MRTR `2026-07-28` örneği, gerekli sonuç ve önbellek alanları,
  aktarım kaldırmaları, keşif gereksinimleri ve yetkilendirme yanıtındaki veren
  denetimleri düzeltildi. Yankılanan durum için bütünlük koruması ve çağıran bağlamı açıklandı.
- Bilerek korunan eski SDK örnekleri ile güncel SDK
  kullanılabilirliği birbirinden ayrıldı; çalışma kılavuzundaki Tasks ve SSE etiketleri düzeltildi.
- Ayrı modül kapsamlı bağımlılık ve hesaplayıcı düzeltmeleri hazırlandı; bunların
  doğrulama ve birleştirme durumu denetim raporunda, sonraki geçiş içinse
  düzeltme raporunda [kaydedildi](./REMEDIATION_REPORT.md).
- 2 Aralık'ta ayrıca birleştirildi: Python istemcisi artık araç kataloğu
  sayfalandırmasını izliyor ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  bozuk gelişmiş güvenlik kaynak bağlantıları düzeltildi
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), Python
  örnekleri desteklenen MCP SDK sürümleriyle uyumlu hâle getirildi
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))ve
  rutin bağımlılık güncellemeleri yayımlandı (#1257 ile #1269 ve #1273 ile
  #1276).
- İngilizce kaynak değişiklikleri otomatik olarak yeniden çevrilmelidir. Oluşturulan çeviriler
  ve çevrilmiş görseller düzenlenmedi.

## 9 Eylül 2026

### MCP 2026-07-28 Nihai Spesifikasyonuyla Uyum

İngilizce müfredat, sürüm adayı ve `2025-11-25`
temel kılavuzdan nihai MCP `2026-07-28` spesifikasyonuna güncellendi.

- **Güncellendi**: Geçerli sürüm başvuruları, spesifikasyon bağlantıları, durumsuz
  istek kılavuzu, `server/discover`Streamable HTTP başlıkları ve Tasks
  uzantısının yaşam döngüsü, 38 İngilizce belge dosyasında güncellendi.
- **Düzeltildi**: Elicitation artık `elicitation/create`kullanıyor, Sampling ise
  `sampling/createMessage`kullanıyor ve `InputRequiredResult.resultType` kullanıyor
  `"input_required"`.
- **Değiştirildi**: Hatalı Root Context konuşma durumu dersi, bilgilendirici dosya sistemi ipuçlarını,
  güncel çok turlu akışı, güvenlik sınırlarını ve geçiş seçeneklerini kapsayan
  protokole uygun bir Roots dersiyle değiştirildi.
- **Açıklandı**: Roots, Sampling, Logging ve Dynamic Client Registration
  kullanımdan kaldırıldı `2026-07-28`; önerilen karşılıkları ve en erken
  kaldırılma tarihi belgelendi.
- **Etiketlendi**: Hâlâ MCP'ye bağımlı olan örnekler `2025-11-25`, HTTP+SSE,
  başlatma el sıkışmaları veya protokol oturumları, güncel uygulamalar olarak sunulmak yerine eski
  uyumluluk örnekleri olarak korundu.
- **Güvenlik kılavuzu**: Bağımsız güvenlik kılavuzları,
  kaldırılan protokol oturumu kimlikleri yerine istek başına yetkilendirme ve açık uygulama durumu işleyicileri kullanacak şekilde güncellendi.
  Client ID Metadata Documents artık
  tercih edilen kayıt yolu; DCR ise yalnızca uyumluluk amacıyla belgeleniyor.
- **Destekleyici materyaller**: Çalışma kılavuzu, katkıda bulunanlar kontrol listesi,
  Publora vaka incelemesi ve APIM vaka incelemesi güncellendi. APIM kılavuzu artık
  güncel Streamable HTTP `/mcp` uç noktasını öneriyor; kullanımdan kaldırılan `/sse`.
- **Kanonik bağlantılar**: İngilizce kaynak Markdown dosyalarındaki kullanımdan kaldırılmış ve taslak spesifikasyon URL'leri
  sürümlendirilmiş bağlantılarla değiştirildi; `2026-07-28` örneğin eski araçlara sabitlendiği yerlerde eski sürümlere
  açıkça verilen bağlantılar korundu.
- **Sabit dosya adları**: Nihai spesifikasyon kılavuzunun ve iki güvenlik kılavuzunun adları, sürüm adayı ve yıl ekleri kaldırılacak şekilde
  değiştirildi; ardından tüm İngilizce
  köprüler sabit yollara göre güncellendi.
- **Yeni yetkilendirme örneği**: Test edilmiş bir
  [TypeScript MCP `2026-07-28` kaynak sunucusu](./02-Security/samples/cimd-dcr-auth/README.md)
  tercih edilen Client ID Metadata Documents yöntemini, kullanımdan kaldırılmış Dynamic
  Client Registration yedeğiyle karşılaştırıyor. Örnek; RFC 9728 keşfini, JWKS
  doğrulamasını, araç başına kapsamları, on iki testi ve Auth0 kurulum kılavuzunu içeriyor.
- **Çeviri kapsamı**: Yalnızca İngilizce kaynak dosyalar düzenlendi; oluşturulan
  çeviriler ve çevrilmiş görseller otomatik çevrildiklerinden değiştirilmeden bırakıldı.

## 29 Temmuz 2026

### Yeni Modül 08 Eki: Güvenilirlik Sidecar'ları ve Güvenli Yeniden Denemeler

Gerçek dünyada etkiler oluşturan MCP araçları için, üreticiden bağımsız bir ek ders eklendi; ders, nihai
spesifikasyonla `2026-07-28` uyumludur.

- **Yeni**: Güvenilirlik sidecar'ı ek dersi, [güvenilirlik sidecar'ı ek dersi][reliability-sidecar]
  sabit bir destek bileti öyküsü, iki Mermaid diyagramı ve bir yeniden deneme karar
  akışı kullanarak kararlı işlem anahtarlarını, yinelenen isteklerin atomik olarak kabul edilmesini,
  uzlaştırmayı, kanıtları ve Tasks uzantısının sınırlarını açıklıyor.
- **Yeni**: Standart kitaplık ve Python ile SQLite kullanan hata enjeksiyonu alıştırması,
  harici bir etki uygulandıktan sonra yanıtın kaybolduğu durumu göstermek için ayrı işlem ve bilet depoları
  kullanıyor. Altı deterministik test; basit
  yinelenen işlemleri, korumalı yeniden başlatma kurtarmasını, yük çakışmalarını, önbelleğe alınmış sonuçları,
  etkin talepleri ve eşzamanlı yinelenen istek kabulünü kapsıyor.
- **Güncellendi**: Modül 08 artık ek derse bağlantı veriyor,
  nihai `2026-07-28` durumsuz istek modelini tanımlıyor, OpenTelemetry
  gözlemlenebilirliğini kullanımdan kaldırılmış MCP günlükleme özelliğinden ayırıyor ve
  genel yeniden deneme örneğini salt okunur işlemlerle sınırlandırıyor.
- **İsteğe bağlı**: Ders, taşınabilir kavramlarını etiketlenmiş tek bir topluluk uygulamasıyla eşleştiriyor;
  ancak barındırılan hizmeti veya ağ çağrısını
  alıştırmanın parçası hâline getirmiyor.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 Temmuz 2026

### Yeni Ders: 2026-07-28 MCP Spesifikasyonu Sürüm Adayı

Yaklaşan `2026-07-28` MCP spesifikasyonu sürüm adayı hakkında içerik eklendi (21 Mayıs 2026'da duyuruldu; nihai sürümün 28 Temmuz 2026'da yayımlanması planlanıyor), içerik [resmî duyuru blog yazısından](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)özetlendi. Müfredatın temel sürümü, yeni sürüm yayımlanana kadar **MCP Specification 2025-11-25** olarak kalacak; bu nedenle bu içerik, mevcut derslerin yeniden yazımı değil, geleceğe yönelik kılavuz olarak sunuluyor.

- **Yeni**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) durumsuz protokol çekirdeğini kapsayan kapsamlı bir ders (el sıkışma işleminin `initialize` kaldırılmasını ve yeni `Mcp-Session-Id`)yönlendirme başlıklarını, `Mcp-Method`/`Mcp-Name` önbelleğe alma meta verilerini, `ttlMs`/`cacheScope` içindeki W3C Trace Context'i, `_meta`resmî Extensions çerçevesini, (MCP Apps'i ve yeni Tasks uzantısını,)yetkilendirmeyi güçlendirmeye yönelik altı SEP'i, Roots'un kullanımdan kaldırılmasını,/Sampling'in,/Logging'in kullanımdan kaldırılmasını ve araç şemaları için tam JSON Schema 2020-12'ye geçişi kapsıyor.
- **Güncellendi** yeni derse bağlantı veren ileriye dönük açıklamalarla:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): protokol sürümü notu, Sampling/Roots/Logging/Tasks bölümleri ve "Sırada ne var?"
  - [02-Security/README.md](./02-Security/README.md): yetkilendirmeyi güçlendirme açıklaması
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): durumsuz taşıma açıklaması
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): Sampling'in kullanımdan kaldırılması açıklaması
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): Logging'in kullanımdan kaldırılması ve Tasks uzantısı açıklaması
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): durumsuz/oturum yönlendirme açıklaması
  - [README.md](./README.md): spesifikasyon bölümünde "İleriye bakış" notu ve müfredat modülü tablosuna eklenen yeni `1.1` kayıt
  - [study_guide.md](./study_guide.md): Core Concepts genel görünümünde geleceğe yönelik madde ve tarihli ek notu
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): `mcp-session-id` durumsuz istek modelinden önceki taşıma haritasında yer alan açıklama
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): Root Contexts hakkında modül genel görünümü açıklaması/Sampling'in kullanımdan kaldırılması ve Tasks uzantısı
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): yetkilendirmeyi güçlendirme açıklaması

## 24 Haziran 2026

### Yeni Ders: Copilot uygulamasında MCP kullanımı

- [Araçlar bölümü](./12-tooling/README.md) Araçlar bölümü eklendi.
- [Copilot uygulamasında MCP](./12-tooling/01-copilot-app/README.md)

## 16 Haziran 2026

### MCP Spesifikasyonuyla Uyum ve Örnek Doğrulaması

Müfredat, güncel **MCP Specification 2025-11-25** ve en yeni resmî SDK'lara göre doğrulandı; ardından güncelliğini yitirmiş spesifikasyon başvuruları düzeltildi ve temel örneklerin derlenip çalıştığı onaylandı.

#### Spesifikasyon Sürümü Düzeltmeleri (2025-06-18 / 2025-03-26 → 2025-11-25)

İngilizce içerik, hâlâ daha eski bir spesifikasyon revizyonunu *geçerli/en güncel* standart olarak tanımladığı yerlerde güncellendi ve bağlantılar kanonik `modelcontextprotocol.io` spesifikasyon yollarına yönlendirildi:
- **05-AdvancedTopics/mcp-security/README.md**: "Geçerli Standart" bandı, giriş, temel güvenlik ilkeleri başlığı, zorunlu gereksinimler başlığı, Microsoft Entra ID bölümü, Kaynaklar ve Materyaller bağlantıları ve kapanış güvenlik bildirimi güncellendi (8 başvuru) 2025-11-25 sürümüne göre
- **05-AdvancedTopics/mcp-transport/README.md**: Ek Kaynaklar spesifikasyon bağlantısı ve "Geçerli Standart" bandı 2025-11-25 sürümüne göre güncellendi
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Güncelliğini yitirmiş `2025-03-26` security-and-trust bağlantısı, 2025-11-25 tarihli güncel güvenlik en iyi uygulamaları sayfasıyla değiştirildi
- **03-GettingStarted/14-sampling/README.md**: Resmî sampling belgeleri bağlantısı 2025-11-25 sürümüne göre güncellendi
- **03-GettingStarted/05-stdio-server/README.md**: Şimdiki zamanla yazılmış "current MCP specification" başvurusu ve Ek Kaynaklar spesifikasyon bağlantısı 2025-11-25 sürümüne göre güncellendi (Tarihsel SSE kullanımdan kaldırma notları doğruluk amacıyla korundu)

#### Örneklerin Güncel SDK'larla Doğrulanması

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` çözümlendi `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` tür hatası olmadan başarılı oldu — mevcut `McpServer`/`StdioServerTransport` API'ler geçerliliğini koruyor
- **Python (03-GettingStarted/01-first-server/solution/python)**: yalıtılmış bir ortamda doğrulandı `.venv` ile `mcp[cli]` (1.27.2); `py_compile` başarıyla çalıştı ve `FastMCP.list_tools()` beklenen `add` değerini döndürdü; `subtract` araçlar
- Tüm örneklerin `@modelcontextprotocol/sdk` sürüm aralıklarının (`>=1.26.0` / `^1.26.0` / `^1.27.0`) güncel sürümlere sorunsuzca çözümlendiği `1.29.0` ve API'lerde geriye dönük uyumsuz değişiklik olmadığı doğrulandı

#### Bağımlılık Sürümlerinin Sabitlenmesi (sürüm farkları giderildi)

Her örneğin güncel MCP sürümünü izlemesi ve tüm depoda kullanılan uygulamayla eşleşmesi için güncelliğini yitirmiş SDK sürüm sabitlemeleri yükseltildi:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Yükseltildi `@modelcontextprotocol/sdk` sürümünden `^1.8.0` → `>=1.26.0` ve güncelliğini yitirmiş `"updated for MCP 2025-06-18"` paket açıklaması `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** ve **lab4/code/github_mcp_server/pyproject.toml**: Tam sürüm sabitlemesi yükseltildi `mcp==1.23.0` → `mcp>=1.26.0`; her iki `uv.lock` dosya yeniden oluşturuldu (`uv lock`) böylece kilit dosyaları güncel sürüme çözümleniyor `mcp 1.27.2` ve bildirim dosyalarıyla eşitleniyor

#### Müfredat Boşluk Analizi — En Son Spesifikasyon Özelliklerinin Kapsamı

Müfredatın, MCP 2025-11-25'te sunulan tüm temel yapı taşlarını zaten kapsadığı/ve genişlettiği, dolayısıyla içerik boşluğu kalmadığı doğrulandı:
- **Sampling**: 03-GettingStarted dersi/14-sampling ve 05-AdvancedTopics/mcp-sampling
- **Elicitation (URL modu dâhil)**: 01-CoreConcepts ve 05-AdvancedTopics içinde belgelenmiştir/mcp-protocol-features
- **Roots**: 00-Introduction, 01-CoreConcepts ve 05-AdvancedTopics içinde belgelenmiştir/mcp-root-contexts
- **Tasks (deneysel, uzun süre çalışan işlemler)**: 01-CoreConcepts ve 05-AdvancedTopics içinde belgelenmiştir/mcp-protocol-features
- **Araç Açıklamaları** (`readOnlyHint` / `destructiveHint`): 01-CoreConcepts ve 05-AdvancedTopics içinde belgelenmiştir/mcp-protocol-features

### Güvenliğin Güçlendirilmesi ve Bağımlılık Güvenlik Açıklarının Giderilmesi

Tüm bağımlılık bildirim dosyaları ve örnek kaynak kod üzerinde kapsamlı bir güvenlik incelemesi yapıldı; bildirilen tüm npm uyarıları ve kod düzeyindeki bir bulgu giderildi. Düzeltmelerin ardından `npm audit` raporlarda **0 güvenlik açığı** denetlenen her dizinde görüldü.

#### npm Bağımlılık Güvenlik Açıkları (geçişli) — Düzeltildi

Commit edilmiş 15 dosyanın tümü denetlendi. `package-lock.json` Güvenlik açıkları, MCP Inspector geliştirme aracının, OpenAI istemcisinin ve MCP SDK'sının getirdiği geçişli bağımlılıklarla sınırlıydı; örnekleri bozmadan hepsi giderildi:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** ve **lab3/code/weather_mcp/inspector**: Yükseltildi `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), böylece paketle birlikte gelen `ajv`, `brace-expansion`, `diff`, `path-to-regexp` ve `ws` bir npm `overrides` güncellenmiş sürümünü zorlayan `shell-quote@1.8.4` kalan kritik güvenlik uyarısını ortadan kaldırmak için `concurrently`; her iki kilit dosyası da yeniden oluşturuldu (artık 0 güvenlik açığı var)
- **03-GettingStarted/samples/typescript**: `npm audit fix` geçişli bağımlılığı güncelledi `qs` (orta düzeydeki güvenlik açığını) düzeltilmiş bir sürüme yükseltti
- **03-GettingStarted/samples/javascript**: `npm audit fix` geçişli bağımlılığı güncelledi `hono` (orta düzeydeki güvenlik açığını) düzeltilmiş bir sürüme yükseltti
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` geçişli bağımlılığı güncelledi `form-data` (yüksek önem düzeyindeki güvenlik açığını) düzeltilmiş bir sürüme yükseltti
- **03-GettingStarted/11-simple-auth/solution/typescript**: Eksik olan `package-lock.json` oluşturuldu; böylece proje yeniden üretilebilir ve denetlenebilir durumda (0 güvenlik açığı)

#### Kod Düzeyinde Güvenlik Düzeltmesi (OWASP A03: Enjeksiyon)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Kaldırıldı `shell=True` öğesinden `open_in_vscode` aracı. Önceki uygulama `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` bir klasör yolundaki kabuk metakarakterlerinin `cmd.exe` (tarafından yorumlanmasına izin vererek komut enjeksiyonuna yol açıyordu). Artık çözümlenmiş olanı doğrudan başlatıyor `Code.exe` klasörü bağımsız değişken olarak veriyor — kabuk kullanmıyor — bu da işlevsel olarak eşdeğer ve güvenli

#### Python Bağımlılık Denetimi

- Tüm Python gereksinim kümeleri denetlendi; `pip-audit`. `05-AdvancedTopics` ve `03-GettingStarted/samples/python` şu sonuç bildirildi: **bilinen bir güvenlik açığı yok** (bunların `mcp` / `httpx` / `pydantic` / `python-dotenv` aralıkları güncel, düzeltilmiş sürümlere çözümleniyor)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` geçişli bağımlılık olarak belirledi **`werkzeug` 3.1.1** üç adet `safe_join` Windows aygıt adı hizmet reddi güvenlik uyarısıyla — `CVE-2025-66221`, `CVE-2026-21860`, ve `CVE-2026-27199` (tümü 3.1.6 sürümünde düzeltildi). Açık bir güvenlik sürüm sabitlemesi eklendi `werkzeug>=3.1.6` böylece düzeltilmiş sürümün çözümlenmesi sağlandı; kısıtlamanın şu araç yığınıyla sorunsuz çözümlendiği doğrulandı: `chainlit` / `mcp` / `semantic-kernel` yığını

### Ürün Adının Yeniden Markalanması

Microsoft'un ürün adlarını yenilemesini yansıtmak için tüm müfredat içeriği güncellendi:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Discord topluluk bağlantısı güncellendi
- **AGENTS.md**: Discord sunucu başvurusu güncellendi
- **README.md**: Teknoloji ekosistemi başvuruları güncellendi
- **study_guide.md**: Örnek olay incelemesi başvuruları güncellendi
- **05-AdvancedTopics/README.md**: Modül 5.13'ün başlığı ve açıklaması güncellendi
- **05-AdvancedTopics/mcp-integration/README.md**: Bölüm başlığı ve açıklaması güncellendi
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Modül başlığı ve içeriğinin tamamı güncellendi
- **05-AdvancedTopics/mcp-security-entra/README.md**: Çapraz başvuru bağlantısı güncellendi
- **07-LessonsfromEarlyAdoption/README.md**: Örnek olay incelemesi başvuruları güncellendi
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Bölüm 9 başlığı, rozetleri ve özellikleri güncellendi
- **08-BestPractices/README.md**: Discord topluluk bağlantısı güncellendi
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Discord kanal başvurusu güncellendi
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Model dağıtımı başvurusu güncellendi
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Yapay Zekâ Hizmetleri tablosu güncellendi
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Kaynak başvuruları güncellendi

#### AI Toolkit / AITK → VS Code için Microsoft Foundry Toolkit Extension
- **README.md**: Ana müfredat başvuruları güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Modül başlığı, genel bakış ve tüm modül başlıkları güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Başlık, öğrenme hedefleri, kurulum yönergeleri ve kaynaklar güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Başlık, öğrenme hedefleri, MCP ana bilgisayarları tablosu ve çapraz başvurular güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Başlık, rozetler, ön koşullar ve kaynaklar güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Agent Builder başvuruları ve geri bildirim bağlantısı güncellendi
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Ön koşullar ve uzantı başvuruları güncellendi

---

## 11 Nisan 2026

### Yeni Ders, Belge Düzeltmeleri ve Bağımlılık Güncellemeleri

#### Yeni Müfredat İçeriği Eklendi

**Modül 05 - İleri Konular**
- **Ders 5.17: MCP ile Karşıt Çoklu Ajan Akıl Yürütme** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Çoklu ajan sistemleri için karşıt tartışma örüntüsünü ele alan kapsamlı yeni kılavuz
  - Mermaid mimari diyagramı: iki ajan → paylaşılan MCP sunucusu → tartışma dökümü → hakem → karar
  - Paylaşılan MCP araç sunucusu (`web_search` + `run_python`) Python ve TypeScript'te uygulandı
  - Karşıt sistem istemleri (LEHTE / ALEYHTE / Hakem) açık araç kullanımı gereksinimleriyle
  - Python, TypeScript ve C dilinde tartışma düzenleyicisi# turları yönetir ve argümanları yönlendirir
  - MCP `ClientSession` düzenleyiciyi gerçek araç çağrılarına bağlama
  - Kullanım örnekleri tablosu (halüsinasyon tespiti, tehdit modellemesi, API tasarımı incelemesi, olgusal doğrulama, teknoloji seçimi)
  - Güvenlik konuları: korumalı alanlarda yürütme, araç çağrısı doğrulaması, hız sınırlama, denetim günlüğü kaydı
  - Üç pratik senaryo içeren yapılandırılmış alıştırma (kod incelemesi, mimari kararı, içerik denetimi)

#### Belge Düzeltmeleri

**Modül 03 - Başlangıç**
- **05-stdio-server/README.md**: Eksik TypeScript stdio sunucusu örneği düzeltildi — eksik aktarım örneği oluşturma adımı eklendi (`new StdioServerTransport()`) ve `server.connect(transport)` aynı bölümdeki Python ve .NET örnekleriyle eşleşmesi için çağrı eklendi
- **14-sampling/README.md**: Yazım hatası düzeltildi — `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Müfredat Güncellemeleri

**Ana README.md**
- 5.17 girdisi eklendi (MCP ile Karşıt Çoklu Ajan Akıl Yürütme) yeni derse doğrudan bağlantıyla müfredat tablosuna eklendi

**05-AdvancedTopics/README.md**
- Dersler tablosuna 5.17. Ders satırı eklendi

**study_guide.md**
- Zihin haritasına ve İleri Konular'ın düzyazı açıklamasına Karşıt Çoklu Ajan Akıl Yürütme konusu eklendi

#### Kod ve Güvenlik Düzeltmeleri

**Modül 05 - Karşıt Ajanlar (`mcp-adversarial-agents`)**
- **Güvenlik düzeltmesi — komut enjeksiyonu**: Kabuk `execSync` interpolasyonu yerine `execFile` + `promisify` TypeScript `run_python` aracında kullanıldı; böylece komut enjeksiyonu riski ortadan kaldırıldı (LLM tarafından denetlenen kod artık kabuk kullanılmadan doğrudan bir argv öğesi olarak aktarılıyor)
- **MCP araç döngüsü bağlantısı**: Python tartışma düzenleyicisi, aşağıdakileri kullanacak şekilde güncellendi: `AsyncAnthropic` istemci (engelleyici eşzamanlı çağrıların yerine `Anthropic`), canlı bir `ClientSession` doğrudan her ajan turuna aktarmak, araç tanımlarını şu yolla getirmek için: `session.list_tools()` her turda ve gönderim yapmak için `tool_use` bloklarını şu yolla `session.call_tool()` model son bir metin yanıtı verene kadar döngü içinde

#### Bağımlılık Güncellemeleri

- Yükseltildi `hono` birden çok pakette 4.12.12 sürümüne (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Yükseltildi `@hono/node-server` TypeScript paketlerinde 1.19.11 sürümünden 1.19.13 sürümüne
- Yükseltildi `cryptography` Python paketlerinde 46.0.5 sürümünden 46.0.7 sürümüne (10-StreamliningAIWorkflows laboratuvarları 3 ve 4)
- Yükseltildi `lodash` 10-StreamliningAIWorkflows inspector'da 4.17.23 sürümünden 4.18.1 sürümüne

#### Çeviriler

- 48'den fazla dilin çevirileri en son kaynak değişiklikleriyle eşitlendi (i18n güncellemesi)

---

## 5 Şubat 2026

### Depo Genelinde Doğrulama ve Gezinme İyileştirmeleri

#### Yeni Müfredat İçeriği Eklendi

**Modül 03 - Başlangıç**
- **12-mcp-hosts/README.md**: MCP ana bilgisayarlarının kurulumu için yeni kapsamlı kılavuz
  - Claude Desktop, VS Code, Cursor, Cline, Windsurf yapılandırma örnekleri
  - Tüm önemli ana bilgisayarlar için JSON yapılandırma şablonları
  - Aktarım türleri karşılaştırma tablosu (stdio, SSE/HTTP, WebSocket)
  - Yaygın bağlantı sorunlarını giderme
  - Ana bilgisayar yapılandırması için güvenlik en iyi uygulamaları

- **13-mcp-inspector/README.md**: MCP Inspector için yeni hata ayıklama kılavuzu
  - Kurulum yöntemleri (npx, genel npm kurulumu, kaynaktan)
  - Sunuculara stdio ve HTTP üzerinden bağlanma/SSE
  - Araç, kaynak ve istem iş akışlarını test etme
  - MCP Inspector ile VS Code tümleştirmesi
  - Çözümleriyle birlikte yaygın hata ayıklama senaryoları

**Modül 04 - Pratik Uygulama**
- **pagination/README.md**: Yeni sayfalandırma uygulama kılavuzu
  - Python, TypeScript ve Java'da imleç tabanlı sayfalandırma örüntüleri
  - İstemci tarafında sayfalandırma işleme
  - İmleç tasarım stratejileri (opak ve yapılandırılmış)
  - Performans iyileştirme önerileri

**Modül 05 - İleri Konular**
- **mcp-protocol-features/README.md**: Protokol özelliklerine ilişkin yeni ayrıntılı inceleme
  - İlerleme bildirimlerinin uygulanması
  - İstek iptali örüntüleri
  - URI örüntülerini kullanan kaynak şablonları
  - Sunucu yaşam döngüsü yönetimi
  - Günlük kaydı düzeyi denetimi
  - JSON-RPC kodlarıyla hata işleme örüntüleri

#### Gezinme Düzeltmeleri (24'ten fazla dosya güncellendi)

**Ana Modül README dosyaları**
 Artık hem ilk derse HEM DE sonraki modüle bağlantı veriyor

**02-Security alt dosyaları**
- Beş ek güvenlik belgesinin tümüne artık "Sırada Ne Var" gezinmesi eklendi:

**09-CaseStudy dosyaları**
- Tüm örnek olay incelemesi dosyalarına artık sıralı gezinme eklendi:

**10-StreamliningAI laboratuvarları**
Modül 10 genel bakışına ve Modül 11'e Sırada Ne Var bölümü eklendi

#### Kod ve İçerik Düzeltmeleri

**SDK ve Bağımlılık Güncellemeleri**
Boş openai sürümü düzeltildi; şu sürüm olarak ayarlandı: `^4.95.0`
SDK şu sürümden güncellendi: `^1.8.0` şu sürüme: `>=1.26.0`
mcp sürüm sabitlemeleri şu sürüme güncellendi: `>=1.26.0`

**Kod Düzeltmeleri**
Geçersiz model düzeltildi `gpt-4o-mini` şu sürüme: `gpt-4.1-mini`

**İçerik Düzeltmeleri**
Bozuk bağlantı düzeltildi `READMEmd` → `README.md`, müfredat başlığı düzeltildi `Module 1-3` → `Module 0-3`, büyük/küçük harfe duyarlı dosya yolu düzeltildi
Bozulmuş yinelenen Örnek Olay İncelemesi 5 içeriği kaldırıldı

**Yeni Başlayanlara Yönelik Rehberlik İyileştirmeleri**
Yeni başlayanlar için uygun bir giriş, öğrenme hedefleri ve ön koşullar eklendi

#### Müfredat Güncellemeleri

**Ana README.md**
- 3.12 girdileri eklendi: (MCP Ana Bilgisayarları), 3.13 (MCP Inspector), 4.1 (Sayfalandırma), 5.16 (Protokol Özellikleri) müfredat tablosuna eklendi

**Modül README dosyaları**
Ders listesine 12. ve 13. dersler eklendi
Sayfalandırma bağlantısını içeren Pratik Kılavuzlar bölümü eklendi
5.15. ders eklendi: (Özel Aktarım) ve 5.16. ders eklendi: (Protokol Özellikleri)

**study_guide.md**
- Tüm yeni konularla zihin haritası güncellendi: MCP Ana Bilgisayarları Kurulumu, MCP Inspector, Sayfalandırma Stratejileri, Protokol Özelliklerinin Ayrıntılı İncelemesi

## 28 Ocak 2026

### MCP Specification 2025-11-25 Uyumluluk İncelemesi

#### Temel Kavramların Geliştirilmesi (01-CoreConcepts/)
- **Yeni İstemci Temel Öğesi - Roots**: Sunucuların dosya sistemi sınırlarını ve erişim izinlerini anlamasını sağlayan Roots istemci temel öğesi hakkında kapsamlı belgeler eklendi
- **Araç Açıklamaları**: Araç davranış açıklamalarıyla ilgili belgeler eklendi (`readOnlyHint`, `destructiveHint`) daha iyi araç yürütme kararları alınabilmesi için
- **Örneklemede Araç Çağırma**: Örnekleme belgeleri, aşağıdakileri içerecek şekilde güncellendi: `tools` ve `toolChoice` örnekleme istekleri sırasında model tarafından yönlendirilen araç çağrısı için parametreler
- **URL Modu İstemi**: Sunucu tarafından başlatılan harici web etkileşimleri için URL tabanlı isteme ilişkin belgeler eklendi
- **Görevler (Deneysel)**: Dayanıklı yürütme sarmalayıcıları ve ertelenmiş sonuç alma için deneysel Görevler özelliğini belgeleyen yeni bölüm eklendi
- **Simgeler Desteği**: Araçların, kaynakların, kaynak şablonlarının ve istemlerin artık ek meta veri olarak simgeler içerebildiği belirtildi

#### Belgelerdeki Güncellemeler
- **README.md**: MCP Specification 2025-11-25 sürümüne referans ve tarihe dayalı sürüm oluşturma açıklaması eklendi
- **study_guide.md**: Temel Kavramlar bölümüne Görevler ve Araç Açıklamalarını eklemek için müfredat haritası güncellendi; belge zaman damgası yenilendi

#### Specification Uyumluluk Doğrulaması
- **Protokol Sürümü**: Tüm belge referanslarının güncel MCP Specification 2025-11-25 sürümünü gösterdiği doğrulandı
- **Mimari Uyumu**: İki katmanlı mimari doğrulandı (Veri Katmanı + Taşıma Katmanı) belge doğruluğu
- **İlkel Yapıların Belgelenmesi**: Sunucu ilkelleri doğrulandı (Kaynaklar, İstemler, Araçlar) ve istemci ilkelleri (Örnekleme, Bilgi İsteme, Günlük Kaydı, Kökler)
- **Taşıma Mekanizmaları**: STDIO ve Streamable HTTP taşıma belgelerinin doğruluğu doğrulandı
- **Güvenlik Rehberi**: Güncel MCP Security Best Practices belgeleriyle uyum doğrulandı

#### Belgelenen Önemli MCP 2025-11-25 Özellikleri
- **OpenID Connect Keşfi**: OIDC aracılığıyla kimlik doğrulama sunucusu keşfi
- **OAuth İstemci Kimliği Meta Veri Belgeleri**: Önerilen istemci kaydı mekanizması
- **JSON Schema 2020-12**: MCP şema tanımları için varsayılan lehçe
- **SDK Katman Sistemi**: SDK özellik desteği ve bakımı için gereksinimler resmileştirildi
- **Yönetişim Yapısı**: MCP yönetişiminde Çalışma Grupları ve İlgi Grupları resmileştirildi

### Güvenlik Belgelerinde Önemli Güncelleme (02-Security/)

#### MCP Security Summit Çalıştayı (Sherpa) Entegrasyonu
- **Yeni Uygulamalı Eğitim Kaynağı**: Kapsamlı entegrasyon eklendi [MCP Security Summit Çalıştayı (Sherpa)](https://azure-samples.github.io/sherpa/) tüm güvenlik belgelerine
- **Keşif Rotası Kapsamı**: Ana Kamp'tan Zirve'ye kamp kamp ilerleyiş belgelendi
- **OWASP Uyumu**: Tüm güvenlik rehberleri artık OWASP MCP Azure Security Guide riskleriyle eşleştirildi

#### OWASP MCP Top 10 Entegrasyonu
- **Yeni Bölüm**: Ana Security README dosyasına Azure azaltımlarıyla birlikte OWASP MCP Top 10 Güvenlik Riskleri tablosu eklendi
- **Risk Temelli Belgelendirme**: mcp-security-controls-2025.md, her güvenlik alanı için OWASP MCP risk referanslarıyla güncellendi
- **Referans Mimari**: OWASP MCP Azure Security Guide referans mimarisine ve uygulama kalıplarına bağlantı verildi

#### Güncellenen Güvenlik Dosyaları
- **README.md**: Sherpa Çalıştayı'na genel bakış, keşif rotası tablosu, OWASP MCP Top 10 risk özeti ve uygulamalı eğitim bölümü eklendi
- **mcp-security-controls-2025.md**: Başlık Şubat 2026 olarak güncellendi, OWASP risk referansları eklendi (MCP01-MCP08), belirtim sürümü tutarsızlığı düzeltildi
- **mcp-security-best-practices-2025.md**: Sherpa ve OWASP kaynakları bölümü eklendi, zaman damgası güncellendi
- **mcp-best-practices.md**: Sherpa ve OWASP bağlantıları içeren uygulamalı eğitim bölümü eklendi
- **azure-content-safety-implementation.md**: OWASP MCP06 referansı, Sherpa Camp 3 uyumu ve ek kaynaklar bölümü eklendi

#### Eklenen Yeni Kaynak Bağlantıları
- [MCP Security Summit Çalıştayı (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCP risklerine ait ayrı sayfalar (MCP01-MCP10)

### Müfredat Genelinde MCP Specification 2025-11-25 Uyumu

#### Modül 03 - Başlarken
- **SDK Belgeleri**: Resmî SDK listesine Go SDK eklendi; tüm SDK referansları MCP Specification 2025-11-25 ile uyumlu olacak şekilde güncellendi
- **Taşıma Açıklaması**: STDIO ve HTTP Streaming taşıma açıklamaları açık belirtim referanslarıyla güncellendi

#### Modül 04 - Uygulamalı Gerçekleştirme
- **SDK Güncellemeleri**: Go SDK eklendi; SDK listesi belirtim sürümü referansıyla güncellendi
- **Yetkilendirme Belirtimi**: MCP Authorization belirtim bağlantısı güncel 2025-11-25 sürümüyle güncellendi

#### Modül 05 - İleri Konular
- **Yeni Özellikler**: Yeni MCP Specification 2025-11-25 özellikleri hakkında not eklendi (Görevler, Araç Açıklamaları, URL Modunda Bilgi İsteme, Kökler)
- **Güvenlik Kaynakları**: Ek referanslara OWASP MCP Top 10 ve Sherpa çalıştayı bağlantıları eklendi

#### Modül 06 - Topluluk Katkıları
- **SDK Listesi**: Swift ve Rust SDK'ları eklendi; belirtim bağlantısı 2025-11-25 sürümüne güncellendi
- **Belirtim Referansı**: MCP Specification bağlantısı doğrudan belirtim URL'sine güncellendi

#### Modül 07 - Erken Benimsemeden Alınan Dersler
- **Kaynak Güncellemeleri**: Ek kaynaklara MCP Specification 2025-11-25 bağlantısı ve OWASP MCP Top 10 eklendi

#### Modül 08 - En İyi Uygulamalar
- **Belirtim Sürümü**: MCP Specification referansı 2025-11-25 olarak güncellendi
- **Güvenlik Kaynakları**: Ek referanslara OWASP MCP Top 10 ve Sherpa çalıştayı eklendi

#### Modül 10 - Yapay Zekâ İş Akışlarını Kolaylaştırma
- **Rozet Güncellemesi**: MCP sürüm rozeti SDK sürümünden (1.9.3) belirtim sürümüne değiştirildi (2025-11-25)
- **Kaynak Bağlantıları**: MCP Specification bağlantısı güncellendi; OWASP MCP Top 10 eklendi

#### Modül 11 - MCP Sunucusu Uygulamalı Laboratuvarları
- **Belirtim Referansı**: MCP Specification bağlantısı 2025-11-25 sürümüne güncellendi
- **Güvenlik Kaynakları**: Resmî kaynaklara OWASP MCP Top 10 eklendi

## 18 Aralık 2025

### Güvenlik Belgeleri Güncellemesi - MCP Specification 2025-11-25

#### MCP Güvenliği İçin En İyi Uygulamalar (02-Security/mcp-best-practices.md) - Belirtim Sürümü Güncellemesi
- **Protokol Sürümü Güncellemesi**: En son MCP Specification 2025-11-25'e referans verecek şekilde güncellendi (25 Kasım 2025'te yayımlandı)
  - Tüm belirtim sürümü referansları 2025-06-18'den 2025-11-25'e güncellendi
  - Belge tarih referansları 18 Ağustos 2025'ten 18 Aralık 2025'e güncellendi
  - Tüm belirtim URL'lerinin güncel belgelere yöneldiği doğrulandı
- **İçerik Doğrulaması**: Güvenlik en iyi uygulamalarının en son standartlara göre kapsamlı doğrulaması
  - **Microsoft Güvenlik Çözümleri**: Prompt Shields için güncel terminoloji ve bağlantılar doğrulandı (önceden "Jailbreak risk detection" olarak adlandırılıyordu), Azure Content Safety, Microsoft Entra ID ve Azure Key Vault
  - **OAuth 2.1 Güvenliği**: En güncel OAuth güvenliği en iyi uygulamalarıyla uyum doğrulandı
  - **OWASP Standartları**: LLM'ler için OWASP Top 10 referanslarının güncelliği doğrulandı
  - **Azure Hizmetleri**: Tüm Microsoft Azure belge bağlantıları ve en iyi uygulamalar doğrulandı
- **Standartlara Uyum**: Referans verilen tüm güvenlik standartlarının güncel olduğu doğrulandı
  - NIST Yapay Zekâ Risk Yönetimi Çerçevesi
  - ISO 27001:2022
  - OAuth 2.1 Güvenliği İçin En İyi Uygulamalar
  - Azure güvenlik ve uyumluluk çerçeveleri
- **Uygulama Kaynakları**: Tüm uygulama kılavuzu bağlantıları ve kaynakları doğrulandı
  - Azure API Management kimlik doğrulama kalıpları
  - Microsoft Entra ID entegrasyon kılavuzları
  - Azure Key Vault gizli bilgilerinin yönetimi
  - DevSecOps işlem hatları ve izleme çözümleri

### Belge Kalite Güvencesi
- **Belirtim Uyumluluğu**: Tüm zorunlu MCP güvenlik gereksinimlerinin (MUST/MUST NOT) en son belirtimle uyumlu olması sağlandı
- **Kaynakların Güncelliği**: Microsoft belgelerine, güvenlik standartlarına ve uygulama kılavuzlarına verilen tüm harici bağlantılar doğrulandı
- **En İyi Uygulamaların Kapsamı**: Kimlik doğrulama, yetkilendirme, yapay zekâya özgü tehditler, tedarik zinciri güvenliği ve kurumsal kalıpların kapsamlı biçimde ele alındığı doğrulandı

## 6 Ekim 2025

### Başlarken Bölümünün Genişletilmesi – Gelişmiş Sunucu Kullanımı ve Basit Kimlik Doğrulama

#### Gelişmiş Sunucu Kullanımı (03-GettingStarted/10-advanced)
- **Yeni Bölüm Eklendi**: Hem standart hem de düşük seviyeli sunucu mimarilerini kapsayan, gelişmiş MCP sunucusu kullanımına ilişkin kapsamlı bir kılavuz eklendi.
  - **Standart ve Düşük Seviyeli Sunucu**: Her iki yaklaşım için Python ve TypeScript'te ayrıntılı karşılaştırma ve kod örnekleri.
  - **İşleyici Tabanlı Tasarım**: İşleyici tabanlı araç yönetiminin açıklaması/kaynak/ve ölçeklenebilir, esnek sunucu uygulamaları için istem yönetimi.
  - **Uygulamalı Kalıplar**: Gelişmiş özellikler ve mimari için düşük seviyeli sunucu kalıplarının yararlı olduğu gerçek dünya senaryoları.

#### Basit Kimlik Doğrulama (03-GettingStarted/11-simple-auth)
- **Yeni Bölüm Eklendi**: MCP sunucularında basit kimlik doğrulamayı uygulamaya yönelik adım adım kılavuz.
  - **Kimlik Doğrulama Kavramları**: Kimlik doğrulama ile yetkilendirme ve kimlik bilgisi yönetiminin açıkça açıklanması.
  - **Temel Kimlik Doğrulama Uygulaması**: Python'da ara katman tabanlı kimlik doğrulama kalıpları (Starlette) ve TypeScript'te (Express), kod örnekleriyle birlikte.
  - **Gelişmiş Güvenliğe Geçiş**: Basit kimlik doğrulamayla başlayıp OAuth 2.1 ve RBAC'ye ilerlemeye yönelik, gelişmiş güvenlik modüllerine referanslar içeren kılavuz.

Bu eklemeler, daha sağlam, güvenli ve esnek MCP sunucusu uygulamaları geliştirmek için uygulamaya dönük, pratik bir rehber sunarak temel kavramlarla gelişmiş üretim kalıpları arasındaki boşluğu dolduruyor.

## 29 Eylül 2025

### MCP Sunucusu Veritabanı Entegrasyonu Laboratuvarları - Kapsamlı Uygulamalı Öğrenme Yolu

#### 11-MCPServerHandsOnLabs - Yeni, Eksiksiz Veritabanı Entegrasyonu Müfredatı
- **13 Laboratuvarlık Eksiksiz Öğrenme Yolu**: PostgreSQL veritabanı entegrasyonuyla üretime hazır MCP sunucuları geliştirmeye yönelik kapsamlı uygulamalı müfredat eklendi
  - **Gerçek Dünya Uygulaması**: Kurumsal düzeyde kalıpları gösteren Zava Retail analitik kullanım senaryosu
  - **Yapılandırılmış Öğrenme İlerlemesi**:
    - **Laboratuvar 00-03: Temeller** - Giriş, Temel Mimari, Güvenlik ve Çok Kiracılı Yapı, Ortam Kurulumu
    - **Laboratuvar 04-06: MCP Sunucusunu Oluşturma** - Veritabanı Tasarımı ve Şema, MCP Sunucusu Uygulaması, Araç Geliştirme  
    - **Laboratuvar 07-09: Gelişmiş Özellikler** - Anlamsal Arama Entegrasyonu, Test ve Hata Ayıklama, VS Code Entegrasyonu
    - **Laboratuvar 10-12: Üretim ve En İyi Uygulamalar** - Dağıtım Stratejileri, İzleme ve Gözlemlenebilirlik, En İyi Uygulamalar ve Optimizasyon
  - **Kurumsal Teknolojiler**: FastMCP çerçevesi, pgvector ile PostgreSQL, Azure OpenAI yerleştirmeleri, Azure Container Apps, Application Insights
  - **Gelişmiş Özellikler**: Satır Düzeyinde Güvenlik (RLS), anlamsal arama, çok kiracılı veri erişimi, vektör yerleştirmeleri, gerçek zamanlı izleme

#### Terimlerin Standartlaştırılması - Modülden Laboratuvara Geçiş
- **Kapsamlı Belge Güncellemesi**: 11-MCPServerHandsOnLabs içindeki tüm README dosyaları, "Module" yerine "Lab" terimini kullanacak şekilde sistematik olarak güncellendi
  - **Bölüm Başlıkları**: 13 laboratuvarın tümünde "What This Module Covers" ifadesi "What This Lab Covers" olarak güncellendi
  - **İçerik Açıklaması**: Belge genelinde "This module provides..." ifadesi "This lab provides..." olarak değiştirildi
  - **Öğrenme Hedefleri**: "By the end of this module..." ifadesi "By the end of this lab..." olarak güncellendi 
  - **Gezinme Bağlantıları**: Çapraz referanslarda ve gezinme alanlarında "Module XX:" referanslarının tümü "Lab XX:" olarak değiştirildi
  - **Tamamlama Takibi**: "After completing this module..." ifadesi "After completing this lab..." olarak güncellendi
  - **Teknik Referanslar Korundu**: Yapılandırma dosyalarındaki Python modülü referansları korundu (ör. `"module": "mcp_server.main"`)

#### Çalışma Kılavuzunun Geliştirilmesi (study_guide.md)
- **Görsel Müfredat Haritası**: Kapsamlı laboratuvar yapısı görselleştirmesiyle yeni "11. Veritabanı Entegrasyonu Laboratuvarları" bölümü eklendi
- **Depo Yapısı**: Ayrıntılı 11-MCPServerHandsOnLabs açıklamasıyla ana bölüm sayısı ondan on bire çıkarıldı
- **Öğrenme Yolu Rehberi**: 00-11 bölümlerini kapsayacak şekilde gezinme yönergeleri geliştirildi
- **Teknoloji Kapsamı**: FastMCP, PostgreSQL ve Azure hizmetleri entegrasyonuna ilişkin ayrıntılar eklendi
- **Öğrenme Çıktıları**: Üretime hazır sunucu geliştirme, veritabanı entegrasyonu kalıpları ve kurumsal güvenlik vurgulandı

#### Ana README Yapısının Geliştirilmesi
- **Laboratuvar Temelli Terminoloji**: 11-MCPServerHandsOnLabs içindeki ana README.md, tutarlı biçimde "Lab" yapısını kullanacak şekilde güncellendi
- **Öğrenme Yolunun Düzenlenmesi**: Temel kavramlardan ileri düzey uygulamaya ve üretim ortamına dağıtıma kadar açık bir ilerleme
- **Gerçek Dünya Odaklılık**: Kurumsal düzeyde kalıp ve teknolojilerle pratik, uygulamalı öğrenmeye vurgu

### Belge Kalitesi ve Tutarlılık İyileştirmeleri
- **Uygulamalı Öğrenmeye Vurgu**: Belgeler genelinde pratik, laboratuvar temelli yaklaşım güçlendirildi
- **Kurumsal Kalıplara Odaklanma**: Üretime hazır uygulamalar ve kurumsal güvenlik hususları öne çıkarıldı
- **Teknoloji Entegrasyonu**: Modern Azure hizmetlerinin ve yapay zekâ entegrasyonu kalıplarının kapsamlı biçimde ele alınması
- **Öğrenme İlerlemesi**: Temel kavramlardan üretim ortamına dağıtıma uzanan açık ve yapılandırılmış bir yol

## 26 Eylül 2025

### Vaka Çalışmalarının Geliştirilmesi - GitHub MCP Registry Entegrasyonu

#### Vaka Çalışmaları (09-CaseStudy/) - Ekosistem Geliştirmeye Odaklanma
- **README.md**: Kapsamlı bir GitHub MCP Registry vaka çalışmasıyla büyük ölçüde genişletildi
  - **GitHub MCP Registry Vaka Çalışması**: GitHub'ın Eylül 2025'te başlattığı MCP Registry'yi inceleyen kapsamlı yeni vaka çalışması
    - **Sorun Analizi**: MCP sunucularının keşfi ve dağıtımındaki parçalanmış yapının yarattığı zorlukların ayrıntılı incelenmesi
    - **Çözüm Mimarisi**: GitHub'ın tek tıklamayla VS Code kurulumu sağlayan merkezi kayıt defteri yaklaşımı
    - **İş Etkisi**: Geliştirici işe alıştırma süreci ve üretkenliğindeki ölçülebilir iyileşmeler
    - **Stratejik Değer**: Modüler aracı dağıtımına ve araçlar arası birlikte çalışabilirliğe odaklanma
    - **Ekosistem Geliştirme**: Aracı entegrasyonu için temel platform olarak konumlandırma
  - **Geliştirilmiş Vaka Çalışması Yapısı**: Yedi vaka çalışmasının tümü tutarlı biçimlendirme ve kapsamlı açıklamalarla güncellendi
    - Azure AI Travel Agents: Çoklu aracı düzenlemesine vurgu
    - Azure DevOps Entegrasyonu: İş akışı otomasyonuna odaklanma
    - Gerçek Zamanlı Belge Alma: Python konsol istemcisi uygulaması
    - Etkileşimli Çalışma Planı Oluşturucu: Chainlit konuşmalı web uygulaması
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kapsamlı Sonuç**: Birden fazla MCP uygulama boyutunu kapsayan yedi vaka çalışmasını vurgulayan, yeniden yazılmış sonuç bölümü
    - Kurumsal Entegrasyon, Çoklu Aracı Orkestrasyonu, Geliştirici Verimliliği
    - Ekosistem Geliştirme, Eğitim Uygulamaları kategorilendirmesi
    - Mimari kalıplar, uygulama stratejileri ve en iyi uygulamalar hakkında geliştirilmiş içgörüler
    - MCP'nin olgun ve üretime hazır bir protokol olduğuna vurgu

#### Çalışma Kılavuzu Güncellemeleri (study_guide.md)
- **Görsel Müfredat Haritası**: Vaka Çalışmaları bölümüne GitHub MCP Registry'yi ekleyecek şekilde güncellenmiş zihin haritası
- **Vaka Çalışmaları Açıklaması**: Genel açıklamalar, yedi kapsamlı vaka çalışmasının ayrıntılı dökümüne dönüştürüldü
- **Depo Yapısı**: Belirli uygulama ayrıntılarıyla kapsamlı vaka çalışması kapsamını yansıtacak şekilde 10. bölüm güncellendi
- **Değişiklik Günlüğü Entegrasyonu**: GitHub MCP Registry'nin eklenmesini ve vaka çalışması iyileştirmelerini belgeleyen 26 Eylül 2025 tarihli bir kayıt eklendi
- **Tarih Güncellemeleri**: En son revizyonu yansıtacak şekilde altbilgi zaman damgası güncellendi (26 Eylül 2025)

### Belgelendirme Kalitesindeki İyileştirmeler
- **Tutarlılığın Artırılması**: Yedi örneğin tamamında vaka çalışması biçimi ve yapısı standartlaştırıldı
- **Kapsamlı İçerik**: Vaka çalışmaları artık kurumsal, geliştirici verimliliği ve ekosistem geliştirme senaryolarını kapsıyor
- **Stratejik Konumlandırma**: MCP'nin aracı tabanlı sistem dağıtımı için temel platform olduğuna daha fazla vurgu yapıldı
- **Kaynak Entegrasyonu**: GitHub MCP Registry bağlantısını içerecek şekilde ek kaynaklar güncellendi

## 15 Eylül 2025

### İleri Konuların Genişletilmesi - Özel Aktarımlar ve Bağlam Mühendisliği

#### MCP Özel Aktarımları (05-AdvancedTopics/mcp-transport/) - Yeni İleri Düzey Uygulama Kılavuzu
- **README.md**: Özel MCP aktarım mekanizmaları için eksiksiz uygulama kılavuzu
  - **Azure Event Grid Aktarımı**: Kapsamlı sunucusuz, olay odaklı aktarım uygulaması
    - C#, Azure Functions entegrasyonuyla TypeScript ve Python örnekleri
    - Ölçeklenebilir MCP çözümleri için olay odaklı mimari kalıpları
    - Webhook alıcıları ve anlık iletime dayalı ileti işleme
  - **Azure Event Hubs Aktarımı**: Yüksek verimli akış aktarımı uygulaması
    - Düşük gecikmeli senaryolar için gerçek zamanlı akış özellikleri
    - Bölümlendirme stratejileri ve denetim noktası yönetimi
    - İleti gruplama ve performans optimizasyonu
  - **Kurumsal Entegrasyon Kalıpları**: Üretime hazır mimari örnekleri
    - Birden fazla Azure Functions arasında dağıtık MCP işleme
    - Birden fazla aktarım türünü birleştiren hibrit aktarım mimarileri
    - İleti kalıcılığı, güvenilirlik ve hata işleme stratejileri
  - **Güvenlik ve İzleme**: Azure Key Vault entegrasyonu ve gözlemlenebilirlik kalıpları
    - Yönetilen kimlik ile kimlik doğrulama ve en az ayrıcalıklı erişim
    - Application Insights telemetrisi ve performans izleme
    - Devre kesici ve hata toleransı kalıpları
  - **Test Çerçeveleri**: Özel aktarımlar için kapsamlı test stratejileri
    - Test çiftleri ve taklit çerçeveleriyle birim testi
    - Azure Test Containers ile entegrasyon testi
    - Performans ve yük testiyle ilgili hususlar

#### Bağlam Mühendisliği (05-AdvancedTopics/mcp-contextengineering/) - Gelişmekte Olan Yapay Zekâ Disiplini
- **README.md**: Gelişmekte olan bir alan olarak bağlam mühendisliğinin kapsamlı incelenmesi
  - **Temel İlkeler**: Eksiksiz bağlam paylaşımı, eylem kararlarından haberdar olma ve bağlam penceresi yönetimi
  - **MCP Protokolüyle Uyum**: MCP tasarımının bağlam mühendisliği zorluklarını nasıl ele aldığı
    - Bağlam penceresi sınırlamaları ve aşamalı yükleme stratejileri
    - İlgililiğin belirlenmesi ve dinamik bağlam alma
    - Çok modlu bağlam işleme ve güvenlik hususları
  - **Uygulama Yaklaşımları**: Tek iş parçacıklı ve çoklu aracı mimarileri
    - Bağlamı parçalara ayırma ve önceliklendirme teknikleri
    - Aşamalı bağlam yükleme ve sıkıştırma stratejileri
    - Katmanlı bağlam yaklaşımları ve alma optimizasyonu
  - **Ölçüm Çerçevesi**: Bağlam etkinliğini değerlendirmeye yönelik gelişmekte olan ölçütler
    - Girdi verimliliği, performans, kalite ve kullanıcı deneyimiyle ilgili hususlar
    - Bağlam optimizasyonuna yönelik deneysel yaklaşımlar
    - Başarısızlık analizi ve iyileştirme yöntemleri

#### Müfredat Gezinme Güncellemeleri (README.md)
- **Geliştirilmiş Modül Yapısı**: Yeni ileri konuları içerecek şekilde müfredat tablosu güncellendi
  - Bağlam Mühendisliği (5.14) ve Özel Aktarım (5.15) kayıtları eklendi
  - Tüm modüllerde tutarlı biçimlendirme ve gezinme bağlantıları
  - Açıklamalar mevcut içerik kapsamını yansıtacak şekilde güncellendi

### Dizin Yapısı İyileştirmeleri
- **Adlandırmanın Standartlaştırılması**: Diğer ileri konu klasörleriyle tutarlılık sağlamak için "mcp transport", "mcp-transport" olarak yeniden adlandırıldı
- **İçerik Düzenleme**: 05-AdvancedTopics altındaki tüm klasörler artık tutarlı bir adlandırma düzenini izliyor (mcp-[topic])

### Belgelendirme Kalitesi İyileştirmeleri
- **MCP Spesifikasyonuyla Uyum**: Yeni içeriğin tamamında güncel MCP Specification 2025-06-18'e atıfta bulunuluyor
- **Çok Dilli Örnekler**: Kapsamlı kod örnekleri: C#, TypeScript ve Python
- **Kurumsal Odak**: Her yerde üretime hazır kalıplar ve Azure bulut entegrasyonu
- **Görsel Belgelendirme**: Mimariyi ve akışları görselleştirmek için Mermaid diyagramları

## 18 Ağustos 2025

### Belgelendirmenin Kapsamlı Güncellemesi - MCP 2025-06-18 Standartları

#### MCP Güvenlik En İyi Uygulamaları (02-Security/) - Tam Kapsamlı Modernleştirme
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: MCP Specification 2025-06-18 ile uyumlu, baştan sona yeniden yazıldı
  - **Zorunlu Gereksinimler**: Resmî spesifikasyondaki açık MUST/MUST NOT gereksinimleri, belirgin görsel işaretlerle eklendi
  - **12 Temel Güvenlik Uygulaması**: 15 maddelik liste, kapsamlı güvenlik alanları hâlinde yeniden düzenlendi
    - Harici kimlik sağlayıcı entegrasyonuyla belirteç güvenliği ve kimlik doğrulama
    - Kriptografik gereksinimlerle oturum yönetimi ve aktarım güvenliği
    - Microsoft Prompt Shields entegrasyonuyla yapay zekâya özgü tehdit koruması
    - En az ayrıcalık ilkesiyle erişim denetimi ve izinler
    - Azure Content Safety entegrasyonuyla içerik güvenliği ve izleme
    - Kapsamlı bileşen doğrulamasıyla tedarik zinciri güvenliği
    - PKCE uygulamasıyla OAuth güvenliği ve şaşkın vekil saldırısının önlenmesi
    - Otomatik özelliklerle olay müdahalesi ve kurtarma
    - Mevzuata uyumlu uygunluk ve yönetişim
    - Sıfır güven mimarisiyle ileri düzey güvenlik denetimleri
    - Kapsamlı çözümlerle Microsoft güvenlik ekosistemi entegrasyonu
    - Uyarlanabilir uygulamalarla sürekli güvenlik gelişimi
  - **Microsoft Güvenlik Çözümleri**: Prompt Shields, Azure Content Safety, Entra ID ve GitHub Advanced Security için gelişmiş entegrasyon kılavuzu
  - **Uygulama Kaynakları**: Resmî MCP Belgeleri, Microsoft Güvenlik Çözümleri, Güvenlik Standartları ve Uygulama Kılavuzlarına göre kategorilere ayrılmış kapsamlı kaynak bağlantıları

#### İleri Düzey Güvenlik Denetimleri (02-Security/) - Kurumsal Uygulama
- **MCP-SECURITY-CONTROLS-2025.md**: Kurumsal düzeyde güvenlik çerçevesiyle tamamen yenilendi
  - **9 Kapsamlı Güvenlik Alanı**: Temel denetimlerden ayrıntılı kurumsal çerçeveye genişletildi
    - Microsoft Entra ID entegrasyonuyla ileri düzey kimlik doğrulama ve yetkilendirme
    - Kapsamlı doğrulamayla belirteç güvenliği ve belirteç aktarımını önleme denetimleri
    - Oturum ele geçirmeyi önleyen oturum güvenliği denetimleri
    - İstem enjeksiyonu ve araç zehirlenmesini önleyen, yapay zekâya özgü güvenlik denetimleri
    - OAuth proxy güvenliğiyle şaşkın vekil saldırısının önlenmesi
    - Korumalı alan ve yalıtım ile araç yürütme güvenliği
    - Bağımlılık doğrulamasıyla tedarik zinciri güvenliği denetimleri
    - SIEM entegrasyonuyla izleme ve tespit denetimleri
    - Otomatik özelliklerle olay müdahalesi ve kurtarma
  - **Uygulama Örnekleri**: Ayrıntılı YAML yapılandırma blokları ve kod örnekleri eklendi
  - **Microsoft Çözümleri Entegrasyonu**: Azure güvenlik hizmetleri, GitHub Advanced Security ve kurumsal kimlik yönetiminin kapsamlı ele alınması

#### İleri Konular Güvenliği (05-AdvancedTopics/mcp-security/) - Üretime Hazır Uygulama
- **README.md**: Kurumsal güvenlik uygulaması için tamamen yeniden yazıldı
  - **Güncel Spesifikasyonla Uyum**: Zorunlu güvenlik gereksinimleriyle MCP Specification 2025-06-18'e güncellendi
  - **Geliştirilmiş Kimlik Doğrulama**: Kapsamlı .NET ve Java Spring Security örnekleriyle Microsoft Entra ID entegrasyonu
  - **Yapay Zekâ Güvenliği Entegrasyonu**: Ayrıntılı Python örnekleriyle Microsoft Prompt Shields ve Azure Content Safety uygulaması
  - **İleri Düzey Tehdit Azaltma**: Aşağıdakiler için kapsamlı uygulama örnekleri
    - PKCE ve kullanıcı izni doğrulamasıyla şaşkın vekil saldırısının önlenmesi
    - Hedef kitle doğrulaması ve güvenli belirteç yönetimiyle belirteç aktarımının önlenmesi
    - Kriptografik bağlama ve davranış analiziyla oturum ele geçirmenin önlenmesi
  - **Kurumsal Güvenlik Entegrasyonu**: Azure Application Insights izleme, tehdit algılama işlem hatları ve tedarik zinciri güvenliği
  - **Uygulama Kontrol Listesi**: Microsoft güvenlik ekosisteminin faydalarıyla zorunlu ve önerilen güvenlik denetimlerinin açıkça ayrılması

### Belgelendirme Kalitesi ve Standartlarla Uyum
- **Spesifikasyon Referansları**: Tüm referanslar güncel MCP Specification 2025-06-18'e göre güncellendi
- **Microsoft Güvenlik Ekosistemi**: Tüm güvenlik belgelerinde entegrasyon kılavuzu geliştirildi
- **Uygulamaya Yönelik Yaklaşım**: Kurumsal kalıplarla .NET, Java ve Python'da ayrıntılı kod örnekleri eklendi
- **Kaynakların Düzenlenmesi**: Resmî belgeler, güvenlik standartları ve uygulama kılavuzları kapsamlı biçimde kategorilere ayrıldı
- **Görsel İşaretler**: Zorunlu gereksinimlerle önerilen uygulamalar açıkça işaretlendi


#### Temel Kavramlar (01-CoreConcepts/) - Tam Kapsamlı Modernleştirme
- **Protokol Sürümü Güncellemesi**: Tarih tabanlı sürüm oluşturma ile güncel MCP Specification 2025-06-18'e atıfta bulunacak şekilde güncellendi (YYYY-MM-DD biçimi)
- **Mimari İyileştirme**: Hosts, Clients ve Servers açıklamaları güncel MCP mimari kalıplarını yansıtacak şekilde geliştirildi
  - Hosts artık birden fazla MCP istemci bağlantısını koordine eden yapay zekâ uygulamaları olarak açıkça tanımlanıyor
  - Clients, bire bir sunucu ilişkilerini sürdüren protokol bağlayıcıları olarak tanımlanıyor
  - Servers, yerel ve uzak dağıtım senaryolarını kapsayacak şekilde geliştirildi
- **İlkel Yapıların Yeniden Düzenlenmesi**: Sunucu ve istemci ilkelleri tamamen yenilendi
  - Sunucu İlkelleri: Kaynaklar (veri kaynakları), İstemler (şablonlar), Araçlar (yürütülebilir işlevler) ayrıntılı açıklamalar ve örneklerle
  - İstemci İlkelleri: Örnekleme (LLM tamamlamaları), Bilgi İsteme (kullanıcı girdisi), Günlük Kaydı (hata ayıklama/izleme)
  - Güncel keşif (`*/list`), alma (`*/get`)ve yürütme (`*/call`) yöntem kalıplarıyla güncellendi
- **Protokol Mimarisi**: İki katmanlı mimari modeli tanıtıldı
  - Veri Katmanı: Yaşam döngüsü yönetimi ve ilkelleri içeren JSON-RPC 2.0 temeli
  - Aktarım Katmanı: STDIO (yerel) ve SSE ile Streamable HTTP (uzak) aktarım mekanizmaları
- **Güvenlik Çerçevesi**: Açık kullanıcı izni, veri gizliliğinin korunması, araç yürütme güvenliği ve aktarım katmanı güvenliği dâhil kapsamlı güvenlik ilkeleri
- **İletişim Kalıpları**: Protokol iletileri başlatma, keşif, yürütme ve bildirim akışlarını gösterecek şekilde güncellendi
- **Kod Örnekleri**: Çok dilli örnekler yenilendi (.NET, Java, Python, JavaScript) güncel MCP SDK kalıplarını yansıtacak şekilde

#### Güvenlik (02-Security/) - Kapsamlı Güvenlik Yenilemesi  
- **Standartlarla Uyum**: MCP Specification 2025-06-18 güvenlik gereksinimleriyle tam uyum
- **Kimlik Doğrulamanın Gelişimi**: Özel OAuth sunucularından harici kimlik sağlayıcı yetkilendirmesine geçiş belgelendi (Microsoft Entra ID)
- **Yapay Zekâya Özgü Tehdit Analizi**: Modern yapay zekâ saldırı vektörlerinin kapsamı genişletildi
  - Gerçek dünyadan örneklerle ayrıntılı istem enjeksiyonu saldırı senaryoları
  - Araç zehirleme mekanizmaları ve "rug pull" saldırı kalıpları
  - Bağlam penceresini zehirleme ve modelin kafasını karıştırma saldırıları
- **Microsoft Yapay Zekâ Güvenliği Çözümleri**: Microsoft güvenlik ekosisteminin kapsamlı ele alınması
  - Gelişmiş algılama, vurgulama ve sınırlayıcı teknikleriyle AI Prompt Shields
  - Azure Content Safety entegrasyon kalıpları
  - Tedarik zincirini korumak için GitHub Advanced Security
- **İleri Düzey Tehdit Azaltma**: Aşağıdakiler için ayrıntılı güvenlik denetimleri
  - MCP'ye özgü saldırı senaryoları ve kriptografik oturum kimliği gereksinimleriyle oturum ele geçirme
  - Açık izin gereksinimleriyle MCP proxy senaryolarında şaşkın vekil sorunları
  - Zorunlu doğrulama denetimleriyle belirteç aktarımı güvenlik açıkları
- **Tedarik Zinciri Güvenliği**: Temel modeller, gömme hizmetleri, bağlam sağlayıcıları ve üçüncü taraf API'leri dâhil yapay zekâ tedarik zinciri kapsamı genişletildi
- **Temel Güvenlik**: Sıfır güven mimarisi ve Microsoft güvenlik ekosistemi dâhil kurumsal güvenlik kalıplarıyla entegrasyon geliştirildi
- **Kaynakların Düzenlenmesi**: Kapsamlı kaynak bağlantıları türe göre kategorilere ayrıldı (Resmî Belgeler, Standartlar, Araştırmalar, Microsoft Çözümleri, Uygulama Kılavuzları)

### Belgelendirme Kalitesinde İyileştirmeler
- **Yapılandırılmış Öğrenme Hedefleri**: Belirli ve uygulanabilir sonuçlar içeren öğrenme hedefleri geliştirildi 
- **Çapraz Referanslar**: İlgili güvenlik ve temel kavram konuları arasına bağlantılar eklendi
- **Güncel Bilgiler**: Tüm tarih referansları ve spesifikasyon bağlantıları güncel standartlara göre yenilendi
- **Uygulama Kılavuzu**: Her iki bölüm boyunca belirli ve uygulanabilir uygulama yönergeleri eklendi

## 16 Temmuz 2025

### README ve Gezinme İyileştirmeleri
- README.md dosyasındaki müfredat gezinmesi baştan tasarlanıp yenilendi
- Etiketler `<details>` daha erişilebilir, tablo tabanlı bir biçimle değiştirildi
- Yeni " klasöründe alternatif düzen seçenekleri oluşturuldualternative_layouts"
- Kart tabanlı, sekmeli ve akordeon tarzı gezinme örnekleri eklendi
- Depo yapısı bölümü, en güncel tüm dosyaları içerecek şekilde güncellendi
- "Bu Müfredat Nasıl Kullanılır" bölümü, açık önerilerle geliştirildi
- MCP spesifikasyonu bağlantıları doğru URL'lere yönlendirilecek şekilde güncellendi
- Bağlam Mühendisliği bölümü eklendi (5.14) müfredat yapısına

### Çalışma Kılavuzu Güncellemeleri
- Çalışma kılavuzu, mevcut depo yapısıyla uyumlu olacak şekilde tamamen gözden geçirildi
- MCP İstemcileri ve Araçları ile Popüler MCP Sunucuları için yeni bölümler eklendi
- Görsel Müfredat Haritası tüm konuları doğru biçimde yansıtacak şekilde güncellendi
- İleri Konular açıklamaları, tüm uzmanlık alanlarını kapsayacak şekilde geliştirildi
- Vaka Çalışmaları bölümü mevcut örnekleri yansıtacak şekilde güncellendi
- Bu kapsamlı değişiklik günlüğü eklendi

### Topluluk Katkıları (06-CommunityContributions/)
- Görsel üretimi için MCP sunucuları hakkında ayrıntılı bilgiler eklendi
- VSCode'da Claude kullanımı hakkında kapsamlı bir bölüm eklendi
- Cline terminal istemcisinin kurulumu ve kullanım yönergeleri eklendi
- Tüm popüler istemci seçeneklerini içerecek şekilde MCP istemcisi bölümü güncellendi
- Katkı örnekleri daha doğru kod örnekleriyle geliştirildi

### İleri Konular (05-AdvancedTopics/)
- Tüm uzmanlık konusu klasörleri tutarlı adlandırmayla düzenlendi
- Bağlam mühendisliği materyalleri ve örnekleri eklendi
- Foundry aracı entegrasyonu belgeleri eklendi
- Entra ID güvenlik entegrasyonu belgeleri geliştirildi

## 11 Haziran 2025

### İlk Oluşturma
- MCP for Beginners müfredatının ilk sürümü yayımlandı
- 10 ana bölümün tümü için temel yapı oluşturuldu
- Gezinme için Görsel Müfredat Haritası eklendi
- Birden fazla programlama dilinde ilk örnek projeler eklendi

### Başlangıç (03-GettingStarted/)
- İlk sunucu uygulaması örnekleri oluşturuldu
- İstemci geliştirme yönergeleri eklendi
- LLM istemci entegrasyonu talimatları eklendi
- VS Code entegrasyonu belgeleri eklendi
- Sunucu Tarafından Gönderilen Olaylar uygulandı (SSE) sunucu örnekleri

### Temel Kavramlar (01-CoreConcepts/)
- İstemci-sunucu mimarisinin ayrıntılı açıklaması eklendi
- Temel protokol bileşenlerine ilişkin belgeler oluşturuldu
- MCP'deki mesajlaşma kalıpları belgelendi

## 23 Mayıs 2025

### Depo Yapısı
- Depo, temel klasör yapısıyla başlatıldı
- Her ana bölüm için README dosyaları oluşturuldu
- Çeviri altyapısı kuruldu
- Görsel öğeler ve diyagramlar eklendi

### Belgeler
- Müfredatın genel açıklamasını içeren ilk README.md oluşturuldu
- Eklendi CODE_OF_CONDUCT.md ve SECURITY.md
- Yardım alma yönergelerini içeren SUPPORT.md oluşturuldu
- İlk çalışma kılavuzu yapısı oluşturuldu

## 15 Nisan 2025

### Planlama ve Çerçeve
- MCP for Beginners müfredatı için ilk planlama yapıldı
- Öğrenme hedefleri ve hedef kitle belirlendi
- Müfredatın 10 bölümlük yapısı taslağı oluşturuldu
- Örnekler ve vaka çalışmaları için kavramsal çerçeve geliştirildi
- Temel kavramlar için ilk prototip örnekler oluşturuldu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->