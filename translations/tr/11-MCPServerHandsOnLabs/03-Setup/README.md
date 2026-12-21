# Ortamı hazırlama

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython sürümünü kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector'ı **2.18.0**.
Bu [çözüm kurulumu](../solution/README.md) yetkili çalışma kılavuzudur.
İndirmeler ve bulut kaynaklarının sağlanması hariç laboratuvar için 45–90 dakika ayırın.
Önce [güvenliği](../02-Security/README.md) okuyun ve Python, Git ile bir
düzenleyici hazırlayın. Çevrimdışı alıştırma için veritabanı ve Azure isteğe bağlıdır.

## Öğrenme hedefleri

- Geliştirme araçlarını yükleyip yapılandırmak.
- İsteğe bağlı sağlayıcı alıştırmaları için gereken Azure kaynaklarını sağlamak.
- PostgreSQL'i ve isteğe bağlı kapsayıcıları kurmak.
- MCP'yi kullanmadan önce bağlantıyı doğrulamak.
- Yapılandırma ve bağımlılık hatalarını gidermek.
- Dosya yapısını ve geliştirme iş akışını anlamak.

## Çevrimdışı başlayın

Desteklenen CPython sürümünü şuradan yükleyin:
[Python indirmeleri](https://www.python.org/downloads/release/python-31317/).
Git ve bir düzenleyici kullanın. PowerShell'de depo kök dizininden:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Yorumlayıcının şu sürümü bildirdiğini doğrulayın: `3.13.17`. Çevrimdışı test paketi, gerçek MCP SDK'sıyla birlikte yalnızca test amaçlı
harici bağımlılıkları kullanır. Veritabanı/bulut
kimlik bilgilerine gerek yoktur. Canlı RLS testinin açıkça atlanması, ilgili değer olmadan beklenen bir durumdur:
`TEST_DATABASE_URL`; bu, RLS'nin çalıştığını kanıtlamaz.

macOS'ta/ve Linux'ta aynı komutları kullanın; `.venv/bin/python` şunun yerine
Windows yürütülebilir dosya yolunu ve kabuğunuzun dizin/ortam değişkeni söz dizimini kullanın.
Bir paket indirme sorununu çözmek için sertifika doğrulamasını devre dışı bırakmayın.

## Gerçek bir veritabanı yapılandırın

Şunları içeren **yalnızca bu amaç için ayrılmış, geçici** bir PostgreSQL veritabanı kullanın: pgvector yüklü olmalıdır.
PostgreSQL ve pgvector sürümlerinin kullanılabilirliği sağlayıcıya ve
kuruluma göre değişir. Şemayı oluşturmak, başlangıç verilerini yüklemek ve
[veritabanı laboratuvarını](../04-Database/README.md) kısıtlı bir oturum açma hesabı oluşturmak için kullanın.
Taşıma Katmanı Güvenliği (TLS) uygulama ile veritabanı hizmeti arasındaki ağ
trafiğini korur.

Kendi yapılandırma referansınız için `.env.example` dosyasını `.env` dosyasına kopyalayın. Python bu dosyayı
otomatik olarak yüklemez. Değerleri kabuk veya
barındırıcınızın ortam değişkenleri/gizli bilgi mekanizması üzerinden sağlayın. `.env` dosyası Git tarafından yok sayılır ve
kapsayıcı derleme bağlamına eklenmez. Ortam değişkeni, bir sürece sağlanan adlandırılmış bir değerdir; veri kaynağı adı
ise (DSN) veritabanını ve oturum açma hesabını tanımlayan bir bağlantı dizesidir.
veritabanını ve oturum açma hesabını tanımlar.

Kısıtlı çalışma zamanı oturum açma hesabının DSN'sini `DATABASE_URL` olarak ayarlayın ve
`ALLOWED_STORES=seattle` güvenilir süreç yapılandırmasında ayarlayın. Parolaları komut
geçmişine veya izlenen bir dosyaya koymayın. VS Code'da istem tabanlı
yapılandırmayı [09. laboratuvarda](../09-VS-Code/README.md).

## Microsoft Foundry'yi yalnızca gerektiğinde ekleyin

Satış/şeması/sağlık araçları bir gömme dağıtımı gerektirmez. Arama ve
veri alımı gerektirir. Kurumunuzun onaylı kaynak sağlama sürecini kullanarak:

1. İstenen Azure aboneliğini, bölgeyi, kaynak grubunu ve bütçeyi seçin.
1. Microsoft Foundry'de bir Azure OpenAI kaynağı sağlayın ve örneğin istediği 1536 boyutunu destekleyen bir
   gömme modeli dağıtın.
1. Çalışma zamanı/veri alımı kimliğine, örneğin
   `Cognitive Services OpenAI User`kapsamı bu kaynakla sınırlı olacak şekilde, gereken en düşük ayrıcalığı verin.
1. Değişkenini `AZURE_OPENAI_ENDPOINT` kaynak uç noktası olarak,
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` değişkenini ise **dağıtımınızın adı**.
1. olarak ayarlayın. Onaylı Azure CLI kimliğinizle yerel olarak oturum açın veya onaylı bir Azure ortamında yönetilen
   kimliği kullanın.

Kaynak uç noktası bir Foundry proje URL'si değildir. Bir örneğe bakarak model
dağıtımının adını, kullanılabilirliğini, belirteç sınırlarını veya maliyetini tahmin etmeyin.
Güncel [gömme kılavuzunu](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
izleyin. Bulut kaynaklarını sağlama ve ücretlendirilen çağrılar isteğe bağlı alıştırmalardır;
varsayılan test komutunun parçası değildir.

## İsteğe bağlı kapsayıcı iş akışı

Yerel bir stdio [paketleme alıştırması olarak sağlanan Dockerfile'ı](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kullanın. Çalıştırmadan önce
dağıtım kısıtlamalarını [okuyun.](../10-Deployment/README.md)
Çevrimdışı yol için Docker yüklemek, sanallaştırmayı etkinleştirmek veya bulut altyapısı dağıtmak
gerekli değildir.

## Sorunları katman katman giderin

| Belirti | Kontrol edilecekler |
| --- | --- |
| SDK içe aktarma hatası | Seçili yorumlayıcıyı ve o ortamda `mcp==2.3.0` bulunduğunu doğrulayın. |
| Ortam değişkeni eksik | Güvenilir `DATABASE_URL` ve `ALLOWED_STORES`değerlerini sağlayın; izinleri geniş varsayılanlar eklemeyin. |
| Veritabanı erişimi başarısız | Parolayı, TLS'yi, ağ rotasını, rol üyeliğini, şemayı ve pgvector kurulumunu birbirinden bağımsız olarak doğrulayın. |
| Rapor boş | Sentetik başlangıç verilerini, tarihleri ve yetkili mağazayı doğrulayın. RLS'yi devre dışı bırakmayın. |
| Sağlayıcı 401 hatası/403 | Sağlayıcı belirtecinin hedef kitlesini ve kimliğin kaynak kapsamlı rolünü ayrı ayrı kontrol edin. |
| Sağlayıcı 404 hatası | Kaynak uç noktasını ve gerçek dağıtım adını kontrol edin. |
| Vektör boyutu hatası | Şema, veri alımı, sorgu vektörleri ve dağıtım yapılandırmasının eşleştiğinden emin olun. Modeli değiştirdikten sonra verileri yeniden alın. |
| Ana makine eski bir protokol kullanıyor | Ana makineyi güncelleyin veya resmi istemciyi kullanın; bu örneği yeniden el sıkışma yöntemine döndürmeyin. |

## Alıştırma

Çevrimdışı yolu yeni bir sanal ortamda çalıştırın. Yorumlayıcıyı,
SDK sürümünü, komut sonucunu ve açıkça atlanan testleri kaydedin. Ardından
harici hizmetleri sağlayıp sağlamamaya karar verin; bu sonuçları çevrimdışı kanıtlardan ayrı tutun.

Sonucunuzu kontrol edin: pytest hatasız tamamlanmalıdır. Şu değer olmadan
`TEST_DATABASE_URL`canlı veritabanı testi atlanır; bu atlama,
PostgreSQL yalıtımının çalıştığının kanıtı değildir.

## Öğrendikleriniz

Yararlı bir kurulum, bulut dağıtımıyla değil, tekrarlanabilir bir yerel denetimle başlar.
[Önceki: güvenlik](../02-Security/README.md) |
[Sonraki: veritabanı tasarımı](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->