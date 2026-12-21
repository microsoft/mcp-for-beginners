# Bir kiracının verilerini paylaşmadan kataloğu önbelleğe alma

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum hariç 45–60 dakika
ve indirmeler. CPython `3.13.17` ve resmi `mcp` SDK `2.3.0`.

Başlamadan önce [sayfalama dersini](../pagination/README.md).
tamamlayın. Aynı katalog fikrini ve aynı komutları kullanır.

Bir sunucunun istemcilere bir sonucun ne kadar süre güncel kalacağını ve kimin onu
yeniden kullanabileceğini nasıl bildirdiğini öğrenin. Ardından SDK istemcisinin yinelenen okumaları önbelleğinden sunmasını izleyin. Çalıştırılabilir
sunucu [ve](../../../../04-PracticalImplementation/caching/server.py) istemci [resmi SDK'yı kullanır.](../../../../04-PracticalImplementation/caching/client.py) Aynı senaryoları
bir [TypeScript bağlantı noktası](typescript/README.md) ile çalıştırabilirsiniz; bu bağlantı noktası
TypeScript SDK'sını kullanır.

## Öğrenme hedefleri

- Bir sonuca `ttlMs` ve `cacheScope` ayarlayın veya bunları sunucu genelindeki bir ipucundan doldurun.
- Hangi istemci çağrılarının sunucuya ulaştığını, hangilerinin önbellekten karşılandığını
  tahmin edin ve istekleri sayarak bunu kanıtlayın.
- Tek bir çağrı için `cache_mode` değerlerini seçin: `use`, `refresh`, ya da `bypass`.
- Bir önbellek deposu paylaşıldığında özel sonuçları tek bir yetkilendirme bağlamı içinde
  tutun.
- Değişiklik bildirimi geldiğinde güncel bir girdiyi geçersiz kılın ve çok turlu
  bir (MRTR) yeniden denemesini asla önbelleğe almayın.
- İstem öneki kararlılığını katalog önbelleği isabet oranından ayrı ölçün.

## Neden önbelleğe almalı?

Bir istemci sıklıkla aynı listeyi veya kaynağı tekrar tekrar ister: her model
turundan önce, yeniden bağlandıktan sonra ya da kullanıcı bir panel açtığında. Yanıt
değişmediyse her istek zaman ve sunucu kapasitesi israf eder.
[Önbelleğe alma belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) sunucunun tamamlanmış bir sonuca iki ipucu eklemesine olanak tanır:

| Alan | Anlamı | Bu dersteki örnek |
| --- | --- | --- |
| `ttlMs` | İstemcinin sonucu güncel kabul edebileceği milisaniye sayısı. `0` sonucun hemen eski sayılacağı anlamına gelir. | Katalog listesi: `60000`. Canlı durum: `0`. |
| `cacheScope` | `"public"` sonuç kullanıcıya özgü veri içermiyorsa `"private"` , içeriyorsa. | Katalog öğeleri: `public`. Profil: `private`. |

Sunucular **zorunlu olarak** şu yöntemlerden gelen tamamlanmış sonuçlara bu ipuçlarını eklemelidir:
`server/discover`, dört liste yöntemi ve `resources/read`. Bir
`input_required` sonucu
[çok turlu bir alışverişten](../../03-GettingStarted/18-multi-round-trip/README.md)
önbelleğe alınamaz.

### TTL bir yoklama aralığı değildir

Şunu `ttlMs` bir alarm saati değil, son kullanma tarihi olarak düşünün. İstemci
veriye ihtiyaç duyduğunda güncelliği kontrol eder ve yalnızca kopya eskiyse yeniden getirir.
Belirtim, istemcilerin TTL'yi otomatik arka plan yeniden getirmelerini **YAPMAMASI** gereken bir yoklama aralığı olarak değerlendirmemesi gerektiğini söyler.
Yoklama yapmayı seçen uygulamalar
ise **zorunlu olarak** jitter ve geri çekilme uygulamalıdır.

Soğuk, sıcak ve süresi dolmuş testinde bu davranış denetlenir: bir girdinin süresi dolduğunda
kodunuz girdiyi yeniden okuyana kadar istek sayısı değişmez.

## Eksiksiz örneği çalıştırma

Bu dizinden Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

İstemci sunucuyu alt süreç olarak başlatır, bazı kaynakları birden fazla
kez okur ve dönen yanıtları yazdırır. Sunucu yanıtlarının her biri, sunucuya ulaşan
her okumada artan bir sayı taşır. Yinelenen bir sayı, istemcinin okumayı
önbelleğinden karşıladığı anlamına gelir:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Gerçek çıktı daha fazla satıra girintilenmiştir. Şöyle okuyun:

- İkinci öğe okuması bir önbellek isabetidir, dolayısıyla 1. yanıtı tekrarlar.
- Canlı durumun `ttlMs: 0`değeri vardır; bu nedenle her iki okuma da sunucuya ulaşır.
- Üçüncü profil okuması `cache_mode="refresh"`kullanır. 5. yanıtı getirir
  ve depolar; böylece dördüncü okuma 5. yanıtı yeniden kullanır.

PowerShell etkinleştirmeyi engelliyorsa, her komutta `.\.venv\Scripts\python.exe` yerine
çalıştırın. `python` .

## Sunucuyu anlama

[server.py](../../../../04-PracticalImplementation/caching/server.py) düşük seviyeli SDK'yı `Server` kullanır ve ipuçlarını iki
yolla ayarlar:

- **Sunucu genelindeki ipucu.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  her `resources/list` sayfada iki alanı da doldurur. Belirtim, bir listenin tüm sayfalarının aynı
  değeri kullanmasını gerektirir; sunucu genelindeki bir ipucu `cacheScope`bunun böyle kalmasını
  sağlar.
- **Sonuç başına değerler.** İşleyici `resources/read` şunları döndürür: `ttl_ms` ve
  `cache_scope` her `ReadResourceResult`üzerinde; çünkü her URI'nin
  farklı değerlere ihtiyacı vardır. İşleyicinin ayarladığı bir alan, sunucu genelindeki
  ipucuna her zaman üstün gelir.

| Kaynak | `ttlMs` | `cacheScope` | Nedeni |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Herkes için aynıdır ve nadiren değişir. |
| `account://profile` | `30000` | `private` | İçerik, kimin istediğine bağlıdır. |
| `status://live` | `0` | `private` | Her okumada değişir. |
| `report://export` | `30000` | `private` | Önce çok turlu bir alışveriş yoluyla biçim ister. İpuçları ne derse desin istemci bunu asla önbelleğe almaz. |

`resources/list` bu altı kaynağı bir seferde üç tane döndürür; bu nedenle ikinci
sayfada imleç `catalog-v1:3`bulunur. Profil ve rapor metinleri,
alan `build_server(caller=...)` arayanın
kim olduğunu belirtir. Bu bağımsız değişken, kimlik doğrulama ara yazılımınızın çözdüğü kimliğin yerine geçer; varsayılanı "oturum açmış kullanıcı"dır.
kimlik.

Yalnızca `public` sonuç arayana özgü hiçbir şey içermediğinde seçin.
Paylaşılan bir ağ geçidi veya proxy, özgün istek kimliği doğrulanmış olsa bile herkese açık bir sonucu herhangi bir kullanıcıya sunabilir.
kullanıcıya sunabilir.

## İstemciyi anlama

SDK `Client` varsayılan olarak önbelleğe alır. `Client(server, mode="2026-07-28")` bu istemci için
özel bir bellek içi depo kullanır ve sunucunun ipuçlarına uyar. Paylaşılan bir depo kullanmasanız bile istemcinin ömrü boyunca yetkilendirme bağlamını sabit tutun.
İstemcinin ömrü boyunca yetkilendirme bağlamını sabit tutun; paylaşılan bir depo kullanmasanız bile.
Önbelleğe almayı kapatmak için `cache=None` geçirin.

İstemci yalnızca şunları önbelleğe alır:

- Liste yöntemlerinin **ilk sayfasını** ( `tools/list`, `prompts/list`, `resources/list`) ve
  `resources/templates/list`. İmleç içeren devam sayfaları her zaman sunucuya ulaşır. Boş dizge imleci de ilk sayfa değil, bir imleç sayılır.
  sunucuya ulaşır. Boş dizge imleci de ilk sayfa değil, bir imleç sayılır.
  sayfa.
- `resources/read` URI anahtarıyla kaynak sonuçlarını.

Şunu ileten bir çağrı `meta` her zaman sunucuya ulaşır ve ardından
önbelleğe alınmış girdiyi değiştirir.

### MRTR yeniden denemesini asla önbelleğe almayın

Bir [çok turlu alışveriş](../../03-GettingStarted/18-multi-round-trip/README.md)
isteği şu yanıtla karşılar: `resultType: "input_required"`, ardından istemci yeniden dener
ile `inputResponses` ve `requestState`. Belirtim, ara
sonuçların `resultType: "input_required"` önbelleğe alınamayacağını ve hiçbir
önbelleğe alma ipucu taşımadığını söyler. Ayrıca, çok turlu istekler mekanizmasıyla yeniden denenmiş bir isteğin ürettiği sonuçların, yani
taşıyan isteklerin
`inputResponses` ya da `requestState`—**ÖNBELLEĞE ALINMAMASI** gerektiğini belirtir; çünkü bunlar önbellek anahtarında yer almayan
girdilere bağlıdır.

`report://export` bunun nedenini gösterir. Nihai sonucu `ttlMs: 30000` ve
`cacheScope: "private"`taşır, ancak metin kullanıcının seçtiği biçime bağlıdır.
İstemci bunu yalnızca URI anahtarıyla önbelleğe alsaydı, sonraki okuma yeniden sormadan önceki yanıtı kullanırdı.
önceki yanıtı yeniden kullanırdı.

Python SDK istemcisi bu kuralı sizin yerinize uygular. Bir sonucun
ulaştığı `input_required`çağrıları asla önbelleğe almaz; ayrıca
`input_responses` veya `request_state` ile başlattığınız çağrılar, önbelleği okumadan ya da yazmadan her zaman sunucuya ulaşır.
önbelleği okumadan ya da yazmadan her zaman sunucuya ulaşır. Her tur gerçek bir istek sayılır:
ile yapılan iki okuma `report://export` sunucuya dört kez ulaşır.

### Önbellek modu seçme

Önbelleğe alınabilen her çağrı bir `cache_mode`:

| `cache_mode` | Önbelleği okur mu? | Önbelleğe yazar mı? | Ne zaman kullanılır |
| --- | --- | --- | --- |
| `"use"` (varsayılan) | Evet | Evet | Normal okumalar. |
| `"refresh"` | Hayır | Evet | Verilerin değiştiğini bildiğinizde; örneğin kendi yazma işleminizden sonra. |
| `"bypass"` | Hayır | Hayır | Önbelleği bozmadan tek seferlik güncel bir yanıt gerektiğinde. |

### Girdiler atıldığında

Bir girdinin eski hale gelmesinin tek yolu TTL'nin dolması değildir. İstemci ayrıca şunları da atar:

- Bir devam imleci döndüğünde listenin ilk sayfasını `-32602`
  (`Invalid Params`). Belirtim, bir imleç
  geçersiz hale gelirse istemcinin **GEREKİR** önbelleğe alınmış tüm sayfaları atması ve
  baştan yeniden getirmesi.
- Eşleşen bir değişiklik olayı
  `subscriptions/listen` akışta geldiğinde listeyi veya kaynağı.
  [Abonelikler dersi](../../03-GettingStarted/19-subscriptions/README.md)
  akışın kendisini gösterir.

### Değişiklik bildirimi üzerine geçersiz kılma

Belirtim, önbelleğe alınmış bir yanıt hâlâ güncelse ilgili bir bildirim alındığında, bildirimin
önbelleğe alınmış yanıtı **geçersiz kıldığını** ve
hemen eski sayılması gerektiğini söyler. `2026-07-28`içinde
değişiklik bildirimleri bir `subscriptions/listen` akış üzerinden gelir; bu nedenle bunları yalnızca bir
bloğu açıkken `client.listen(...)` alırsınız.

Python SDK'sında bu geçersiz kılma işlemi **otomatiktir**. . Herhangi bir
atılma kodu yazmanız gerekmez. Bir dinleme akışı açıkken istemci, döngünüz olayı almadan önce eşleşen girdileri atar:
döngünüz olayı almadan önce eşleşen girdileri atar:

| Olay | SDK'nın attığı girdiler |
| --- | --- |
| Araçlar listesi değişti | Önbelleğe alınmış `tools/list` ilk sayfa. |
| İstemler listesi değişti | Önbelleğe alınmış `prompts/list` ilk sayfa. |
| Kaynaklar listesi değişti | Önbelleğe alınmış `resources/list` ve `resources/templates/list` ilk sayfalar. Liste değişikliği `resources/read` girdilerini atmaz. |
| Kaynak güncellendi | Önbelleğe alınmış `resources/read` yalnızca o URI'ye ait girdi. |

Böylece olaydan sonraki ilk okuma sunucuya tam bir kez ulaşır; ondan sonraki okuma yeniden önbellekten karşılanır. Değişikliği başka bir yolla,
örneğin bir webhook aracılığıyla öğrenirseniz,
sonraki okumada kendiniz `cache_mode="refresh"` geçirin.

`build_server(bus=...)` bir `subscriptions/listen` işleyiciyi
bellek içi olay veriyoluna bağlar; böylece testler, bir girdi hâlâ güncelse değişiklik yayımlayabilir.
değişiklik yayımlayabilir.

## Bir önbellek deposunu güvenle paylaşma

Bir depo paylaşan ağ geçidi veya çok kullanıcılı bir sunucu, **yetkilendirme
bağlamlarını**, yalnızca kullanıcılara göre değil, birbirinden ayırmalıdır. Aynı öznenin farklı kapsamları,
kiracıları, kimlik bilgileri veya etkin izinleri olabilir. Belirtim, özel
önbelleklerin **paylaşılmaması** gerektiğini; buna farklı erişim belirteçlerinin de dahil olduğunu söyler.
farklı erişim belirteçlerinin de dahil olduğunu söyler.

Şu `AuthorizationContext` yardımcı işlev [client.py](../../../../04-PracticalImplementation/caching/client.py) bir bölüm oluşturur
veren, özne, kiracı, hedef kitle, etkin kapsamlar, kimlik bilgisi
kimliği ve yetkilendirme ilkesi sürümünden. Kapsamları alanları karma işlemine sokmadan önce sıralar
; böylece kapsamların sırası bölümü değiştirmez.

Bu çalıştırılabilir yapılandırma örneğinde **test fikstürleri**, gerçek kimlik doğrulama değil,
kullanılır. Bir uygulamada her alanı, kimlik bilgisini doğruladıktan ve etkin izinleri çözdükten sonra güvenilir kimlik doğrulama ve yetkilendirme ara yazılımından doldurun:
uygulamada her alanı, kimlik bilgisini doğruladıktan ve etkin izinleri çözdükten sonra güvenilir kimlik doğrulama ve yetkilendirme ara yazılımından doldurun:
etkin izinleri:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` özel bir depoyla birlikte kullanılması zorunludur. Yalnızca sorumlu
  kimliğini kullanmayın ve `clientInfo`, bir araç bağımsız değişkenine veya doğrulanmamış belirteç iddialarına güvenerek
  bunu seçmeyin. Alanları karma işleminden geçirmek kimlik bilgilerini doğrulamaz veya izin vermez.
- `credential_id` güvenilir ara yazılımın
  doğrulanmış tek bir kimlik bilgisine atadığı opak bir tanımlayıcıdır. Özne
  ve kapsamlar değişmese bile belirteç yenilendiğinde bunu değiştirin. Taşıyıcı belirteçleri önbellek anahtarlarına veya günlüklere koymayın.
- `policy_revision` yeni bir belirteç olmadan izin iptali gibi etkin yetkilendirme değişikliklerinde değişir. Bu örnekte kapsam tabanlı bir
  ilke kullanılır; ilkenizin bağlı olduğu ek rolleri veya iddiaları da ekleyin ya da
  eşdeğer bağlamları güvenilir biçimde belirleyemiyorsanız önbelleğin yeniden kullanımını devre dışı bırakın.
  eşdeğer bağlamları güvenilir biçimde belirleyemiyorsanız önbelleğin yeniden kullanımını devre dışı bırakın.
- Yeni bir `Client` oluşturun; yeni bölümle birlikte, **bu alanlardan** herhangi biri
  değiştiğinde; aynı özne için kapsamların azaltılması da buna dahildir.
  Yetkilendirme değişikliğinden sonra eski istemciyi yeniden kullanmayın.
- `target_id` sunucuyu tanımlar. Özel bir depoyla birlikte kullanıldığında gereklidir;
  sunucu bir URL değilse, örneğin stdio alt süreciyse.

Önbelleğe alınmış özel verileri aramadan önce kimlik doğrulaması yapın ve yetkilendirin. TTL
bir kimlik bilgisinin geçerlilik süresini uzatmaz ve `cacheScope` yerine geçmez
kaynak başına erişim denetimlerinin. Bu laboratuvarın profil metni ve bağlam değerleri
test verileridir; laboratuvar bir belirteç doğrulayıcısı veya izin hizmeti uygulamaz.

> [!WARNING]
> `share_public=True` sunucunun `"public"` olarak işaretlediği girdileri, bunu etkinleştiren her
> bölüme sunar. Bunu yalnızca sonuçlarını doğru etiketleyeceğine güvendiğiniz
> sunucular için etkinleştirin. Yanlış etiketlenmiş özel bir sonuç
> kullanıcılar arasında sızabilir. Bu ayar ne olursa olsun özel girdiler asla paylaşılmaz.

## Sunucuya ulaşan istekleri sayma

Yalnızca istemci durumunu inceleyen bir önbellek testi, istemci hâlâ sunucuyu
çağırırken veya bir çağıranın verilerini başka birine sunarken başarılı olabilir. Laboratuvarın
sunucusu, işleyicilerinin aldığı her isteği `(method, cursor or
URI)` çiftler olarak `Counters.requests`kaydeder. TypeScript bağlantı noktası da aynı kaydı
içinde `RequestLog`tutar. Her test bu kaydı doğrular ve TTL'nin dolmasını beklemek yerine
bir test saati kullanır.

| Senaryo | Sunucuya ulaşan istekler | Python testi | TypeScript testi |
| --- | --- | --- | --- |
| Soğuk okuma | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| TTL içinde sıcak okuma | 0 ek istek | Aynı test | Aynı test |
| Süresi dolmuş okuma | Sonraki okumada 1 ek istek. Sürenin dolması tek başına istek göndermez. | Aynı test | Aynı test |
| Farklı imleçler | İlk sayfa için 1, ardından yinelenen bir imleç olsa bile her devam çağrısı için 1 | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Boş imleç `""` | İmleç olarak gönderilen 1 istek. Önbelleğe alınmış ilk sayfa sunulmaz. | Aynı Python testi ve [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Paylaşılan depoda çağıran değişikliği | Özel profil için yetkilendirme bağlamı başına 1; yani iki çağıran için 2. Çağıranlardan hiçbiri diğerinin girdisini görmez. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Liste hâlâ güncelse kaynaklar listesi değişti | Bir kez 1 ek istek; sonraki okumalar yeniden sıcak olur ve okuma girdileri önbellekte kalır. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Kaynak güncellendi | Yalnızca bu URI için 1 ek istek | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| MRTR değişimi veya önceden başlatılmış yeniden deneme | Her turda, her seferinde: tamamlanan okuma başına 2, önceden başlatılmış yeniden deneme başına 1 | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Bu [TypeScript bağlantı noktası](typescript/README.md) sayılarda görebileceğiniz birkaç farklılığa
sahiptir. İmleçsiz bir
`listResources()` çağrıda istemcisi tüm sayfaları dolaşır ve birleştirilmiş listeyi önbelleğe alır; bu nedenle soğuk bir liste iki
istek gönderir. Önbelleğe alınmış sayfaları `-32602`üzerinde kaldırmaz; bu nedenle laboratuvar onları kendisi yeniler.
İstemcisi ayrıca `readResource()` üzerinden ulaşılan bir sonucu da önbelleğe alır;
`input_required`bu nedenle TypeScript laboratuvarı MRTR turlarını önbelleğin dışında yürütür.

### İstem öneki kararlılığını ayrıca ölçün

Katalog önbelleği isabeti bir MCP isteğini tasarruf ettirir. Bir model sağlayıcısının istem önbelleği
başka bir şeyi tasarruf ettirir: yalnızca istemin başlangıcı öncekiyle
bayt bayt aynı olduğunda yapılan işi yeniden kullanır. Bunlar farklı iki sayıdır; bu yüzden
ayrı ayrı ölçün.

[client.py](../../../../04-PracticalImplementation/caching/client.py) bir model istemi için kataloğu
`catalog_prompt_prefix()`ile işler. Sunucunun sırasını korur ve
her getirmede değişen her şeyi dışarıda bırakır. Beş model turunda (soğuk, sıcak, süresi dolmuş,
liste değişikliğinden sonra ve ardından yeniden sıcak),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
her iki sayıyı da kaydeder:

| Ölçüm | Beş turdaki sonuç | Nedeni |
| --- | --- | --- |
| Katalog önbelleği isabet oranı | İlk sayfa okumalarının 5'te 2'si | Sürenin dolması ve liste değişikliği yeniden getirmeyi zorunlu kılar. |
| Kararlı istem öneki | 1 farklı önek | Katalog içeriği değişmediği için yeniden getirme aynı baytları üretir. |
| Getirme zaman damgalı önek | 5 farklı önek | Tek bir değişken değer, önbellek isabetinde bile istem önbelleğinin yeniden kullanımını bozar. |

Düşük bir katalog isabet oranının istem önbelleği kullanımını mutlaka azaltması gerekmez;
yüksek bir isabet oranı da bunu garanti etmez. Uygulama: modele sunulan metni
yalnızca katalog içeriğinden, sabit bir sırayla oluşturun; zaman damgalarını ve istek
kimliklerini istem önekinin dışında tutun. İstem önbelleğe alma model sağlayıcısına aittir,
MCP'ye değil; bu laboratuvar bir modeli çağırmaz veya sağlayıcının önbelleğini ölçmez.

### Yalıtım testinin başarısız olabileceğini kanıtlayın

Uygulama: bir yalıtım testi yazdıktan sonra koruduğu kodu bozun ve
testin beklediğiniz nedenle başarısız olduğunu doğrulayın.
[client.py](../../../../04-PracticalImplementation/caching/client.py)içinde `cache_partition()` her
bağlam için aynı dizgeyi döndürecek şekilde değiştirin, ardından şunu çalıştırın:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Bob artık Alice'in önbelleğe alınmış profilini alır ve test başarısız olur. Çıktıda
şu yer alır:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Devam etmeden önce değişikliği geri alın ve testi yeniden çalıştırın. Sabit bir bölümle
hâlâ başarılı olan bir test, çağıranların birbirinden ayrı tutulduğunu kanıtlamaz.

## Davranışı doğrulayın

Bu [önbellekleme testleri](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) bu sunucuya karşı gerçek SDK
istemcilerini çalıştırır. Beklemek yerine bir test saati kullanırlar. Şunları
doğrularlar:

- Liste ipucuna, tam olarak `ttlMs` geçene kadar uyulur; ardından liste yeniden getirilir.
- Devam sayfaları her zaman sunucuya ulaşır ve eski bir imleç önbelleğe alınmış
  ilk sayfayı geçersiz kılar.
- `ttlMs: 0`, `refresh`ve `bypass` yukarıdaki tabloda açıklandığı gibi davranır.
- Paylaşılan bir depoda ikinci bir asıl, özel sonuçları yeniden getirir. Her iki istemcide de
  `share_public` etkinleştirildiğinde genel sonuçlar yeniden kullanılır, ancak
  özel sonuçlar kullanılmaz.
- Aynı konu, özel bir girdiyi yalnızca aynı yetkilendirme bağlamıyla yeniden kullanır.
  Azaltılmış kapsamlar, yenilenmiş bir kimlik bilgisi, değişen bir ilke revizyonu
  veya farklı bir kiracı, `share_public=True`.
- ile bile her seferinde yeni bir okuma gerektirir.
  Soğuk, sıcak ve süresi dolmuş okumalar, farklı imleçler, çağıran değişikliği, liste
  [değişikliği, kaynak güncellemesi ve MRTR turları, istek sayısı tablosundaki](#count-the-requests-that-reach-the-server).
- tam istek sayılarını gönderir.
  İstem öneki kararlılığı, katalog önbelleği isabet oranından ayrı ölçülür:
- beş turda tek bir önek, bunlardan yalnızca ikisi önbellek isabeti olsa da.

Belgelenen istemci, daha önce gösterilen çıktıyı yazdırır. [Sayfalama testleri](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) şunları
doğrular: boş bir imleç ile hiç belirtilmeyen bir imleç ayrı ayrı ele alınır.

Bu dizinden Python test paketini çalıştırın:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Aynı senaryoları TypeScript'te çalıştırmak için
[TypeScript bağlantı noktası](typescript/README.md).

## Öğrenmeye devam edin

**Kontrol edin:** Bir sunucu `ttlMs: 300000` yanıtını `tools/list`döndürür. İstemciniz
beş dakikada bir `tools/list` çağrı yapmalı mı? Hayır. TTL, istemcideki kopyanın ne kadar
süre güncel kalacağını belirtir. Listeye bir sonraki ihtiyaç duyduğunuzda kopya eskiyse
yeniden getirin.

Ardından, yoklamanın yerini değişiklik olaylarının nasıl aldığını
[abonelikler dersinde](../../03-GettingStarted/19-subscriptions/README.md)öğrenin veya
şuraya [geri dönün: uygulamalı uygulama](../README.md).

## Kaynak bilgileri

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`ve `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` ve `@modelcontextprotocol/server@2.4.0`
  için [TypeScript bağlantı noktası](typescript/README.md).
- [Önbelleğe alma belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ve [2026-07-28 değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Sayfalama belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->