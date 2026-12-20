# Durumsuz istekler ve açık tanıtıcılar

Bu ders şu hedefi ele alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sunucu A'da bir sepet oluşturun, ardından sunucu B'de bir belge ekleyin. Sıradan bir
round-robin ağ geçidi, yapışkan yönlendirme olmadan istekleri sırayla yönlendirir. Sepet
protokol oturumu değil, uygulama verisidir.

## Öğrenme hedefleri

- STDIO üzerinden bir sunucuyu keşfedin ve desteklenen bir protokol sürümünü seçin.
- Bağımsız istek meta verileri ve eşleşen HTTP yönlendirme başlıkları gönderin.
- Çağrılar arasında sunucu tarafından oluşturulan bir tanıtıcı aktarın ve her kullanım için yetkilendirme yapın.
- Roots yerine izin verilenler listesindeki bir belge bağımsız değişkenini kullanın.
- Gözlemleyin `resultType`, özel önbellek ipuçlarını ve sürüm hatalarını ağ üzerinde inceleyin.

## Ön koşullar

Şu bölümü tamamlayın: [ilk sunucunuz](../01-first-server/README.md) ve
[ilk istemciniz](../02-client/README.md). Yerel uygulamalardan birini seçin:

| Dil | Çalışma zamanı | Sabitlenmiş SDK | Yönergeler |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python çözümü](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modüler paketler 2.4.0; Node adaptörü 2.1.2 | [TypeScript çözümü](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` ve ASP.NET Core tümleştirmesi 2.4.1 | [C# çözümü](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (modern API) | [Java çözümü](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust çözümü](solution/rust/README.md) |

Bulut kaynaklarına, model API'sine veya özel kimlik bilgilerine gerek yoktur. İlk
destekleyici kararlı SDK sürümleri şu belgede açıklanmıştır:
[destek tabanı tablosu](../../working/mcp-2026-07-28-migration.md#sdk-support).
Bu örnekler, bu taban sürümlere düşürmek yerine depodaki daha yeni hedef sürümleri sabitler. Beş sunucunun tümü aynı
ve `test_protocol.py` denetimlerini geçer. Java ve Rust bağlantı noktaları yalnızca temel
`test_transcript.py` alışverişi kapsar: keşif, istek başına
, sıralı `_meta`, `-32022`ve sepet tanıtıcısı. README dosyalarında kapsamadıkları konular listelenmiştir. `tools/list`,
README dosyalarında kapsamadıkları konular listelenmiştir.

## Alıştırmayı çalıştırın

Seçtiğiniz çözüm klasöründeki kurulum yönergelerini izleyin. Önce istemciyi çalıştırın:
istemci, uyumluluğun bir paket sürümüyle sabitlendiğini varsaymak yerine gerçek bir STDIO sunucusu başlatır ve keşif yoklaması yapar. HTTP kipinde sunucuyu bir terminalde başlatın
ve istemciyi başka bir terminalde çalıştırın
ile `--url http://127.0.0.1:8017/mcp` diğerinde.

HTTP programı, tek bir işlemde iki bağımsız MCP dinleyicisi ve bir ağ geçidi başlatır. Her iki dinleyici de sınırlandırılmış bir uygulama deposunu paylaşır. Program şunu yazdırır:
İstemci bir sepet oluşturur ve öngörülemeyen değerini şuraya aktarır:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

İstemci bir sepet oluşturur ve öngörülemeyen değerini şuraya aktarır: `basket_id` şuraya
`add_document` ile `document: "guide"`. Çıktıda şunlar bulunur: `guide`; Python ayrıca
yazdırır `Created on A; continued on B` (sıralama tersine çevrilebilir).
Protokol testleri, her dilde oluşturma ve devam etme isteklerinin farklı
replikalara ulaştığını doğrular.

Her HTTP isteği şunu taşır: `Mcp-Method`, `MCP-Protocol-Version`, ayrıca
`tools/call`, `Mcp-Name`için. Ağ geçidi bu başlıkları korur; SDK bunları JSON-RPC zarfıyla karşılaştırır.
Meta veriler protokol sürümünü, istemci yeteneklerini ve istemci bilgilerini içerir; her
çağrıda **tüm** çağrı.

## Önemli sınırlar

> [!WARNING]
> Herkese açık dizeler `Bearer local-alice` ve `Bearer local-bob` öğretim amaçlı
> kimliklerdir; üretim kimlik doğrulaması değildir. Bunları bilen herhangi bir yerel kullanıcı her iki kimliğe de bürünebilir. Tüm dinleyiciler loopback adresine bağlanır, Host'u sınırlar
> ve yalnızca
> başlıklarını kabul eder; `http` için `localhost` veya `127.0.0.1`.
> Boş, hatalı biçimlendirilmiş ve diğer Origin değerleri reddedilir. Bu uç noktaları dışarıya açmayın veya tünellemeyin.
> Bu uç noktaları dışarıya açmayın veya tünellemeyin.

STDIO işlem sınırı sabit kimliği sağlar: `local-process`.
Ne `clientInfo` ne de bir araç bağımsız değişkeni kimlik belirler. Bilinmeyen bir
HTTP öğretim kimlik bilgisi, SDK işleyicisinden önce reddedilir.

Bir sepet oluşturucusuna aittir, beş dakika sonra süresi dolar ve yalnızca izin verilenler listesindeki belge anahtarlarını içerir. Başka bir kimlik bu sepeti kullanamaz. Şunu
bir hak talebi bileti olarak düşünün; başkasının sepetinin anahtarı olarak değil:
`basket_id` sunucuya hangi sepeti kastettiğinizi bildirir, ancak onu kullanma izninizin kanıtı değildir. Sunucu, her çağrıda arayanın kimliğini sepetin sahibiyle karşılaştırır.
Sunucu, her çağrıda arayanın kimliğini sepetin sahibiyle karşılaştırır.
Sunucu, her çağrıda arayanın kimliğini sepetin sahibiyle karşılaştırır.
`../private.txt`
açılacak bir yol değil, bilinmeyen bir anahtardır. Bir eklemeyi yinelemek kopyalar oluşturmaz. Depo en fazla 100 etkin sepet tutar ve yeniden başlatıldığında silinir.
Depo en fazla 100 etkin sepet tutar ve yeniden başlatıldığında silinir.

Bu, **değildir** dağıtık kalıcılık örneği: ayrı işlemler için atomik yetkilendirme ve güncellemeler içeren ortak bir veritabanı gerekir. Tanıtıcı oluşturma
idempotent değildir; yanıtın belirsiz olduğu durumlarda körü körüne yeniden denemeyin.
idempotent değildir; yanıtın belirsiz olduğu durumlarda körü körüne yeniden denemeyin.

## Uyumluluğu, önbelleğe almayı ve hataları gözlemleyin

Normal sonuçlar şunları içerir: `resultType: "complete"`. Keşif/liste sonuçları şunları gösterir:
SDK önbellek ipuçları; bu alıştırma araç listelerini şu değerde tutar: `ttlMs: 0`,
`cacheScope: "private"`. Önbellek uygulamaz veya önbellek isabeti
yalıtımı sağladığını iddia etmez. Yöntem adı eşleşiyor diye arayana özel önbelleğe alınmış verileri asla paylaşmayın.
Yöntem adı eşleşiyor diye arayana özel önbelleğe alınmış verileri asla paylaşmayın.

Testler, yeni bir STDIO işleminde desteklenmeyen bir sürüm gönderir ve
`-32022`bekler; ardından sürüm reddinden sonra geçerli bir HTTP isteğini gösterir.
Python istemcisi bu salt okunur kurtarma işlemini doğrudan da gösterir.
TypeScript otomatik anlaşması yalnızca şuna izin verir: `2026-07-28`; C# bu sürümü sabitler.
Hiçbiri sessizce eski el sıkışma yöntemine geri dönmez.

Aynı testler kararlı araç sıralamasını, eksik meta verileri (`-32602`),
eşleşmeyen adlandırılmış başlıkları (`-32020`), özel sahipliği, izin verilmeyen belge anahtarlarını
yinelenen eklemeleri ve gerçek SDK istemcilerinin HTTP meta verilerini de denetler. Şeffaf bir test kaydedicisi gerçek SDK sunucularına iletir; sahte bir MCP sunucusunun yerini almaz. Ayrı parçalı istekler kaydedici olmadan doğrudan ağ geçidinden geçer. İsteği arabelleğe alırken TypeScript ağ geçidi, bir sonraki atlamanın
çerçevelemesini
sağlamak için gelen çerçeveleme başlıklarını kaldırır.
İsteği arabelleğe alırken TypeScript ağ geçidi, bir sonraki atlamanın
çerçevelemesini `fetch` sağlamak için gelen çerçeveleme başlıklarını kaldırır.

## Inspector ve kaynak kökeni

Dil README dosyasındaki Inspector 2.18.0 komutlarını kullanın. Modern kipi
açıkça seçin: Inspector'ın varsayılanı eski kiptir. `tools/list` şunu göstermelidir:
`create_basket` ve `add_document`; `tools/call create_basket` bir tanıtıcı döndürür.
Bir Inspector komutu yeni bir STDIO işlemi başlatır; bu nedenle tanıtıcı ayrı CLI çağrıları arasında kalıcı olmaz. Bu akış için SDK istemcisini veya testleri kullanın.
Bu akış için SDK istemcisini veya testleri kullanın.

Temel alınan API kaynakları:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` ve
  `src/mcp/server/mcpserver/server.py`
  ([sürüm](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([kaynağı](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([kaynağı](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Şunlara bakın: [sürüm oluşturma kuralları](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
ve [kullanımdan kaldırılan özellikler kaydı](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Kaydedilmiş çalıştırmalar ve sınırlamalar şurada yer alır: [geçiş raporu](../../working/mcp-2026-07-28-migration.md).

## Sırada ne var?

Şununla devam edin: [çok turlu kullanıcı girdisi](../18-multi-round-trip/README.md),
şuraya dönün: [modül öğrenme yolu](../README.md#your-learning-path), ya da şunu inceleyin:
[doğrudan sağlayıcı istemcileri](../03-llm-client/README.md) model tümleştirmesi için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->