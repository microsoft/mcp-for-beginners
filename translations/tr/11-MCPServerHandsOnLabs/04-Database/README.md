# Veritabanı tasarımı ve şema

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython kullanın **3.13.17**, **mcp 2.3.0**, ve isteğe bağlı Inspector. **2.18.0**.
Bu dersteki SQL, bağımsız bir MCP sunucusu değil, veritabanı kurulumu içindir.
Kurulum ve kaynak sağlama hariç 45–90 dakika ayırın. Şunları tamamlayın:
[kurulum](../03-Setup/README.md); canlı alıştırma ayrıca şunları gerektirir:
kullan-at bir PostgreSQL kurulumu, pgvector `psql`ve bir kaynak sağlama rolü.

## Öğrenme hedefleri

- Çok kiracılı bir perakende şeması tasarlamak.
- pgvector ile PostgreSQL kullanmak.
- Veri yalıtımı için RLS yapılandırmak.
- Sentetik test verileri oluşturmak.
- Ölçülen planlara göre perakende sorgularını optimize etmek.
- Yedekleme ve kurtarma yordamlarını uygulamak ve doğrulamak./kurtarma yordamlarını.

## Tutarlı bir perakende modeli oluşturun

Uygulamadan önce [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dosyasını baştan sona okuyun.
Dosya, kiracı anahtarlarıyla altı tablo oluşturur:

| Tablo | Amaç | Önemli ilişki |
| --- | --- | --- |
| `stores` | Kiracı kayıt tablosu | `store_id` birincil anahtar |
| `products` | Katalog, fiyat ve envanter | `(store_id, product_id)` |
| `customers` | Sentetik müşteri kayıtları | `(store_id, customer_id)` |
| `sales` | Tarihli müşteri satın alımları | Bileşik müşteri yabancı anahtarı |
| `sale_items` | Satış anındaki ürün miktarı ve fiyatı | Bileşik satış ve ürün yabancı anahtarları |
| `product_embeddings` | Arama vektörleri | Bileşik ürün yabancı anahtarı |

Satış anındaki fiyat, satır öğesine aittir; böylece katalog fiyatındaki sonraki değişiklikler geçmiş geliri
yeniden yazmaz. Sayısal kısıtlamalar, negatif fiyatları ve
envanteri ve sıfır ya da negatif satış miktarlarını önler. Bileşik anahtarlar, mağazalar aynı sayısal ürün
kimliklerini yeniden kullansa bile mağazalar arası/müşteri kimliklerine yapılan başvuruları önler.

Altı tablonun tümünde RLS etkinleştirilir ve zorunlu kılınır. SELECT ilkesi, `store_id`
işlem kapsamındaki bir ayarla karşılaştırma yapar ve bu ayar yoksa
boş/veya `mcp_reader` rolüne yalnızca SELECT izni verilir.

## Kullan-at bir laboratuvar veritabanı hazırlayın

pgvector'ın kullanılabilir olduğu, yalıtılmış bir PostgreSQL kurulumu ve
parolayla korunan bir loopback dinleyicisi veya onaylanmış özel bir hizmet kullanın. Güven
kimlik doğrulamasını etkinleştirmeyin, paylaşılan bir ana makineyi dışa açmayın veya üretim veritabanını yeniden kullanmayın.

İşletici olarak, onaylanmış **yeni ve boş, amaca özel bir veritabanı** aracılığıyla oluşturun.
Örneğin, PostgreSQL'in `createdb` ve `psql` araçları
yüklüyse, önce korumalı libpq yapılandırması üzerinden hedef ana makineyi ve kaynak sağlama kullanıcısını seçin.
Kaynak sağlama kimliğinin veritabanı, roller ve eklenti oluşturma izni olmalıdır.
Paylaşılan bir kümede önce şunları denetleyin:
rol adları `mcp_reader` ve `mcp_ingest` zaten kullanımda değil: roller
küme genelindedir.

Aşağıdaki komutlar şuradan çalıştırılır: `solution`. Parolayı komuta gömmek yerine parola istemini veya korumalı bir
kimlik bilgisi dosyasını kullanın:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` başarılı olduğunda genellikle hiçbir çıktı vermez; her `psql` komutu şu ifadeyle biter:
`COMMIT`. Herhangi bir komut başarısız olursa durun. Dosyalar nesneler oluşturur; mevcut veritabanlarını silmez veya önceki bir laboratuvarı sessizce üzerine yazmaz. Tohum verileri, zorunlu RLS sıradan sahipler için de geçerli olduğundan bir
kaynak sağlama süper kullanıcısı gerektirir.
Bu ayrılmış kümede,

rolünden ayrıcalıkları devralan sahip olmayan bir oturum açma rolü oluşturun. Parolayı SQL'e kaydedip göndermek yerine etkileşimli parola istemini kullanın:
`mcp_reader`Etkileşimli parola istemi kullanın; SQL parolasını kaydedip göndermeyin:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

psql içinde şunu çalıştırın: `\password zava_app`, ardından veritabanı erişim ilkenizin gerektirdiği şekilde ayrılmış laboratuvar
veritabanında CONNECT izni verin. Kaynak sağlama rolünü ve veri alım rolünü
şu rolden ayrı tutun: `zava_app`. Çalışma zamanı oturum açma rolünün şurada
veya `public` nesne oluşturamadığını doğrulayın; `retail`kümenizin varsayılanları hâlâ izin veriyorsa, genel şema oluşturma ayrıcalıklarını iptal edin.
kümenizin varsayılanları hâlâ bu ayrıcalıkları veriyorsa genel şema oluşturma izinlerini iptal edin.

Vektör yerleştirme aşaması için **farklı bir** rolünden ayrıcalıkları devralan `mcp_ingest`
oturum açma rolü oluşturun ve parolasını etkileşimli olarak ayarlayın:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Şema bu gruba salt okunur erişimin yanı sıra yalnızca gömmelere INSERT/ve UPDATE izinlerini verir;
mağaza kapsamlı yazma ilkeleriyle. Satışlara veya/müşterilere yazma izni vermez ya da
çalışma zamanı oturum açma rolüne üyelik vermez. Bu oturum açma rolünü yalnızca şunun için kullanın: `INGEST_DATABASE_URL`.

Tohum dosyası iki mağaza, üç ürün, sentetik müşteriler ve bilinen toplamları olan satışlar içerir. Dosyada
üretilmiş gömmeler **bulunmaz.**. Dosyayı
ayrılmış kaynak sağlama süper kullanıcısı olarak çalıştırın; zorunlu RLS, çalışma zamanı rolüne yazma izinleri vermek için kesinlikle gerekçe değildir.
canlı testi kendi veritabanınızda çalıştırarak bu özellikleri denetleyin.

## Gerçek yalıtımı doğrulayın

Kısıtlı çalışma zamanı oturum açma rolüyle `TEST_DATABASE_URL` yapılandırın ve şu testi çalıştırın:
[canlı RLS testi](../solution/README.md#verify-real-postgresql-isolation).
. Bu test; eksik bağlamı, tek bağlantılı havuzda her iki mağazayı, eşzamanlı istekleri, geri alma temizliğini ve reddedilen yazma işlemlerini denetler.
Çevrimdışı işlem benzetimleri RLS'yi kanıtlamaz. PostgreSQL ayrıştırıcısı, pgvector eklentisinin mevcut olduğunu ya da rol izinlerinin ve ilkelerin çalıştığını kanıtlamaz. Bu özellikleri denetlemek için canlı testi kendi veritabanınızda çalıştırın.

Çevrimdışı işlem benzetimleri RLS'yi kanıtlamaz. PostgreSQL ayrıştırıcısı, pgvector eklentisinin mevcut olduğunu ya da rol izinlerinin ve ilkelerin çalıştığını kanıtlamaz. Kendi veritabanınızda
canlı testi çalıştırarak bu özellikleri denetleyin.
veritabanında bu özellikleri denetlemek için canlı testi çalıştırın.

## Vektör depolamayı ve dizinleri anlayın

Örnekte `vector(1536)`kullanılır; kosinüs uzaklığı ve bir HNSW dizini.
Bu, açıkça belirtilmiş bir şema tercihidir; her modelin çıktısına ilişkin bir iddia değildir. Veri alımı ve
sorgu gömmeleri aynı dağıtım/model yapılandırmasını ve boyutunu kullanmalıdır.
Vektör oluşturmadan önce [anlamsal aramayı](../07-Semantic-Search/README.md) inceleyin.
Kosinüs uzaklığı, vektörlerin yönlerini karşılaştırır. Hiyerarşik Gezilebilir Küçük Dünya
((HNSW)) yakındaki vektörleri verimli biçimde bulmaya yarayan bir dizindir.

Sınırlandırılmış satış sorgusunda bir `(store_id, sold_on)` dizin bulunur. Ürün açıklamalarında
Genelleştirilmiş Ters Dizin ((GIN)) tam metin araması için kullanılır. Basit
birleşik hibrit sıralama sorgusu
metin veya/vektör dizinlerinden herhangi birini en iyi şekilde kullanmayabilir; küçük laboratuvarlarda tam sıralamayı koruyun,
ardından aday getirme/birleştirmesini ve kiracı seçiciliği olan planları gerçek veriler üzerinde değerlendirin.

Şunu kullanın: `EXPLAIN (ANALYZE, BUFFERS)` bir test veritabanında temsili salt okunur sorgular için.
Dizinlemeden önce ve sonra planları ve sonuçları karşılaştırın. Şunları zorlamayın:/karşılaştırın. Zorlamayın:
`enable_seqscan=off`, sıradan havuz bağlantılarında ayrıcalıklı sunucu ayarları yapmayın
ve ölçüm yapmadan aktarım hızı değerleri ileri sürmeyin.

## Yedekleme ve kurtarma alıştırması

Onaylanmış `pg_dump`araçları kullanarak yalnızca ayrılmış laboratuvar veritabanınızı özel
biçimde yedekleyin. Şuraya geri yükleyin: **farklı ve boş, kullan-at bir veritabanına** şunu kullanarak: `pg_restore`
ve hatalarda durun. Roller küme düzeyindeki nesnelerdir; kısıtlı rol üyeliğini dikkatlice yeniden oluşturun
ve geri yüklemeden sonra izinleri gözden geçirin.

Satır sayılarını, bilinen gelir toplamlarını, vektör boyutlarını, bağlam olmadan RLS reddini ve
yetkili mağaza sonuçlarını geri yüklenen veritabanına göre doğrulayın. Bir dosyanın diskte
bulunması, başarılı bir kurtarma testi yapıldığı anlamına gelmez. Yedek dosyalarını hassas veriler
olarak koruyun ve kuruluşunuzun saklama ilkesini uygulayın.

Anladığınızı kontrol edin: çalışma zamanı oturum açma rolü tabloların sahibi olmamalı veya
RLS'yi atlatabilmelidir. Tohum veriler, iki yağmurluk için Seattle gelirini `"160.00"` olarak içerir;
canlı test bunu gerçek veritabanına karşı doğrular.

## Öğrendikleriniz

Şema bütünlüğü, en az ayrıcalık ilkesi, RLS ve işlem kapsamı birbirini
pekiştirir. [Önceki: kurulum](../03-Setup/README.md) |
[Sonraki: sunucu uygulaması](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->