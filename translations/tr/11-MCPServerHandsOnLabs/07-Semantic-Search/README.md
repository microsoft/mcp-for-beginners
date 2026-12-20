# Semantik arama entegrasyonu

Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector **2.18.0**.
Şu [sağlayıcı ve depo bağdaştırıcıları](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ile
[veri alım komutu](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) bu aşamanın çalıştırılabilir kaynaklarıdır.
Kurulum ve bulut kaynaklarının sağlanması hariç 45–90 dakika ayırın. Tamamlayın
[araç geliştirme](../06-Tools/README.md). Canlı veri alımı ve arama için
lab 04'teki veritabanı ve lab 03'teki isteğe bağlı sağlayıcı yapılandırması gerekir;
bağdaştırıcı testleri bu hizmetlerden hiçbirini gerektirmez.

## Öğrenme hedefleri

- Microsoft Foundry'de Azure OpenAI gömmelerini entegre edin.
- pgvector kosinüs benzerliğini kullanın.
- Doğal dilde ürün araması oluşturun.
- Tam metin ve vektör sinyallerini birleştirin.
- Vektör sorgularını ölçün ve iyileştirin.
- Ürün benzerliğine dayalı öneriler oluşturun.

## Veri alımı ve erişimi uyumlu tutun

Gömme, belge tanımlayıcısı ya da bir
izin değil, sayısal bir gösterimdir. Vektörleri yalnızca uyumlu
model/dağıtım ayarları ve boyutlarıyla oluşturulmuşlarsa karşılaştırın. Bu örnek 1536 boyut ister
ve saklar `vector(1536)`. Bu isteği destekleyen bir dağıtım seçin;
kullanıcının seçtiği dağıtım adından uyumluluk sonucu çıkarmayın.

Uygulamanın sağlayıcı bağdaştırıcısı, kaynak uç noktasını ve
`/openai/v1/embeddings`kullanır. İstekteki `model` gerçek dağıtım adıdır.
Sağlayıcı için ayrı bir Entra erişim belirteci alır ve
bir MCP belirtecini iletmez. Bkz. [resmî gömme kılavuzu](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Rastgele vektörlere veya uydurma sıralamalara geri dönüş yoktur. HTTP hataları
görünür hatalardır; hatalı, sonlu olmayan, sıfır ya da yanlış uzunluktaki vektörler reddedilir.
Enjekte edilen sağlayıcı testi, giden isteği ve yanıt biçimini doğrular,
ancak gerçek bir dağıtımı ve kimliği denetlemek için uygun kimlik bilgileriyle
canlı bir çağrı gerekir.

## Ürün vektörleri oluşturun

Şunları tamamlayın: [veritabanı kurulumu](../04-Database/README.md) ve
[sağlayıcı yapılandırması](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Herhangi bir harici sağlayıcıya göndermeden önce açıklamaları gözden geçirin. Dahil edilen
kayıtlar sentetiktir; gerçek katalog/müşteri verileri için ek
veri yerleşimi ve gizlilik gereksinimleri olabilir.

Yalnızca `INGEST_DATABASE_URL` operatörün veri alım sürecine verin;
lab 04'ten devralınan ayrı ve kısıtlı oturum açma bilgilerini kullanın. Bu süreç `mcp_ingest` ürün açıklamalarını okuyabilir ve mağaza kapsamlı ilkeler uyarınca gömmeleri ekleyebilir;
satış veya müşteri verilerini değiştiremez. Bu, çalışma zamanı oturum açma bilgisinden ayrıdır. Veri alımı
bir MCP çağırıcısından rastgele metin almaz ve araç olarak sunulmaz.
Ayrıdır.

Şu dizinde `solution`komutunu çalıştırın:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Ayrıca şunları sağlayın: `DATABASE_URL` ve `ALLOWED_STORES` burada açıklanan şekilde
[çözüm kurulumu](../solution/README.md#run-against-real-dependencies), ayrıca lab 03'teki sağlayıcı ayarlarını. Veri alım programında başarı bildirimi yoktur:
normal biçimde çıkması işlemin tamamlandığı anlamına gelir; başarısız olursa hata yazdırılır. Sonrasında
veri alım DSN'sini terminalden temizleyin:
komutunu kullanın. `Remove-Item Env:INGEST_DATABASE_URL`.

Veri alımı her işlemi mağaza kapsamına alır, gerçek sağlayıcıyı işlemin dışında çağırır
ve döndürülen vektörü SQL değeri olarak bağlar. Harici gömme isteğini beklerken
veritabanı işlemini açık tutmaz.
Yeniden çalıştırıldığında mevcut `(store_id, product_id)` gömmeler güncellenir.

Bu küçük laboratuvar tek bir yapılandırılmış dağıtım kullanır ve gömme önbelleği içermez. Bir
model geçişi için vektör derlemini sürümlenmiş bir tablo ve/indekste yeniden oluşturun;
sorguları atomik olarak değiştirin; eski ve/yeni vektörleri karıştırmayın. Üretim önbellek anahtarı
kiracıyı,/veri sınıflandırmasını, model sürümünü, boyutları ve
normalleştirilmiş metni içermeli; boyutu sınırlı olmalı, sona erme ve geçersiz kılma kuralları bulunmalıdır.

## Anlamsal ve hibrit erişimi karşılaştırın

Şunu çağırın: `search_products` isteğe bağlı
[VS Code kurulumu](../09-VS-Code/README.md)gibi uyumlu bir ana makine üzerinden, şu argümanlarla:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Bu, aracın argümanlar nesnesidir. Araç, **önce**
yetkilendirmeyi denetler; bu nedenle erişimi reddedilen mağazalar sağlayıcı işlemi tüketmez ve
veritabanı okumaları yapmaz. Sağlanan `client.py` yalnızca bunu gösterir; `sales_summary` bu aramayı yürütmez.
Uyumlu bir ana makine yoksa bunun yerine çevrimdışı
sağlayıcı ve protokol testlerini kullanın; bunlar canlı aramayı çalıştırmaz.

Anlamsal mod sıralamayı şu değere göre yapar: `1 - cosine_distance`. Hibrit mod bu puanı
açık örnek ağırlıkları olan 0,7 ve 0,3 ile PostgreSQL tam metin sıralamasını birleştirir.
Bu puanlar kalibre edilmiş alaka olasılıkları değildir ve ağırlıklar
kanıta dayalı en iyi değerler değildir. Belirleyici bir ürün kimliği eşit puanlarda
sıralamayı kararlı hâle getirir.

Sabit hibrit sorgu, küçük bir veri kümesinde açıklığı ve kesin değerlendirmeyi öne çıkarır.
Verimli HNSW aday erişimi sağladığı iddiasında değildir. Daha büyük verilerde
erişim davranışını değiştirmeden önce kiracıya göre filtrelenmiş aday kümelerini, karşılıklı sıra birleştirmeyi ve kesin temel değerleri
karşılaştırın. Karşılıklı sıra birleştirme, her öğenin listelerdeki konumunu kullanarak sıralamaları birleştirir; geri çağırma, aramanın bulduğu ilgili
öğelerin oranını ölçer. RLS filtresinden sonra geri çağırmayı değerlendirin.
değerlendirmeniz gerekir.

## İlgili ürünler önerin

`recommend_products(store_id, product_id, limit)` tohum ürün vektörünü aynı mağaza bağlamında okur,
benzer ürünleri sorgular ve tohum ürünü sonuçlardan çıkarır.
Başka bir mağazaya ait ürün kimliği RLS'yi veya uygulamanın mağaza
denetimini aşamaz. Eksik gömmeler açık hatalara yol açar.

Arama; kaynak ürün kimliklerini, adları, açıklamaları ve benzerliği döndürür. Bir ana makine
bu bilgileri, alıntılar ve talimat-veri ayrımıyla
birlikte, erişim artırılmış üretim bağlamı olarak kullanabilir. Bu örnek bir sohbet modeli/dağıtımı uydurmaz veya arama sonuçlarını sessizce ikinci bir sağlayıcıya göndermez.
göndermez.

## Uygulama

Küçük bir alaka kümesi hazırlayın: sorgu metni, yetkili mağaza, beklenen ürünler
ve özellikle alakasız öğeler. Sabit bir sonuç sınırında anlamsal ve hibrit geri çağırmayı,
gecikmeyi ve sağlayıcı maliyetini karşılaştırın. Boş sonuçları ve vektörü olmayan
bir mağazayı da dahil edin. Bu ölçümleri taklit edilmiş sağlayıcı yanıtlarına dayanarak asla öne sürmeyin.

Sağlayıcı bağdaştırıcısı testlerini önce `solution` şuradan çalıştırın:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Testler hatasız tamamlanmalıdır; enjekte edilmiş bir sağlayıcı kullanırlar.
Canlı veri alımından sonra vektör sayısını doğrulayın;/her mağazanın boyutlarını denetleyin ve aramayı
çalışma zamanı rolünü kullanarak çalıştırın. Gerçek model/dağıtımının/sürümünü ve tarihleri
ölçümlerinizle birlikte kaydedin.

Anladığınızı kontrol edin: sağlayıcı gömmeleri başarısız olursa arama
uydurma sonuçlar yerine hata döndürür. Canlı bir alaka karşılaştırması,
uyumlu model ve boyut ayarlarıyla oluşturulmuş gerçek vektörler gerektirir.

## Öğrendikleriniz

Kullanışlı erişim; uyumlu vektörler, kiracı yalıtımı ve ölçülmüş
alaka gerektirir. [Önceki: araç geliştirme](../06-Tools/README.md) |
[Sonraki: test ve hata ayıklama](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->