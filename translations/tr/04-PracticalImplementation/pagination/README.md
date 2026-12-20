# Sayfalama ve büyük sonuç kümeleri

Bu dersin hedeflediği sürüm [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum süresi hariç 45–90 dakika
ve indirmeler. CPython `3.13.17` ve resmi `mcp` SDK `2.3.0`.

Başlamadan önce [uygulamalı uygulama](../README.md) dersini tamamlayın ya da
Python istemcisini ve sunucusunu standart girdi üzerinden/çıktıya
(`stdio`)bağlayarak çalıştırabiliyor olun. İmleç, sunucunun sonraki sayfa için sağladığı bir yer işaretidir;
opak imleç ise istemcinin yorumlamadan olduğu gibi ele aldığı bir değerdir.

Sınırlandırılmış sayfalar döndürmeyi, opak imleci aktarmayı, sıralamanın kararlı olmasını sağlamayı
ve geçersiz imleçleri reddetmeyi öğrenin. Çalıştırılabilir
[sunucu](../../../../04-PracticalImplementation/pagination/server.py) ve [istemci](../../../../04-PracticalImplementation/pagination/client.py) resmi SDK'yı kullanır.

## Neden sayfalama yapmalı?

Tüm bir veritabanını veya dizini döndürmek belleği tüketebilir, ilk
yararlı yanıtı geciktirebilir ve istemcinin bağlam ya da istek bütçesini aşabilir. Verileri alıp
her seferinde sınırlandırılmış bir sayfayı işleyin.

MCP, imleçle sayfalamayı şu yöntemlerde destekler: `tools/list`, `resources/list`,
`prompts/list`ve `resources/templates/list`. Bir sayfada girdiler ve,
başka bir sayfa varsa, `nextCursor`bulunur. İstemci bu değeri aynen
`cursor` sonraki istekte gönderir. Olmayan veya null `nextCursor` değeri gezinmeyi bitirir.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Örneğin tamamını çalıştırın

Bu dizinden Python'ı kullanın `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

İstemci kendi alt sürecini başlatır ve on iki öğenin tüm adlarını JSON biçiminde yazdırır.
Test paketi bu kataloğu, boş imleç fikstürünü, önbelleğe alma laboratuvarını
ve uygulamalı Python örneğini kapsar.
Şunları arayın: `"items": ["Item 001", ... "Item 012"]` ve
`"supported_versions"` içeren `2026-07-28`. Tam JSON
tek satırda yazdırılır. İşlemi erken durdurmak için Ctrl+C'ye basın.

PowerShell etkinleştirmeyi engelliyorsa, bunun yerine yorumlayıcıyı doğrudan kullanın:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
ardından `.\.venv\Scripts\python.exe client.py` ve
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` kurulumdan sonra
. İçe aktarma başarısız olursa, yükleme komutunun etkin ortamda başarıyla çalıştığını
kontrol edin.

**Windows sorun giderme:** Keşif,
`PYTHONUNBUFFERED=1`olsa bile zaman aşımına uğrayabilir. İstemci veya testler
`server/discover`yanıtını beklerken zaman aşımına uğrarsa Python ve `mcp` sürümlerini kontrol edin, hatayı kaydedin,
ve kataloğun tarandığını varsaymayın.

Katalog herkese açıktır, değişmez ve bilerek küçük tutulmuştur: dört öğelik sayfalar
halinde sunulan on iki kaynak içerir. Veritabanı performansını veya
yetkilendirmeyi göstermez. Her iki uç nokta da uzak hizmetler değil, yerel stdio süreçleridir.

## Uygulamayı anlayın

### Sunucu geri çağırımları

[server.py](../../../../04-PracticalImplementation/pagination/server.py) düşük seviyeli SDK'nın `on_list_resources` geri çağırımını
kullanır; çünkü sayfalamayı açıkça denetlemesi gerekir. Geri çağırım,
bir istek geldiğinde SDK'nın çağırdığı bir işlevdir. Bu geri çağırım sayfalama
parametrelerini alır ve bir `ListResourcesResult`döndürür. SDK, sunucunun
ayrıntılarını ve önbellek ipuçlarını ekler: private, sonucun paylaşılan bir önbellek için olmadığını;
sıfır yaşam süresi ise yeni bir sonuç olarak yeniden kullanılmaması gerektiğini belirtir.

Sunucu, katalog
sürümü `v1`için verebileceği kesin yer işaretlerini tanır. Keyfi girdileri denetlenmeyen bir liste konumuna dönüştürmez.
Boş, hatalı biçimlendirilmiş, aralık dışı veya güncelliğini yitirmiş bir imleç `-32602`
(`Invalid Params`)döndürür; ilk sayfayı sessizce yeniden başlatmaz. Bu
sunucu hiçbir zaman `""`vermez; bu nedenle burada boş imleç, sunucunun vermediği bir imleçtir.
Başka bir sunucu `""` gerçek bir imleç olarak verebilir; bkz.
[Boş imleci, hiç belirtilmemiş imleçten ayırt etme](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` yalnızca aynı katalogda bulunan URI'leri çözümler; bilinmeyen bir
öğe de `-32602`.

döndürür.
Bu yer işaretlerinin dize gösterimi istemci API'si değildir. İstemciler

### bunu ayrıştırmamalı, artırmamalı veya kendi yer işaretlerini oluşturmamalıdır.

[client.py](../../../../04-PracticalImplementation/pagination/client.py) geçerli protokol sürümünü seçer ve sunucunun neleri desteklediğini sormak için
`server/discover` gönderir. Sürüm seçildiğinde SDK ayrıca önceden doldurulmuş bir keşif sonucunu tutar.
Bu yerel sonuç tek başına sunucunun istek aldığını kanıtlamaz; bu nedenle istemci kontrol eder ve
gerçek yanıtı kullanır.
Ardından gezinme şu adımları izler:

İmleç göndermeden ilk sayfayı ister.

1. Döndürülen girdileri işler ve kaynaklarını okur.
2. Döndürülen girdileri işler ve kaynaklarını okur.
3. değerini `next_cursor` değiştirmeden geri gönderir.
4. Yalnızca sonraki imleç yoksa durur. Denetim `cursor is None`şeklindedir; bu nedenle
   boş dize olan imleç gezinmeye devam eder.
5. Sonsuza kadar döngüye girmek yerine yinelenen bir imleci reddeder.

İçindeki `iter_pages(client)` yardımcı işlev [client.py](../../../../04-PracticalImplementation/pagination/client.py) 1.,
3., 4. ve 5. adımları uygular ve her seferinde bir sayfa üretir.

Bu küçük örnek, okunaklı çıktı için on iki öğenin adını biriktirir.
Büyük veri kümelerinde, tüm girdileri bellekte tutmak yerine döngü içinde her sayfayı işleyin veya üretin.
Ayrıca toplam sayfa sayısını, geçen süreyi ve sonraki kaynak okumalarını uygulamanızın
bütçesine göre sınırlandırın.

## Boş imleci, hiç belirtilmemiş imleçten ayırt etme

İstek `cursor` olmadan ilk sayfayı ister. İstek
`cursor: ""` ile sunucunun boş dizeyle belirttiği sayfayı ister.
Bunlar farklı isteklerdir; bu nedenle farklı ele alınmalıdır.

Sayfalama [spesifikasyonunda](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
şöyle denir:

- İstemciler **ZORUNLUDUR** imleçleri opak belirteçler olarak ele almak.
- Boş dize geçerli bir imleçtir ve bu nedenle **YAPMAMALIDIR** sonuçların
  bittiği şeklinde değerlendirilmemelidir.
- İstemciler **ÖNERİLİR** eksik bir `nextCursor` değerini sonuçların sonu olarak değerlendirmelidir.
- Geçersiz imleçler **ÖNERİLİR** koduyla bir hataya `-32602`.
- İstemciler **YAPMAMALIDIR** sabit bir sayfa boyutu olduğunu varsaymak.

Önbelleğe alma [spesifikasyonu](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
sunucuların **ZORUNLU OLARAK** aynı `cacheScope` kurallarını, belirli bir liste isteğinin tüm yanıt sayfalarına
uygulamasını da belirtir.

Alıştırma: Python'da imleci `None`. `if not cursor` ile karşılaştırın ve
`if cursor:` ikisinin de `""` değerini "başka sayfa yok" olarak ele aldığını görün; böylece gezinme erken durur
ve listenin geri kalanı sessizce atlanır. TypeScript'te doğruluk değerini sınamak yerine
`undefined` ile karşılaştırın.

Sayfalama [testleri](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ilk
değeri `nextCursor` olan küçük bir `""`fikstür sunucusu kullanır. Her durumu
ayrı ayrı denetler:

| Test | İstek | Kanıtladığı şey |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | İmleç yok | Sunucu ilk sayfayı döndürür ve sayfanın `nextCursor` değeri `""`olur; bu, daha fazla sonuç bulunduğu anlamına gelir. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Sunucu ilk sayfa yerine ikinci sayfayı döndürür. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Gezinme imleç göndermez, ardından `""`ve sonra `page-3`gönderir; beş öğenin tümünü döndürür ve her sayfanın aynı `ttlMs` ve `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | alanlarına sahip olduğunu doğrular. `cursor: ""` | SDK istemcisi yalnızca imleçsiz sayfayı önbelleğe aldı. İkinci `""` istek yine de sunucuya ulaştı. |

Testleri kendiniz denetlemek için `if cursor is None` dosyasındaki `iter_pages` değerini
`if not cursor` olarak değiştirip testleri çalıştırın. Gezinme testi başarısız olur; çünkü yalnızca ilk
sayfa getirilir. Ardından değişikliği geri alın.

## Bir imleç stratejisi seçin

| Veri | Uygun yaklaşım | Önemli kısıtlama |
| --- | --- | --- |
| Değişmez katalog | Sürüme bağlı kesin yer işaretleri | Güncelliğini yitirmiş sürümleri reddedin |
| Değişen tablo | Kararlı anahtar ve bağlayıcı ek anahtar | Ekleme/ve silme davranışını tanımlayın |
| Belirli bir andaki anlık görüntü raporu | Anlık görüntü kimliği ve son anahtar | Saklanan anlık görüntülerin süresini doldurun |
| Özel sorgu | Durumu koruyun ve çağırana bağlayın | Her sayfada yeniden yetkilendirin |

Satırlar aynı sıralama değerini paylaştığında, bağlayıcı ek anahtar tutarlı bir sıra oluşturan
öğe kimliği gibi benzersiz bir değerdir.

Opak olması, şifrelenmiş veya tahmin edilemez olduğu anlamına gelmez. İmleç, kimlik doğrulama
aracı ya da bir öğeyi okuma izni değildir. Base64, verileri metin olarak gösterir ve kolayca
çözülebilir; şifreleme değildir. Base64 tek başına ne bütünlük ne de
gizlilik sağlar. Hassas veriler için imleç durumunu doğrulanmış
çağırana, sorguya, sıralama düzenine, veri kümesi sürümüne ve sona erme zamanına bağlayın. Kurcalanmış veya
süresi dolmuş durumu reddedin ve imleçlere gizli bilgi koymaktan kaçının.

Veritabanlarında sıralama, filtreleme ve sayfa sınırlarını veri kaynağında uygulayın.
Tüm satırları yükleyip sonra dilimlemek bellek baskısını çözmez.
Bir dizinin yineleme sırasının sayfa istekleri arasında kararlı olduğunu varsaymayın.

## Davranışı doğrulayın

Protokol [testleri](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) gerçek SDK
istemcileri ve alt süreçleri kullanır. Şunları doğrular:

- Üç sayfanın tümü sınırlandırılmış, sıralı, eksiksiz ve birbiriyle örtüşmüyor.
- Son sayfada devam imleci yok.
- İlk sayfa için yinelenen bir istek belirleyicidir.
- Geçersiz ve güncelliğini yitirmiş imleçler, başarılı görünen bir sayfa döndürmek yerine hata verir.
- Listelenen kaynaklar okunabilir; bilinmeyen kaynaklar hata verir.
- Geçerli sonuç türleri ve önbellek alanları bulunur.

Sayfalama [testleri](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) şunları
Boş bırakılmış ve boş dize olan imleçleri, şu bölümde açıklandığı gibi ayrı ayrı denetler:
[Boş imleci, hiç belirtilmemiş imleçten ayırt etme](#tell-an-empty-cursor-from-an-omitted-one).
Bu dizinden her iki dosyayı da çalıştırın:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Inspector CLI kurulumunu [tamamladıktan sonra](../README.md#inspector-cli-setup)şunu çalıştırın:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector'ın listeleme komutu imleçleri otomatik olarak izleyebilir ve
on iki girdinin tümünü görüntüleyebilir. Dört girdilik tek tek sayfaları incelemek için SDK testlerini kullanın.

## Öğrenmeye devam edin

**Şunu düşünün::** İstemci neden `nextCursor` değerini değiştirmeden geri göndermelidir? Yer işaretinin anlamı sunucuya aittir; onu oluşturmak veya değiştirmek
yanlış sayfanın seçilmesine
ya da geçersiz imleç hatasına yol açabilir.

Sınırlandırılmış üç sayfada ilerlediniz ve imlecin bir
yetkilendirme izni olmadığını öğrendiniz. Şuraya dönün: [uygulamalı uygulama](../README.md)ya da
şuraya geçin: [en iyi uygulamalar](../../08-BestPractices/README.md) ve
[vaka çalışmaları](../../09-CaseStudy/README.md). Bağlam yönetimi hakkında daha fazla bilgi için
isteğe bağlı [bağlam mühendisliği](../../05-AdvancedTopics/mcp-contextengineering/README.md) dersine bakın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->