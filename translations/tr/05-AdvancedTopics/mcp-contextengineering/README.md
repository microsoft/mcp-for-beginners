# MCP ekosisteminde bağlam mühendisliği

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Çalıştırılabilir bağlam örnekleri Python kullanır **3.13.17** ve resmi
`mcp` SDK **2.3.0**, şu dosyada sabitlenmiştir: [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Aşama 5 · İleri Düzey · Tahmini süre: 60–120 dakika**, kurulum, indirmeler
ve bulut provizyonu hariç. Önce şunları tamamlayın: [Modül 09](../../09-CaseStudy/README.md)
ve [açık bağlam dersini](../mcp-root-contexts/README.md).
Tokenlaştırma, metni modelin işlediği birimlere böler; belirteçler her zaman
kelimelerle bire bir örtüşmez.

MCP, bir konuşmayı örtük olarak kalıcı hâle getirmez veya bir protokol oturumu başlatmaz.
Seçili bağlamı araç bağımsız değişkenlerinde veya kaynak URI'lerinde iletin; uygulama durumunu çağrılar arasında taşımak için
yetkilendirilmiş, sunucu tarafından oluşturulan tanıtıcıları kullanın.
[Açık bağlam dersi](../mcp-root-contexts/README.md) kullanımdan kaldırılan Roots'a alternatifleri gösterir
Operasyonel günlükleri stderr'e veya
kullanımdan kaldırılan bir protokol Logging özelliği yerine OpenTelemetry'ye gönderin.

## Genel Bakış

Bağlam mühendisliği, istemciler ile yapay zekâ hizmetleri arasındaki etkileşimlerde bilgilerin nasıl yapılandırıldığını, sunulduğunu ve sürdürüldüğünü inceleyen, yapay zekâ alanında gelişmekte olan bir kavramdır. Model Context Protocol (MCP) ekosistemi geliştikçe, bağlamı etkili biçimde yönetmenin önemini anlamak giderek daha önemli hâle geliyor. Bu modül, bağlam mühendisliği kavramını tanıtıyor ve MCP uygulamalarındaki potansiyel kullanım alanlarını inceliyor.

## Öğrenme Hedefleri

Bu modülün sonunda şunları yapabileceksiniz:

- Bağlam mühendisliğinin gelişmekte olan kavramını ve MCP uygulamalarındaki potansiyel rolünü anlamak
- MCP protokol tasarımının ele aldığı bağlam yönetimiyle ilgili temel zorlukları belirlemek
- Bağlamı daha iyi işleyerek model performansını artırma tekniklerini incelemek
- Bağlam etkinliğini ölçme ve değerlendirme yaklaşımlarını göz önünde bulundurmak
- MCP çerçevesiyle yapay zekâ deneyimlerini iyileştirmek için bu gelişmekte olan kavramları uygulamak

## Bağlam Mühendisliğine Giriş

Bağlam mühendisliği; kullanıcılar, uygulamalar ve yapay zekâ modelleri arasındaki bilgi akışının bilinçli biçimde tasarlanmasına ve yönetilmesine odaklanan, gelişmekte olan bir kavramdır. İstem mühendisliği gibi yerleşik alanlardan farklı olarak bağlam mühendisliği, uygulayıcıların yapay zekâ modellerine doğru bilgiyi doğru zamanda sunmanın kendine özgü zorluklarını çözmeye çalışmasıyla hâlâ tanımlanmaktadır.

Büyük dil modelleri (LLM'ler) geliştikçe bağlamın önemi giderek daha belirgin hâle geldi. Sağladığımız bağlamın niteliği, ilgililiği ve yapısı model çıktıları üzerinde doğrudan etkilidir. Bağlam mühendisliği bu ilişkiyi inceler ve etkili bağlam yönetimi ilkeleri geliştirmeyi amaçlar.

> "2025'te piyasadaki modeller son derece zeki. Ancak en zeki insan bile, kendisinden ne yapmasının istendiğine dair bağlam olmadan işini etkili biçimde yapamaz... 'Bağlam mühendisliği', istem mühendisliğinin bir sonraki aşamasıdır. Dinamik bir sistemde bunu otomatik olarak yapmakla ilgilidir." — Walden Yan, Cognition AI

Bağlam mühendisliği şu alanları kapsayabilir:

1. **Bağlam Seçimi**: Belirli bir görev için hangi bilgilerin ilgili olduğunu belirleme
2. **Bağlamı Yapılandırma**: Modelin kavrayışını en üst düzeye çıkarmak için bilgileri düzenleme
3. **Bağlamı Sunma**: Bilgilerin modellere nasıl ve ne zaman gönderileceğini iyileştirme
4. **Bağlamı Sürdürme**: Bağlamın zaman içindeki durumunu ve gelişimini yönetme
5. **Bağlamı Değerlendirme**: Bağlamın etkililiğini ölçme ve iyileştirme

Bu odak alanları, uygulamaların LLM'lere bağlam sunması için standart bir yol sağlayan MCP ekosistemi açısından özellikle önemlidir.


## Bağlam Yolculuğu Bakış Açısı

Bağlam mühendisliğini görselleştirmenin bir yolu, bilgilerin bir MCP sistemi boyunca izlediği yolculuğu takip etmektir:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Bağlam Yolculuğunun Temel Aşamaları:

1. **Kullanıcı Girdisi**: Kullanıcıdan gelen ham bilgi (metin, görseller, belgeler)
2. **Bağlamı Birleştirme**: Kullanıcı girdisini sistem bağlamı, konuşma geçmişi ve erişilen diğer bilgilerle birleştirme
3. **Modelin İşlemesi**: Yapay zekâ modeli, birleştirilmiş bağlamı işler
4. **Yanıt Oluşturma**: Model, sağlanan bağlama dayanarak çıktılar üretir
5. **Durum Yönetimi**: Sistem, etkileşime dayanarak dahili durumunu günceller

Bu bakış açısı, yapay zekâ sistemlerinde bağlamın dinamik doğasını vurgular ve her aşamada bilgilerin en iyi şekilde nasıl yönetileceğine ilişkin önemli sorular ortaya çıkarır.

## Bağlam Mühendisliğinde Gelişmekte Olan İlkeler

Bağlam mühendisliği alanı şekillenirken, uygulayıcıların çalışmalarından bazı ilkeler ortaya çıkmaya başlıyor. Bu ilkeler, MCP uygulamalarına ilişkin seçimlere yön vermeye yardımcı olabilir:

### İlke 1: İlgili ve yetkilendirilmiş bağlamı paylaşın

Bir karar vermeye yetkili bileşenler arasında, karar için gereken kanıtları tutarlı biçimde bulundurun
Bu kararı vermeye yetkili bileşenler arasında. Parçalanmayı önlemek için tüm geçmişi, kimlik bilgilerini
veya özel belgeleri paylaşmayın. İlgili kanıtları seçin,
kaynağını koruyun ve her alıcının izinlerini uygulayın.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

MCP uygulamalarında, açık kanıt paketlerini yetkilendirilmiş
sınırlar arasında iletin. Tutarlılık, en az ayrıcalık ilkesini geçersiz kılmaz.

### İlke 2: Eylemlerin Örtük Kararlar Taşıdığını Kabul Edin

Bir modelin gerçekleştirdiği her eylem, bağlamın nasıl yorumlanacağına ilişkin örtük kararlar içerir. Birden çok bileşen farklı bağlamlar üzerinde işlem yaptığında, bu örtük kararlar çelişerek tutarsız sonuçlara yol açabilir.

Bu ilkenin MCP uygulamaları açısından önemli sonuçları vardır:
- Karmaşık görevleri, parçalanmış bağlamla paralel yürütmek yerine doğrusal olarak işlemeyi tercih edin
- Her karar noktasına, okuma yetkisine sahip olduğu ilgili bilgileri sağlayın
- Gizli bilgileri iletmeden önceki kararları ve kaynak tanımlayıcılarını koruyun

### İlke 3: Bağlam Derinliği ile Pencere Sınırlamalarını Dengeleyin

Konuşmalar ve süreçler uzadıkça bağlam pencereleri sonunda dolar. Etkili bağlam mühendisliği, kapsamlı bağlam ile teknik sınırlamalar arasındaki bu gerilimi yönetme yaklaşımlarını araştırır.

Araştırılmakta olan olası yaklaşımlar şunlardır:
- Belirteç kullanımını azaltırken temel bilgileri koruyan bağlam sıkıştırma
- Mevcut ihtiyaçlarla ilgisine göre bağlamı aşamalı olarak yükleme
- Temel kararları ve olguları koruyarak önceki etkileşimleri özetleme

## Bağlam Zorlukları ve MCP Protokol Tasarımı

Model Context Protocol (MCP) bağlam yönetiminin kendine özgü zorluklarını göz önünde bulundurarak tasarlanmıştır. Bu zorlukları anlamak, MCP protokol tasarımının temel yönlerini açıklamaya yardımcı olur:


### Zorluk 1: Bağlam Penceresi Sınırlamaları
Çoğu yapay zekâ modelinin bağlam penceresi boyutu sabittir; bu da aynı anda işleyebilecekleri bilgi miktarını sınırlar.

**MCP Tasarımının Yanıtı:** 
- Protokol, verimli biçimde başvurulabilen yapılandırılmış, kaynak tabanlı bağlamı destekler
- Kaynaklar sayfalanabilir ve aşamalı olarak yüklenebilir

### Zorluk 2: İlgililiği Belirleme
Bağlama hangi bilgilerin en ilgili olduğunu belirlemek zordur.

**MCP Tasarımının Yanıtı:**
- Esnek araçlar, ihtiyaca göre bilgilerin dinamik olarak alınmasına olanak tanır
- Yapılandırılmış istemler, tutarlı bağlam düzenlemesi sağlar

### Zorluk 3: Bağlamın Kalıcılığı
Etkileşimler arasında durumu yönetmek, bağlamın dikkatle izlenmesini gerektirir.

**MCP Tasarımının Yanıtı:**
- Örtük protokol oturumu veya konuşma geçmişi yoktur
- Açık uygulama durumu, bağımsız değişkenler veya yetkilendirilmiş tanıtıcılar olarak iletilir
- Saklanan bir tanıtıcı çözümlenirken yeniden yetkilendirme, süre sonu ve iptal uygulanır

### Zorluk 4: Çok Modlu Bağlam
Farklı veri türleri (metin, görseller, yapılandırılmış veriler) farklı biçimlerde işlenmelidir.

**MCP Tasarımının Yanıtı:**
- Protokol tasarımı çeşitli içerik türlerine uyum sağlar
- Çok modlu bilgilerin standartlaştırılmış gösterimi

### Zorluk 5: Güvenlik ve Gizlilik
Bağlam çoğunlukla korunması gereken hassas bilgiler içerir.

**MCP Tasarımının Yanıtı:**
- İstemci ve sunucu sorumlulukları arasında belirgin sınırlar
- Veri ifşasını en aza indirmek için yerel işleme seçenekleri

Bu zorlukları ve MCP'nin bunları nasıl ele aldığını anlamak, daha gelişmiş bağlam mühendisliği tekniklerini incelemek için temel sağlar.

## Bağlam Mühendisliğinde Gelişmekte Olan Yaklaşımlar

Bağlam mühendisliği alanı geliştikçe, umut vadeden çeşitli yaklaşımlar ortaya çıkıyor. Bunlar yerleşik en iyi uygulamalardan ziyade mevcut düşünce biçimlerini yansıtır ve MCP uygulamalarına ilişkin deneyimimiz arttıkça büyük olasılıkla gelişmeye devam edecektir.

### 1. Tek İş Parçacıklı Doğrusal İşleme

Bağlamı dağıtan çok etmenli mimarilerin aksine, bazı uygulayıcılar tek iş parçacıklı doğrusal işlemenin daha tutarlı sonuçlar verdiğini görüyor. Bu yaklaşım, birleşik bağlamı koruma ilkesiyle uyumludur.
Aşağıdaki diyagram, bir görevin sonuç üretmeden önce art arda üç işlem
adımından geçtiğini gösterir.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Doğrusal işleme, her adımın önceki sonuçları almasını sağlar. Bunun
paralel işlemeye göre daha güvenilir veya verimli olup olmadığı göreve bağlıdır;
her iki yaklaşımı da aynı değerlendirme kümesiyle karşılaştırın.

### 2. Bağlamı Parçalara Ayırma ve Önceliklendirme

Büyük bağlamları yönetilebilir parçalara bölmek ve en önemli olanlara öncelik vermek.

Çalıştırılabilir [bağlam sunucusuyla](../../../../05-AdvancedTopics/samples/advanced_server.py) ve
[istemciyle](../../../../05-AdvancedTopics/samples/advanced_client.py)başlayın. Sunucu, izin verilenler listesinde yer alan bir
katalog ve belge kaynak şablonu sunar; istemci bir belge seçer ve
araç çağrıları arasında açık bir tanıtıcı iletir. Bu örnek düzenek parçalama, sıralama veya içerik oluşturma işlemlerini uygulamaz.

Daha büyük bir derlemde belgeleri sıralamadan önce yetkilendirin, onları
sınırları belirlenmiş parçalara bölün, sorguya göre sıralayın ve seçilen bağlamı
birleştirirken kaynak tanımlayıcılarını koruyun. Sabit bir değerlendirme kümesine göre
geri çağırmayı ve belirteç kullanımını ölçün. Bu, bir MCP
özelliği değil, uygulamanın erişim mantığıdır. Mevcut tüm belgeleri değil, yalnızca ilgili ve
yetkilendirilmiş bağlamı paylaşın.

Şuradan `05-AdvancedTopics`örneği çalıştırın:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Bu örnek düzenek herkese açık yerel belgeleri kullanır; canlı bir erişim
dizini sorgulamaz veya model çıktısını değerlendirmez. Bunları ayrı ayrı değerlendirmek için
sağlayıcıları yapılandırın ve sonuçları bir değerlendirme veri kümesiyle karşılaştırın.

Şunlar için çıktıyı kontrol edin: katalog girişleri `security` ve `weather`, ardından
seçili hava durumu belgesi ve başlangıç düzeyinde bir açıklama. Bağlam tanıtıcısı
sunucuda tutulan durumu gösterir; kimlik bilgisi veya protokol oturumu değildir.
İstemci içe aktaramıyorsa `mcp`ortamı
[modül kurulumunda](../README.md#run-and-validate) etkinleştirin ve yeniden çalıştırın.

Şunu deneyin: Soru hava durumuyla ilgiliyse hangi örnek düzenek belgesini
seçmelisiniz ve kataloğun tamamını özel bağlam olarak göndermeli misiniz? Yalnızca ilgili,
`weather` yetkilendirilmiş bilgileri seçip gönderin. Katalog
sentetiktir; onu seçmek, canlı bir erişim sisteminin niteliğini kanıtlamaz.

### 3. Bağlamı Aşamalı Yükleme

Bağlamın tamamını bir kerede değil, gerektiği ölçüde aşamalı olarak yükleme.
Aşağıdaki diyagramda bir uygulama ilk isteği gönderir, sunucu
minimum bağlamı kullanarak modele sorar ve gerekiyorsa son yanıtı kullanıcıya
döndürmeden önce bağlam ekler.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

Bağlamı aşamalı yükleme, minimum bağlamla başlar ve yalnızca gerektiğinde genişler. Bu, karmaşık soruları yanıtlama olanağını korurken basit sorgularda belirteç kullanımını önemli ölçüde azaltabilir.

### 4. Bağlamı Sıkıştırma ve Özetleme

Temel bilgileri korurken bağlamın boyutunu küçültme.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Bağlam sıkıştırma şunlara odaklanır:
- Gereksiz bilgileri kaldırma
- Uzun içerikleri özetleme
- Temel olguları ve ayrıntıları çıkarma
- Kritik bağlam öğelerini koruma
- Belirteç kullanımını verimli hâle getirme

Bu yaklaşım, uzun konuşmaları bağlam pencereleri içinde tutmak veya büyük belgeleri verimli biçimde işlemek için özellikle yararlı olabilir. Bazı uygulayıcılar, konuşma geçmişini bağlam sıkıştırma ve özetleme amacıyla özel olarak tasarlanmış modeller kullanıyor.


## Bağlam Mühendisliğinde Araştırmaya Açık Hususlar

Bağlam mühendisliğinin gelişmekte olan alanını incelerken, MCP uygulamalarıyla çalışırken akılda tutulması gereken çeşitli hususlar vardır. Bunlar, uyulması zorunlu en iyi uygulamalar değil; belirli kullanım alanınızda iyileştirmeler sağlayabilecek araştırma alanlarıdır.

### Bağlam Hedeflerinizi Göz Önünde Bulundurun

Karmaşık bağlam yönetimi çözümleri uygulamadan önce neyi başarmaya çalıştığınızı açıkça tanımlayın:
- Modelin başarılı olması için hangi belirli bilgilere ihtiyacı var?
- Hangi bilgiler zorunlu, hangileri destekleyici?
- Performans kısıtlarınız neler (gecikme, belirteç sınırları, maliyetler)?

### Katmanlı Bağlam Yaklaşımlarını İnceleyin

Bazı uygulayıcılar, kavramsal katmanlar hâlinde düzenlenmiş bağlamla başarılı sonuçlar alıyor:
- **Temel Katman**: Modelin her zaman ihtiyaç duyduğu temel bilgiler
- **Durumsal Katman**: Mevcut etkileşime özgü bağlam
- **Destekleyici Katman**: Yararlı olabilecek ek bilgiler
- **Yedek Katman**: Yalnızca gerektiğinde erişilen bilgiler

### Erişim Stratejilerini Araştırın

Bağlamınızın etkililiği çoğu zaman bilgileri nasıl aldığınıza bağlıdır:
Gömme, anlamsal benzerliği karşılaştırmak için kullanılan sayısal bir gösterimdir.

- Kavramsal olarak ilgili bilgileri bulmak için anlamsal arama ve gömmeler
- Belirli olgusal ayrıntılar için anahtar sözcük tabanlı arama
- Birden çok erişim yöntemini birleştiren karma yaklaşımlar
- Kapsamı kategorilere, tarihlere veya kaynaklara göre daraltmak için meta veri filtreleme

### Bağlam Tutarlılığını Deneyin

Bağlamınızın yapısı ve akışı, modelin kavrayışını etkileyebilir:
- İlgili bilgileri bir arada gruplama
- Tutarlı biçimlendirme ve düzen kullanma
- Uygun olduğunda mantıksal veya kronolojik sıralamayı koruma
- Çelişkili bilgilerden kaçınma

### Çok Etmenli Mimarilerin Ödünleşimlerini Tartın

Çok etmenli mimariler pek çok yapay zekâ çerçevesinde popüler olsa da bağlam yönetimi açısından önemli zorluklar doğururlar:
- Bağlamın parçalanması, etmenler arasında tutarsız kararlara yol açabilir
- Paralel işleme, uzlaştırılması zor çelişkiler doğurabilir
- Etmenler arasındaki iletişim yükü, performans kazanımlarını ortadan kaldırabilir
- Tutarlılığı korumak için karmaşık durum yönetimi gerekir

Çoğu durumda, kapsamlı bağlam yönetimine sahip tek etmenli bir yaklaşım, parçalanmış bağlam kullanan birden çok uzmanlaşmış etmenden daha güvenilir sonuçlar verebilir.

### Değerlendirme Yöntemleri Geliştirin

Bağlam mühendisliğini zaman içinde iyileştirmek için başarıyı nasıl ölçeceğinizi göz önünde bulundurun:
- A/farklı bağlam yapılarını B testiyle karşılaştırma
- Belirteç kullanımını ve yanıt sürelerini izleme
- Kullanıcı memnuniyetini ve görev tamamlama oranlarını takip etme
- Bağlam stratejilerinin ne zaman ve neden başarısız olduğunu analiz etme

Bu hususlar, bağlam mühendisliği alanında etkin biçimde araştırılan konuları temsil eder. Alan olgunlaştıkça daha kesin örüntüler ve uygulamalar büyük olasılıkla ortaya çıkacaktır.

## Bağlam Etkinliğini Ölçme: Gelişmekte Olan Bir Çerçeve

Bağlam mühendisliği bir kavram olarak ortaya çıktıkça, uygulayıcılar etkinliğini nasıl ölçebileceğimizi araştırmaya başlıyor. Henüz yerleşik bir çerçeve yok; ancak gelecekteki çalışmalara yön vermeye yardımcı olabilecek çeşitli ölçütler değerlendiriliyor.

### Olası Ölçüm Boyutları


#### 1. Girdi Verimliliğine İlişkin Hususlar

- **Bağlam-Yanıt Oranı**: Yanıtın boyutuna kıyasla ne kadar bağlam gerekiyor?
- **Token Kullanımı**: Sağlanan bağlam tokenlarının yüzde kaçı yanıtı etkilemede rol oynuyor?
- **Bağlamın Azaltılması**: Ham bilgiyi ne kadar etkili bir şekilde sıkıştırabiliriz?

#### 2. Performansla İlgili Hususlar

- **Gecikmeye Etkisi**: Bağlam yönetimi yanıt süresini nasıl etkiler?
- **Token Verimliliği**: Token kullanımını etkili bir şekilde optimize ediyor muyuz?
- **Bilgi Getirme Hassasiyeti**: Getirilen bilgiler ne kadar alakalı?
- **Kaynak Kullanımı**: Hangi hesaplama kaynakları gerekiyor?

#### 3. Kaliteyle İlgili Hususlar

- **Yanıtın Alakası**: Yanıt, sorguyu ne kadar iyi karşılıyor?
- **Olgusal Doğruluk**: Bağlam yönetimi olgusal doğruluğu artırıyor mu?
- **Tutarlılık**: Benzer sorgulara verilen yanıtlar tutarlı mı?
- **Halüsinasyon Oranı**: Daha iyi bağlam, model halüsinasyonlarını azaltıyor mu?

#### 4. Kullanıcı Deneyimiyle İlgili Hususlar

- **Takip Sorusu Oranı**: Kullanıcıların ne sıklıkla açıklama istemesi gerekiyor?
- **Görevin Tamamlanması**: Kullanıcılar hedeflerine başarıyla ulaşıyor mu?
- **Memnuniyet Göstergeleri**: Kullanıcılar deneyimlerini nasıl değerlendiriyor?

### Ölçüme Yönelik Keşifsel Yaklaşımlar

MCP uygulamalarında bağlam mühendisliğini denerken şu keşifsel yaklaşımları göz önünde bulundurun:

1. **Temel Karşılaştırmalar**: Daha gelişmiş yöntemleri denemeden önce basit bağlam yaklaşımlarıyla bir temel değer belirleyin

2. **Aşamalı Değişiklikler**: Etkilerini yalıtmak için bağlam yönetiminin her seferinde tek bir yönünü değiştirin

3. **Kullanıcı Odaklı Değerlendirme**: Nicel ölçümleri nitel kullanıcı geri bildirimleriyle birleştirin

4. **Hata Analizi**: Olası iyileştirmeleri anlamak için bağlam stratejilerinin başarısız olduğu durumları inceleyin

5. **Çok Boyutlu Değerlendirme**: Verimlilik, kalite ve kullanıcı deneyimi arasındaki ödünleşimleri göz önünde bulundurun

Ölçüme yönelik bu deneysel ve çok yönlü yaklaşım, bağlam mühendisliğinin henüz gelişmekte olan niteliğiyle uyumludur.

## Son Düşünceler

Bağlam mühendisliği, etkili MCP uygulamalarının merkezinde yer alabileceği düşünülen, keşfedilmeye açık yeni bir alandır. Bilgilerin sisteminizde nasıl aktığını dikkatle değerlendirerek kullanıcılara daha verimli, doğru ve değerli yapay zekâ deneyimleri sunabilirsiniz.

Bu modülde özetlenen teknikler ve yaklaşımlar, yerleşik uygulamaları değil, bu alandaki ilk düşünceleri yansıtmaktadır. Yapay zekâ yetenekleri geliştikçe ve anlayışımız derinleştikçe bağlam mühendisliği daha belirgin bir disipline dönüşebilir. Şimdilik dikkatli ölçümle birleştirilen deneyler en verimli yaklaşım gibi görünmektedir.

## Olası Gelecek Yönelimleri

Bağlam mühendisliği alanı henüz ilk aşamalarında olsa da umut vadeden birkaç yönelim ortaya çıkıyor:

- Bağlam mühendisliği ilkeleri model performansını, verimliliğini, kullanıcı deneyimini ve güvenilirliğini önemli ölçüde etkileyebilir
- Kapsamlı bağlam yönetimine sahip tek iş parçacıklı yaklaşımlar, birçok kullanım senaryosunda çoklu ajan mimarilerinden daha iyi performans gösterebilir
- Özelleştirilmiş bağlam sıkıştırma modelleri, yapay zekâ işlem hatlarının standart bileşenleri hâline gelebilir
- Bağlamın eksiksizliği ile token sınırları arasındaki gerilim, muhtemelen bağlam işleme alanındaki yenilikleri teşvik edecektir
- Modeller insan benzeri iletişimi verimli bir şekilde kurma konusunda daha yetkin hâle geldikçe gerçek çoklu ajan işbirliği daha uygulanabilir olabilir
- MCP uygulamaları, mevcut deneylerden ortaya çıkan bağlam yönetimi örüntülerini standartlaştıracak şekilde gelişebilir

Aşağıdaki diyagram bir döngüyü gösteriyor: keşif, ortaya çıkan
örüntülere; doğrulama, yerleşik uygulamalara; uygulama, yeni zorluklara yol açar
ve yenilik, yeniden keşfe döner.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Kaynaklar

### Resmî MCP Kaynakları
- [Model Context Protocol Web Sitesi](https://modelcontextprotocol.io/)
- [Model Context Protocol Spesifikasyonu](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP Belgeleri](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - MCP sunucuları için görsel test aracı

### Bağlam Mühendisliği Üzerine Makaleler
- [Çoklu Ajanlar Oluşturmayın: Bağlam Mühendisliğinin İlkeleri](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan'ın bağlam mühendisliği ilkelerine ilişkin görüşleri
- [Ajan Oluşturmaya Yönelik Pratik Bir Kılavuz](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI'ın etkili ajan tasarımına ilişkin kılavuzu
- [Etkili Ajanlar Oluşturma](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic'in ajan geliştirme yaklaşımı

### İlgili Araştırmalar
- [Büyük Dil Modelleri için Dinamik Bilgi Getirme Artırımı](https://arxiv.org/abs/2310.01487) - Dinamik bilgi getirme yaklaşımlarına ilişkin araştırma
- [Ortadaki Bilgide Kaybolmak: Dil Modelleri Uzun Bağlamları Nasıl Kullanıyor?](https://arxiv.org/abs/2307.03172) - Bağlam işleme örüntüleri üzerine önemli bir araştırma
- [CLIP Gizil Değerleriyle Hiyerarşik Metin Koşullu Görüntü Üretimi](https://arxiv.org/abs/2204.06125) - Bağlam yapılandırmasına ilişkin içgörüler içeren DALL-E 2 makalesi
- [Büyük Dil Modeli Mimarilerinde Bağlamın Rolünü İncelemek](https://aclanthology.org/2023.findings-emnlp.124/) - Bağlam işleme üzerine güncel araştırmalar
- [Çoklu Ajan İşbirliği: Bir İnceleme](https://arxiv.org/abs/2304.03442) - Çoklu ajan sistemleri ve bunların zorlukları üzerine araştırma

### Ek Kaynaklar
- [Konuşma geçmişini ve bağlam pencerelerini yönetin](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dinamik topluluk seçimi](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel Belgeleri](https://github.com/microsoft/semantic-kernel)
- [Visual Studio Code için Microsoft Foundry Araç Seti](https://github.com/microsoft/foundry-dev-tools)

## Sırada ne var 

**Önceki:** [Foundry ajan entegrasyonu](../mcp-foundry-agent-integration/README.md) ·
**Sonraki:** [MCP özel aktarımı](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->