# Yerel CSV katkısı örneği

Bu dersin hedefi [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum ve
bağımlılık indirmeleri hariç 45–90 dakika.

Eğitim programı tarafından hazırlanan bu sunucu, bir veritabanı, model, API anahtarı veya ağ hizmeti kullanmadan
yararlı bir katkıyı göstermek için resmî Python SDK'sını kullanır.
Şunu kullanır: `mcp==2.3.0` ve CPython `3.13.17`. SDK'nın desteklediği en düşük Python sürümü
3.10'dur; bu örnek için diğer çalışma ortamları tam olarak doğrulanmamıştır.

## Yapacaklarınız

Yerel bir sunucu başlatan, aracını keşfeden ve bu araçtan CSV'yi
özetlemesini, filtrelemesini ve dönüştürmesini isteyen bir istemci çalıştırın (virgülle ayrılmış değerler) metin. Ardından
istemcinin filtresini değiştirip sonucu tahmin edin. Temel Python, JSON,
terminal ve MCP araç çağrısı bilgilerine ihtiyacınız olacak; bunları şu
[topluluk dersinde](../../README.md).

bulabilirsiniz. Bu deponun yerel bir kopyasına, CPython `3.13.17`'a ve sabitlenmiş paketleri yüklemek için bir terminale
ve ağ erişimine ihtiyacınız olacak. Hesap veya API anahtarı
gerekmez. Sentetik veri kullanın: kişisel veya gizli CSV verilerini örnek
koda, herkese açık sorun bildirimlerine ya da günlüklere koymayın.

## Kurulum ve çalıştırma

Depo kök dizininden örnek dizinine geçin ve yalıtılmış bir Python
ortamı oluşturun. Paket kurulumu ağ erişimi gerektirir; örneği çalıştırmak
gerektirmez.

Windows PowerShell'de, seçili CPython ile `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

macOS veya Linux'ta:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Devam etmeden önce sürüm çıktısını kontrol edin. Testler ve istemci,
Linux'ta CPython `3.13.17`ile çalıştırılmıştır. macOS ve Windows'taki CPython
sürümüne `3.13.17` yönelik temiz sanal ortam adımları **DOĞRULANMAMIŞTIR** çünkü çalıştırılmamışlardır. Windows'ta CPython
ile `3.13.14`zaman zaman keşif ve kapatma zaman aşımları yaşanmıştır; bunlar
mutlaka kurulumda bir hata olduğu anlamına gelmez.
Yalnızca çalışma zamanı için `requirements.txt` yerine bunu yükleyin; test komutu
gerektirir `requirements-test.txt`.

İstemci, `csv_server.py` uygulamasını aynı yorumlayıcıyla başlatır, gerçek
`server/discover`mesajlar gönderir, sonucunu kontrol edip kabul eder, aracı listeler ve üç
işlemin tümünü çağırır. Güncel revizyonu sabitler; eski bir başlatma
el sıkışmasına geri dönmez. Hatalar başarılı sonuçlar gibi yazdırılmak yerine
üst katmana iletilir. Sunucu protokol mesajlarını yalnızca stdout'a yazar;
SDK tanılama bilgileri stderr'e gider.

JSON çıktısı şunları içerir: `protocol: "2026-07-28"`, adlı bir araç
`csv_processor`, şunu içeren bir özet: `rowCount: 2`, New York'ta Grace'i döndüren bir filtre
ve dönüştürülmüş iki kayıt. `supported_versions` gerçek
sunucunun duyurduğu listedir; yalnızca tek bir revizyonu desteklediğine dair
sabit kodlanmış bir beklenti değildir.

## Farklı bir filtre deneyin

1. Şunu `client.py` bir metin düzenleyicide açın. Şunu bulun: `filter_value="York"` ve değiştirin
   `York` olarak `London`. Dosyayı kaydedin.
2. Örnek dizininden, aynı yorumlayıcıyı kullanarak istemciyi yeniden çalıştırın:
   `.\.venv\Scripts\python.exe client.py` PowerShell'de
   `.venv/bin/python client.py` macOS'ta/ve Linux'ta.
3. Şurada `results.filter`, şunun `filteredRowCount` olmasını `1` ve şunun `data` olmasını bekleyin:
   New York'taki Grace yerine Londra'daki Ada'yı içermesini bekleyin. Özet ve
   dönüştürme işlemi her iki kaydı da içermeye devam eder.
4. Şunu `London` olarak geri değiştirin `York` ve kaydedin. Özgün örneği geri yüklemek ve doğrulamak için istemciyi ve testleri
   yeniden çalıştırın.

Filtre neden Londra ile eşleşti? Filtre değeri,
alanında büyük/küçük harfe duyarlı bir alt dize olarak bulunuyor mu diye `city` kontrol eder.

## Sorun giderme

- **Python sürümü farklı veya komut bulunamıyor:** CPython'ı yükleyin
  `3.13.17` ve sürüm numarası belirtilmiş yorumlayıcının terminalinizin PATH'inde olduğundan emin olun.
  Sanal ortamı bu yorumlayıcıyla yeniden oluşturun.
- **Paket kurulumu başarısız oluyor:** ağ erişimini kontrol edin ve yükleme
  komutunu bu dizinden yeniden çalıştırın. Test gereksinimleri SDK'yı da yükler.
- **`No module named mcp` ya da `pytest`:** sanal ortamın yukarıda gösterilen Python'unu
  kullanın ve `requirements-test.txt` bu ortama yükleyin.
- **`server/discover` zaman aşımına uğruyor:** sanal ortamın
  belgelenen Python sürümünü ve bağımlılıkları kullandığını doğrulayın, ardından yeniden deneyin. İstemci
  yanıt için on saniye bekler; sunucunun yavaş başlaması bu süreyi aşabilir.
- **CSV başlıkları veya satır genişliğiyle ilgili bir hata:** benzersiz ve boş olmayan başlıklar
  ve her satırda aynı sayıda alan sağlayın. Aşağıdaki sınırlara bakın.
- **Filtre denemesinden sonra istemci veya testler başarısız oluyor:** Şunu geri yükleyin: `York` içindeki
  `client.py`; belgelenen istemci testi özgün örneği bekler.

## Araç sözleşmesi

Tüm çağrılar şunları gerektirir: `csv_data` (CSV metni) ve `operation`.

| İşlem | Ek bağımsız değişkenler | Yapılandırılmış sonuç |
| --- | --- | --- |
| `summary` | Yok | Sütunlar, sayımlar, ilk beş örnek satır |
| `filter` | `filter_column`, `filter_value` | Sayımlar ve eşleşen kayıtlar |
| `convert` | Yok | `columns`, `rowCount`, içindeki tüm satırlar `data` |

Özet alanları `columns`, `columnCount`, `rowCount`, ve `sampleRows`.
Filtre alanları `originalRowCount`, `filteredRowCount`, ve `data`.

Filtreleme, büyük/küçük harfe duyarlı bir **harfiyen alt dize** eşleştirmesidir; düzenli ifade değildir.
Boş bir filtre değeri tüm satırlarla eşleşir. Başka bir işlemde filtre bağımsız değişkenleri kullanılması hata verir. Dönüştürme,
tanımlayıcılar da dahil olmak üzere değerleri dizeler olarak korur;
örneğin `"001"`. Yalnızca başlık içeren bir CSV geçerlidir ve
veri satırı döndürmez.

Sunucu en fazla 16.384 UTF-8 baytı, 100 veri satırını ve 32 sütunu kabul eder.
Başlıklar boş olmamalı ve benzersiz olmalı; her kayıt başlıklarla aynı genişlikte
olmalıdır. Tırnak içine alınmış virgüller ve satır sonları desteklenir. Alan içermeyen boş kayıtlar
genişlik uyuşmazlığı olarak reddedilir. Eksik girdiler, desteklenmeyen işlemler,
hatalı CSV ve sınırların aşılması, araç sonucunda görünür hatalar üretir.

Sunucu URL'leri kabul etmez, dosya açmaz, formülleri değerlendirmez veya
sayısal veri türleri çıkarımında bulunmaz. Dönüştürme JSON ile uyumlu kayıtlar döndürür;
elektronik tablo dışa aktarımı yapmaz. Bunlar uygulama düzeyindeki sınırlardır; iletişim düzeyinde
mesaj boyutu veya hız sınırları değildir. Bir ana makine yine de gelen mesajları,
eşzamanlılığı ve toplam süreç kaynaklarını sınırlamalıdır. Bu yerel alıştırma
uzak HTTP dağıtımını, kimlik doğrulamayı, kayıt defterine yayımlamayı
veya ana makine kullanıcı arayüzü entegrasyonunu göstermez.

## Testler

`python -m pytest -q` gerçek alt süreç
stdio'su kullanarak, taklit edilmiş bir aktarımı değil, kurulu resmî SDK'yı sınar. Keşfi, oluşturulan girdi
şemasını, üç işlemin tümünü, harfiyen filtrelemeyi, tırnak içine alınmış alanları, korunan
dize değerlerini, boş sonuçları, hatalı girdiyi, kesin sınırları ve sınır
ihlallerini ve belgelenen istemciyi kapsar. Ham tel testi, güncel
meta verileri, eksiksiz sonuç zarflarını ve desteklenmeyen sürümün reddedilmesini
göndermeden doğrular `initialize`.

Bu Python kaynak dosyaları için derleme/adımı yoktur. Yükleme,
içe aktarma, testler ve uçtan uca istemci çalıştırması, yürütülebilir
kontroller için önemlidir; bu, paketlenmiş bir dağıtım derlemesi değildir.

## Kaynaklar

CSV davranışı, yerleşik bir MCP standart kitaplığı değil, eğitim programı kodudur.
Burada kullanılan SDK API'lerini incelemek için şunlara bakın:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, türlerden türetilen şemalar ve resmî paket adı.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  araç kaydı ve stdio sunumu.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` görünür uygulama hataları için.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  sabitlenmiş istemci modu ve türlenmiş keşif/liste/çağrı sonuçları.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` ve `adopt`.

Protokol başvurusu:
[MCP sürüm oluşturma ve uyumluluk](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Önemli çıkarımlar

İstemci yerel bir aracı keşfeder ve CSV metniyle çağırır. Sunucu
yapılandırılmış sonuçlar döndürür, dizeleri korur ve geçersiz girdileri reddeder.

## Sırada ne var

Şuraya dönün: [topluluk dersi](../../README.md), ya da şununla devam edin:
[Erken benimsemeden çıkarılan dersler](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->