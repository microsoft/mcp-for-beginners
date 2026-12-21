# Perakende veritabanı ve bilgi erişim çözümü

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kullan **CPython 3.13.17**, **mcp 2.3.0**, ve isteğe bağlı **Inspector 2.18.0**.
Bu, aşağıdakiler için ortak çalıştırılabilir uygulamadır:
[13. modülün 11 laboratuvarının tümü](../README.md). ile başlayın, ardından
[giriş](../00-Introduction/README.md), sonra kurulum için bu kılavuzu kullanın.
Kurulum, indirmeler ve kaynak sağlama hariç laboratuvarların her biri 45–90 dakika sürer.

## Neler geliştireceksiniz

Uygulama salt okunur sağlık durumu, şema, satış özeti, anlamsal/hibrit arama ve
öneri araçlarını sunar. Sunucu resmi `MCPServer` yönlendiriciyi kullanır.
İstemciler açıkça keşif yapar `mode="2026-07-28"`. Bir mağaza seçimi eksikse
çok turlu istek (MRTR)kullanılır: sunucu girdi ister ve istemci
yanıtla yeniden dener. Testler, gerçek stdio hattındaki tamamlanmış ve girdi gerektiren sonuçları
inceler.

Üretim ortamında PostgreSQL/pgvector ve Microsoft Foundry'deki Azure OpenAI kullanılır.
Testler, yalnızca bu harici sınırları constructor injection aracılığıyla değiştirir.
Üretim ortamında sahte kullanımı için bir anahtar, sahte vektör geri dönüşü, gelişigüzel bir SQL aracı
veya kimlik doğrulamasız bir HTTP dinleyicisi yoktur.

## Harici hizmetler olmadan çalıştırma

PowerShell'de depo kök dizininden:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Python'ın şunu bildirdiğini doğrulayın: `3.13.17`. macOS'ta/ve Linux'ta
`.venv/bin/python` ve ilgili kabuk söz dizimini kullanın.

Test gereksinimleri, çalışma zamanı gereksinimlerini de içerir. Doğrudan kullanılan çalışma zamanı sürümlerinin tümü
requirements.txt [dosyasında](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt)sabitlenmiştir. Test gereksinimleri
SQL söz dizimi denetimleri için bir PostgreSQL ayrıştırıcısı da yükler. Bulut oturumu açmak,
veritabanı, Docker arka plan hizmeti, ücretli hizmet veya masaüstü ana bilgisayarı gerekmez.

Bir `TEST_DATABASE_URL` yoksa canlı veritabanı için açık bir atlama kaydı oluşturulur. Başarılı bir
çevrimdışı çalıştırmada başarısız test olmaz; atlama, RLS'yi doğrulamaz.
Çevrimdışı sahte bileşenler, `tests/fakes.py` ve
`tests/stdio_server.py`içindeki yalnızca testlerde kullanılan kodlardır; bunları üretim sunucunuz olarak başlatmayın.

## Gerçek uygulamayı yapılandırma

Şunu inceleyin: [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). İsterseniz yerel bir kopyasını oluşturun, ancak
Python'ın bunu otomatik olarak yüklemediğini `.env` unutmayın. Değerleri kabuğunuz veya ana bilgisayarınız aracılığıyla sağlayın.
Doldurulmuş bağlantı dizelerini veya belirteçleri asla depoya göndermeyin.

| Ayar | Anlamı |
| --- | --- |
| `DATABASE_URL` | Kısıtlı, parolayla korunan asyncpg PostgreSQL DSN'si; kaynak sağlama için kullanılan/süper kullanıcı oturumu açma bilgileri değildir |
| `ALLOWED_STORES` | Güvenilir yerel operatörün seçtiği, virgülle ayrılmış mağaza kimlikleri; örneğin `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Arama/verileri alımına kadar isteğe bağlıdır: proje yolu içermeyen HTTPS kaynak uç noktası |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Gerçek uyumlu embedding dağıtımınızın adı |
| `EMBEDDING_DIMENSIONS` | `1536`, şema ve adaptörle eşleşen |
| `INGEST_DATABASE_URL` | Yalnızca operatörün kullanacağı veri alımı DSN'si; MCP ana bilgisayarına asla sağlanmaz |
| `TEST_DATABASE_URL` | Kısıtlı çalışma zamanı oturum açma bilgilerini kullanan, isteğe bağlı ve tohumlanmış geçici veritabanı |

Bu, bir **yerel stdio güven sınırıdır**. Şunları kabul etmeyin: `ALLOWED_STORES` şuradan gelen
araç çağıranlardan, istemci meta verilerinden veya doğrulanmamış HTTP üstbilgilerinden. Uzaktan/çok kullanıcılı
hizmet sunumu için, bir dinleyiciyi kullanıma açmadan önce [ek yetkilendirme tasarımını](../02-Security/README.md)
tamamlayın.

## PostgreSQL'i hazırlama

pgvector'ın kullanılabilir olduğu, uygun
parola,/TLS ve/ağ yapılandırmasına sahip, yeni ve özel bir geçici veritabanı kullanın. Kaynak sağlama operatörü olarak
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dosyasını bir kez, ardından [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
uygulayın. Rol ve [parola adımları için](../04-Database/README.md) veritabanı laboratuvarını/izleyin.

Şema, yalnızca SELECT izni olan bir `mcp_reader` rol oluşturur ve tüm kiracı
tablolarında RLS'yi zorunlu kılar. Uygulamaya bu rolü devralan, ayrı ve sahip olmayan bir oturum açma hesabı verin. Ona asla
süper kullanıcı, `BYPASSRLS`yazma izinleri veya gelişigüzel şema oluşturma izni vermeyin.
Başlangıçta belirgin atlatma rollerinin kullanımı reddedilir; veritabanı izinlerinin/sahipliği yine de
operatör tarafından incelenmeli ve canlı ortamda doğrulanmalıdır.

Tohum verileri sentetiktir ve bilinen toplamları vardır: Seattle'daki yağmurluk geliri
`"160.00"` iki birim için, Redmond'daki bahçe eldiveni geliri ise `"36.00"` üç birim içindir.
Tohum betiğinde uydurma embedding'ler yoktur.

## Gerçek bağımlılıklarla çalıştırma

Şunlar `DATABASE_URL` ve `ALLOWED_STORES=seattle` sağlandığında, şunu çalıştırın:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Örneğin, maskelenmiş istemde çalışma zamanı DSN'sinin tamamını girin:
`postgresql://zava_app:<password>@<host>:5432/zava_lab` gerçek
parolanızı ve ana makinenizi kullanın. Paroladaki ayrılmış karakterleri PostgreSQL bağlantı URI'lerinin gerektirdiği şekilde
yüzde kodlamasıyla kodlayın. Kimlik bilgilerini izlenen bir dosyaya veya
soruna yapıştırmayın.
Ortaya çıkan ortam değişkeni bu süreç ve alt süreçleri tarafından okunabilir;
güvenilir bir terminal kullanın ve işiniz bittiğinde değişkeni temizleyin:
`Remove-Item Env:DATABASE_URL`.

İstemci, `server.py`sürecini başlatmak için bu ortamın Python'ını kullanır, açıkça keşif
yapar ve Seattle satış raporunu ister. Sunucunun kendisi için ana bilgisayar komutu
bu sanal ortamı kullanarak `python server.py` çalıştırılır.
MCP stdio girdisini bekler; tarayıcı URL'si değildir.

Yalnızca arama ve veri alımı Foundry yapılandırması gerektirir. Ayrı sağlayıcıya erişim izni vermek,
[arama laboratuvarını](../07-Semantic-Search/README.md) kullanın; gerçek vektörleri
ile oluşturun ve `python ingest.py`sonuçlarını karşılaştırın:
anlamsal,/hibrit ve/öneri. Model değişikliği, vektör uzaylarını karıştırmak yerine uyumlu biçimde
verilerin yeniden alınmasını gerektirir.

## Gerçek PostgreSQL yalıtımını doğrulama

Şunu `TEST_DATABASE_URL` önceden tohumlanmış
özel veritabanı için kısıtlı çalışma zamanı oturum açma bilgilerine ayarlayın. Ardından şuradan çalıştırın: `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Önce `DATABASE_URL` yukarıdaki maskelenmiş istemi kullanarak ayarlayın. Canlı test için
tohumlanmış her iki mağazaya da erişim izni gerekir; bu nedenle kaynak sağlama oturum açma bilgileri yerine 04. laboratuvardaki kısıtlı veritabanı oturum açma bilgilerini
kullanın. Canlı alıştırmalarınızı
bitirdiğinizde her iki ortam değişkenini de temizleyin.

Test; veritabanı hazırlamaz,/veritabanlarını silmez, rol oluşturmaz veya herhangi bir şey dağıtmaz.
Bağlam olmadan gerçek RLS reddini, yeniden kullanılan bir bağlantıda her iki mağazayı, eşzamanlı işlemleri, geri alma temizliğini ve yazma işlemlerinin reddedilmesini denetler. DSN yoksa
pytest bu denetimleri atlar;
sahte bileşenler gerçek RLS davranışını kanıtlamaz.

## Neler öğrendiniz

Tek bir tutarlı uygulama; eksik kod parçacıklarını çoğaltmadan protokol yönlendirmeyi, güvenli veritabanı erişimini, bilgi erişimini
ve operasyonel sınırları öğretebilir.
Şuraya dönün: [ders haritası](../README.md) veya
[girişle başlayın.](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->