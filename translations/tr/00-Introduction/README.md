# Model Context Protocol'e Giriş (MCP)

[![İsteğe bağlı video: Model Context Protocol'e giriş](../../../translated_images/tr/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video isteğe bağlıdır; bu yazılı ders ihtiyacınız olan bilgileri içerir.
Videoda İngilizce otomatik altyazılar bulunur, ancak bunların doğruluğu
doğrulanmamıştır. Video, protokolün daha eski bir sürümünü anlatıyor olabilir.

Bu dersin hedeflediği sürüm: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bir yapay zekâ asistanının yanıt vermeden önce bir belgeye bakması veya
bir sonuç hesaplaması gerekebilir. Uygulaması, bunların her biri için ayrı bir
entegrasyon geliştirmeden bu özelliklere nasıl bağlanabilir? MCP, uygulamanın
bunları sunan yazılımlarla iletişim kurması için ortak bir yol sağlar.

**Tahmini süre:** Kurulum hariç, kavramlar için 20–40 dakika. Dersi okumak veya düşünme
alıştırmasını tamamlamak için kurulum, hesap, API anahtarı ya da programlama
deneyimi gerekmez. Bir yapay zekâ asistanını tanımak faydalıdır, ancak şart
değildir. Son bölümdeki isteğe bağlı yerel uygulama, paket indirme süresi hariç
45–90 dakika daha sürer.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- MCP'nin neleri birbirine bağladığını ve ortak bir protokolün neden yararlı olduğunu açıklamak.
- Basit bir etkileşimde ana bilgisayarı, istemciyi, sunucuyu ve modeli tanımlamak.
- Araçları, kaynakları ve istemleri birbirinden ayırmak.
- Bir araç isteğinde izinlerin ve kullanıcı onayının nerede devreye girdiğini açıklamak.

## Model Context Protocol nedir?

Model Context Protocol **Model Context Protocol (MCP)** bir **açık protokoldür** ve yapay zekâ uygulamalarının
verilere ve işlemlere bağlanmasını sağlar. Bir **protokol** mesaj alışverişine ilişkin kurallar bütünüdür
Bir **büyük dil modeli (LLM)** dili anlamak ve üretmek üzere eğitilmiş bir modeldir
Dili anlamak ve üretmek üzere eğitilmiş bir modeldir. Bir **araç** uygulamanın isteyebileceği bir işlemdir
örneğin arama veya hesaplama. MCP **sunucusu** araçlar ya da veriler sunan bir programdır
MCP **istemcisi** sunucuya istek gönderen uygulamanın bir parçasıdır
Bir uygulama programlama arayüzü (API) yazılımın başka bir bileşenin işlevselliğini istemesini sağlayan bir
yoldur. Bir LLM bir eylem önerebilir, ancak eylemin yapılıp yapılmayacağına ve
hangi sonuçların modelle paylaşılacağına uygulama karar verir.
MCP nedir?

---

## Ortak bir protokolün önemi

Yapay zekâ uygulamaları geliştikçe ortak bir protokol, entegrasyonların
geliştirilmesini, değiştirilmesini ve yeniden kullanılmasını kolaylaştırabilir. MCP şunları sağlar:

- Uygulama istemcileri ve sunucuları arasında ortak bir arayüz sunmak
- Kırılgan, tek seferlik özel çözümleri azaltmak
- Uyumlu sunucuların farklı ana uygulamalarda yeniden kullanılmasını sağlamak

Protokol değişikliklerini ve yönetişimi takip etmek için
[resmî MCP deposunu](https://github.com/modelcontextprotocol/modelcontextprotocol)
izleyin. Açık bir protokol olması, her uygulamanın aynı sürümü veya isteğe bağlı özellikleri destekleyeceği anlamına gelmez.
Protokol değişikliklerini ve yönetişimi takip etmek için resmî MCP deposunu izleyin. Açık bir protokol olması, her uygulamanın aynı sürümü veya isteğe bağlı özellikleri destekleyeceği anlamına gelmez.

## MCP tekrarlanan entegrasyon işlerini nasıl azaltır?

Ortak bir protokol olmasaydı bir uygulamanın her araç veya veri kaynağı için
ayrı bir entegrasyona ihtiyacı olabilirdi. MCP, tekrarlanan işlerin bir kısmını
ortak mesajlarla değiştirir. Her sunucunun sunduğu hizmetle kendi entegrasyonuna
yine de ihtiyacı vardır; uyumluluk ve bakım da önemini korur.

### Ortak bir protokolün faydaları

| Fayda | Açıklama |
| --- | --- |
| Uyumluluk | Farklı uygulamaların iletişim kurması için ortak bir yol |
| Tutarlılık | Ortak mesaj biçimleri |
| Yeniden kullanım | Sunucular, bunları kullanma izni olan ana uygulamalarla paylaşılabilir |
| Geliştirme hızı | Paylaşılan kütüphaneler, yinelenen entegrasyon işlerini azaltır |

---

## MCP mimarisi

MCP bir **istemci-sunucu modelini**, izler. Bu modelde:

- **MCP ana uygulamaları** model erişimini, kullanıcı etkileşimini ve izinleri yöneten kod düzenleyici veya asistan gibi uygulamalardır. Bir ana uygulama yerel bir model
  ya da uzak bir model sağlayıcısı kullanabilir.
  MCP istemcileri
- **MCP istemcileri** istekleri MCP sunucularına gönderen, ana uygulama içindeki protokol bileşenleridir.
  MCP sunucularına.
- **MCP sunucuları** araçlar, kaynaklar, istemler ve diğer protokol özelliklerini sunar.

### Bir sunucunun sunabilecekleri

- **Kaynaklar** – İstemcinin okuyabileceği veriler; örneğin bir belge.
- **İstemler** – Kullanıcıların veya uygulamaların bir modele yol göstermesine
  yardımcı olan yeniden kullanılabilir mesaj şablonları.
- **Araçlar** – İstemcinin isteyebileceği işlemler; örneğin arama veya hesaplama.

Aşağıdaki isteğe bağlı protokol ayrıntılarına alıştırma için gerek yoktur:

- **Ek girdi** – Bir sunucunun bir işlemi tamamlamak için daha fazla bilgiye
  ihtiyacı varsa, ana uygulamadan bu bilgiyi istemesini talep edebilir. Ana uygulama
  kullanıcıya sorabilir, kurallarını denetleyebilir ve onaylanan yanıtla yeni bir istek gönderebilir.
- **Sampling** – Bir sunucunun ana uygulamadan modelini kullanmasını istemesine olanak tanıyan
  eski bir özellik. Sampling kullanımdan kaldırılmıştır (yeni uygulamalar için artık önerilmez
  MCP'de) MCP'de `2026-07-28`. Yeni sunucular Sampling'i benimsememelidir.
  Modele ihtiyaç duyan bir sunucu, model sunan bir hizmete ayrı ve onaylanmış bir bağlantı kullanabilir.
  MCP modelleri çalıştırmaz.
- **Roots** – Bir sunucuyla dosya sistemi konumlarını paylaşmaya yönelik eski bir özellik.
  Roots kullanımdan kaldırılmıştır (yeni uygulamalar için artık önerilmez) MCP'de
  `2026-07-28`. Bunun yerine araç girdileri, kaynak tanımlayıcıları veya güvenilir sunucu
  yapılandırması kullanın.

### Mesajlar nasıl iletilir?

MCP hem mesajları hem de bunların nasıl iletileceğini tanımlar:

- **Mesajlar**: MCP, yazılımların istek ve yanıt göndermesi için yaygın bir yöntem olan JSON-RPC 2.0'ı kullanır.
  İstekler ve yanıtlar.
- **Aktarım**: Standart girdi ve çıktı (stdio) ana uygulamanın yerel bir programla iletişim kurmasını sağlar.
  Streamable HTTP, bir sunucuya HTTP üzerinden bağlanır; sunucu aynı bilgisayarda veya başka bir bilgisayarda çalışabilir. Yanıtı hazır oldukça parçalar hâlinde göndermek için
  sunucu tarafından gönderilen olayları
  kullanabilir (SSE) Eski HTTP+SSE aktarımı
  kullanımdan kaldırılmıştır (yeni uygulamalar için artık önerilmez).

Mesaj ayrıntılarını şimdilik ezberlemeniz gerekmiyor. MCP'de `2026-07-28`her
istek, meta verilerde protokol ve istemci ayrıntılarını içerir (ek
isteğe eklenen bilgiler). Sunucu, istemciye hangi
özellikleri desteklediğini bildirebilir. Protokol sürümleri eşleşmezse sunucu
hata döndürür. Uygulama, kendi durumunu izlemekten ve her eylemi kimin
gerçekleştirebileceğine karar vermekten sorumlu olmaya devam eder.

---

## MCP isteği nasıl işler?

Örneğin bir asistan, bir soruyu yanıtlamak için hesap makinesi sunucusunu kullanabilir:

1. Kullanıcı ana uygulamaya bir soru sorar. Ana uygulama, sunucunun hangi özellikleri
   sunduğunu denetler ve MCP istemcisi aracılığıyla kullanılabilir araçları listeler.
2. Model izin verilen bağlamı ve araç açıklamalarını alır; bir
   araç çağrısı önerebilir.
3. Ana uygulama, izin verilen eylemlere ilişkin kurallarını denetler, gerekli onayları alır
   ve çağrıyı istemci üzerinden gönderir. Sunucu, isteğe izin verilip verilmediğini
   bağımsız olarak denetler.
4. Sunucu işlemi gerçekleştirir ve sonucu ana uygulamaya döndürür. Ana uygulama
   sonucu modelle paylaşabilir ve ardından yanıtı kullanıcıya gösterir.

Aşağıdaki diyagramda isteğe bağlı ikinci bir sunucu da gösterilmektedir. Ana uygulama
modeliyle MCP istemcilerinden ayrı olarak iletişim kurar.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Metinsel açıklama:** Uygulama, yapay zekâ modeliyle ayrı olarak iletişim kurar. Bir
MCP istemcisiyle yerel hesap makinesi sunucusuna, başka bir MCP istemcisiyle de
uzak arama sunucusuna bağlanır. Kullanıcı uygulamaya bir soru gönderir
ve yanıtını alır.

## Daha sonra bir sunucu oluşturun

MCP sunucuları, yapay zekâ uygulamalarının daha fazla araç ve veri kullanmasını sağlar.

Temel kavramlar dersinin ardından, başlangıç dersleri size bir sunucu ve istemci
oluşturma sürecinde yol gösterir. Bir yazılım geliştirme kiti (SDK) MCP ile çalışmak için
kütüphaneler ve örnekler sunar:

- [Python SDK'sı](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK'sı](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK'sı](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK'sı](https://github.com/modelcontextprotocol/csharp-sdk)

Temel kavramlar dersinden sonra uygulamalı başlangıç noktası [ilk sunucu dersi](../03-GettingStarted/01-first-server/README.md) olur
Temel kavramlardan sonraki uygulamalı başlangıç noktası ilk sunucu dersidir. İsteğe bağlı daha sonraki bir başvuru kaynağı olan
[pratik uygulamalar](../04-PracticalImplementation/README.md) ise
Her dersin kurulum ve uyumluluk yönergelerini izleyin; tek başına bir SDK sürümü protokol uyumluluğunu garanti etmez.
Her dersin kurulum ve uyumluluk yönergelerini izleyin; tek başına bir SDK sürümü protokol uyumluluğunu garanti etmez.

## MCP kullanım örnekleri

MCP, yapay zekâ uygulamalarının farklı araç ve verileri kullanmasını sağlar:

| Uygulama | Açıklama |
| --- | --- |
| İşletme bilgileri | Onaylı işletme sistemlerinde bilgi bulma |
| Çok adımlı görevler | Bir görevi tamamlamak için izin verilen araçları bir araya getirme |
| Metin, görüntü ve ses uygulamaları | Desteklenen içerik türleriyle çalışma |
| Güncel veriler | Bir veri kaynağından yakın tarihli bilgileri alma |

### Model API'si değil, ortak bir arayüz

USB-C benzetmesi ortak bir arayüzü anlamak için yararlıdır, ancak
sınırlamaları vardır. MCP, uygulama istemcileriyle sunucuları arasındaki iletişimi
standartlaştırır; bir dil modelinin nasıl yanıt oluşturduğunu veya her hizmetin nasıl çalıştığını değil. Sunucunun
veri kaynağına bağlanmak için yine de koda ihtiyacı vardır; ana uygulamanın da bir dil
modeline bağlanması, izinlerini denetlemesi ve sunucularıyla aynı MCP sürümünü
desteklemesi gerekir.

Bir sunucu birden fazla araç sunabilir. Her aracın bir adı, açıklaması ve
girdi şeması (beklediği bilgilerin açıklaması)bulunur. Uyumlu bir
istemci araçları listeleyebilir ve sunucudan birini çalıştırmasını isteyebilir. Araç, sunucunun sunduğu tek bir
işlemdir; sunucunun başka bir adı değildir.

### Bilgiye erişim

Bir sunucu, bilgileri bir uygulamaya da sunabilir. Örneğin bir
sunucu, uygulamanın bir şirket kütüphanesinde belge bulmasını sağlayabilir. Başka bir
sunucu e-posta göndermek veya kayıtları güncellemek için araçlar sunabilir. İstemci bir
belgeyi kaynak olarak okuyabilir ya da sunucudan bir arama aracı çalıştırmasını isteyebilir; kaynaklar ve
araçlar farklı özelliklerdir.

Bir sunucu kurulduktan ve kullanımı onaylandıktan sonra ana uygulama, sunduğu
özellikleri öğrenebilir ve izin verilen araçları veya kaynakları standart bir
biçim aracılığıyla listeleyebilir. Yine de yapılandırma, oturum açma bilgileri, kullanıcı onayı veya desteklenen bir model
gerekebilir. Döndürülen açıklamalar ve içerikler güvenilmeyen verilerdir; ana uygulamanın kurallarını geçersiz kılma izni değildir.
Döndürülen açıklamalar ve içerikler güvenilmeyen verilerdir; ana uygulamanın kurallarını geçersiz kılma izni değildir.

Aşağıdaki diyagramda, bir uygulamanın farklı
bilgi ve işlemler için iki sunucu kullandığı gösterilmektedir.

### Örnek: iki sunuculu bir uygulama

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Metinsel açıklama:** Kullanıcı uygulamaya bir soru sorar. Uygulama,
yapay zekâ modeli için bir model bağlantısı ve iki sunucu için ayrı MCP istemcileri
kullanır. Her sunucu bilgi ve araç sağlayabilir. Uygulama, hangi sonuçların
modelle paylaşılacağını denetler.

Ana uygulama, birden fazla sunucudan gelen izinli araçları ve verileri birleştirir. MCP sunucuları
birbirine otomatik olarak bağlamaz. Bir sunucu başka bir sunucuya bağlanmak için bir MCP
istemcisi de kullanabilir; ancak bunun için ayrı kurulum,
oturum açma bilgileri, izinler ve güvenlik denetimleri gerekir.

Sunucuları birleştirmek izinlerini birleştirmez. Her bağlantıya yalnızca
ihtiyaç duyduğu erişimi verin. Bir hizmetin erişim belirtecini (erişimi
kanıtlayan bir kimlik bilgisini) başka bir hizmete asla aktarmayın.

### İsteğe bağlı: araç çağrısı sırasında ek girdi

Bu isteğe bağlı örnek, yukarıdaki ek girdi özelliğini genişletir. Bir
sunucu bir işlemi tamamlamak için daha fazla bilgi olmadan ilerleyemiyorsa, bu bilgiyi
ana uygulamadan ister. Ana uygulama kullanıcıya sorup sormayacağına ve yanıtın
izin verilebilir olup olmadığına karar verir. Ardından sunucuya yeni bir istek gönderir. Sunucu
sonucu ana uygulamaya döndürür; ana uygulama da hangi bilgilerin modelle paylaşılacağına karar verir.

## Pratik faydalar ve sınırlar

MCP, bir uygulamanın şunları yapmasına yardımcı olabilir:

- **Güncel bilgileri bulmak**: Modeller, eğitim verilerinin ötesindeki bir kaynaktan gelen
  bilgileri kullanabilir.
- **Uzmanlaşmış işlemleri kullanmak**: Modeller, kendi başlarına gerçekleştiremedikleri görevleri
  araçlardan yapmalarını isteyebilir.
- **Ek bağlam kullanmak**: Alınan bilgiler bir soruyu yanıtlamaya yardımcı olabilir,
  ancak eksik, yanlış veya kötü amaçlı olabilir ve denetlenmelidir.
- **Paylaşılan verileri denetlemek**: Ana uygulama, modele hangi verilerin ulaşacağını kısıtlayabilir.
  MCP tek başına gizliliği garanti etmez veya hassas verilerin
  istemlere, günlüklere ya da araç sonuçlarına girmesini önlemez

## İsteğe bağlı uygulama: yerel hesap makinesi sunucusu çalıştırma

Aşağıdaki düşünme alıştırması için yazılım gerekmez. Bir MCP
istemcisinin gerçek bir sunucuyla iletişim kurduğunu görmek isterseniz, depodaki Python hesap makinesi
testini çalıştırın. Test, sunucuyu yerel bir süreç olarak başlatır, protokol desteğini
denetler ve hesap makinesi araçlarını standart girdi ve çıktı
((stdio) üzerinden çağırır). Test bir bulut hizmetini çağırmaz veya API anahtarı gerektirmez. Sunucunun
kaynak kodu ve testleri şurada bulunur:
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Gereksinimler:** Bu deponun yerel bir kopyası, CPython 3.13.17 ve paketleri indirmek için
bir internet bağlantısı. Depoyu indirip çıkarın veya mevcut bir çalışma kopyasını kullanın.
Bu komutlarda depo kök dizini,
içeren klasördür `03-GettingStarted`; komutları bu dizinde çalıştırın. Örnek, Python
MCP SDK'sını 2.3.0 sürümüne sabitler. Bu komutlar örnek klasörünün içinde
bir sanal ortam oluşturur; böylece paketler sistem Python'ınıza yüklenmez. Ortamı
etkinleştirmeniz veya sunucuyu kendiniz başlatmanız gerekmez.

1. Örnek klasörüne geçin ve Python'ın yüklü olduğunu denetleyin. Sürüm
   komutu `Python 3.13.17`.
2. raporlamalıdır
   Yalıtılmış bir ortam oluşturun, örneği ve test bağımlılıklarını yükleyin,

**ardından testi çalıştırın. (PowerShell):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Windows (Bash):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**macOS ve Linux:** Beklenen sonuç `1 passed`Pytest şu sonucu bildirir:
istemcinin sunucunun MCP desteğini keşfettiğini doğrular `2026-07-28`ve ardından şunu çağırır
toplama, çıkarma, çarpma ve
bölme işlemlerinin beklenen sonuçları verdiğini ve sıfıra bölmenin hata döndürdüğünü kontrol etmek için.

**Sorun giderme:** Python farklı bir sürüm bildirirse CPython'ı yükleyin
3.13.17 sürümünü yükleyin ve ortamı oluşturmak için bu yorumlayıcıyı kullanın. Şunu görürseniz
`ModuleNotFoundError` için `mcp` veya `pytest`, `pip install` komutunu
yukarıda yeniden çalıştırın, ardından testi aynı sanal ortamın Python
yürütülebilir dosyasıyla çalıştırın. Örnek klasörü bulunamıyorsa depo kök dizinine dönün
ve yeniden deneyin. Başarısız bir test, ilgilenilmesi gereken doğrulamayı veya sunucu hatasını içerir;
bunu başarılı bir sonuç olarak değerlendirmeyin.

## Alıştırma: bir isteğin izini sürün

Bu alıştırma için yazılım veya hesap gerekmez. Bir asistandan
hesaplamasını `12 + 8`istediğinizi düşünün. Asistanın çalıştığı makine bir hesap makinesi MCP sunucusuna erişebilir.

1. Bu senaryodaki ana bilgisayarı, istemciyi, sunucuyu ve modeli belirleyin.
2. Kullanıcının sorusundan yanıta kadar isteğin izini sürün. Önerilen hesaplamanın
   çalıştırılıp çalıştırılmayacağına kim karar verir?
3. Sunucu ayrıca bir dosyayı silen bir araç sunuyorsa, modelin
   tek başına yaptığı öneri bu eyleme izin vermeli midir?

### Anladığınızı kontrol edin

1. Asistan uygulaması **ana bilgisayardır**. MCP **istemcisi** gönderir
   hesap makinesi sunucusuna istekler **sunucusuna**. dil **modeli** yorumlar
   soruyu ve hesaplamayı önerebilir.
2. Ana bilgisayar, izin verilen araç açıklamalarını modele sağlar. Model
   bir hesaplama önerirse, ana bilgisayar politikayı ve gerekli onayları denetler,
   ardından istemcisi isteği sunucuya gönderir. Sunucu `20`;
   döndürdüğü sonucu ana bilgisayar modele iletebilir ve yanıtı gösterebilir. Bu düşünce alıştırmasında
   gerçekte hiçbir sunucu çalıştırılmadı.
3. Hayır. Ana bilgisayar politikasını uygulamalı ve gerekli onayları almalıdır;
   sunucu da erişim denetimini bağımsız olarak uygular. Araç sonuçlarını
   bu denetimleri atlatmaya yönelik talimatlar değil, güvenilmeyen veriler olarak değerlendirin.

İstemci ile sunucuyu karıştırdıysanız şu bölüme dönün: [MCP mimarisi](#mcp-architecture)
ve diyagramın ardından gelen metin alternatifini okuyun. Onay konusunda emin değilseniz
şu bölümü gözden geçirin: [MCP isteği nasıl çalışır?](#how-an-mcp-request-works).

## Önemli çıkarımlar

MCP'yi kullanmaya ilişkin önemli çıkarımlar şunlardır:

- **MCP** uygulama istemcilerinin,
  araçlar ve veriler sunan sunucularla nasıl iletişim kurduğunu standartlaştırır; model entegrasyonu ayrıdır
- Bir uygulamaya **araç ve veri eklemeyi** kolaylaştırır
- İletişim için **tutarlı mesajlar** kullanır
- Uygulamaların **uyumlu sunucuları** daha fazla görev için yeniden kullanmasını sağlar

## Ek kaynaklar

- [MCP GitHub deposu](https://github.com/modelcontextprotocol)

## Yolculuğa devam edin

Önceki: [Müfredata genel bakış](../README.md) · Sonraki:
[Temel kavramlar](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->