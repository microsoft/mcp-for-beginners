# TypeScript'te katalog önbelleğe alma

> Bu dersin hedefi [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu [önbelleğe alma dersinin](../README.md) aynı kataloğu
TypeScript SDK'sıyla sunar. Testleri, her birinde sunucuya ulaşan istekleri sayar
şu tablodaki
[istek sayısı tablosu](../README.md#count-the-requests-that-reach-the-server),
bu yüzden önce Python dersini tamamlayın.

## Ön koşullar ve kurulum

Node.js 26.14.0 kullanın. Bu dizinde:

```powershell
npm ci
npm run build
```

Modüler istemci, sunucu ve core paketleri 2.4.0'a, Zod ise
4.6.7, `@types/node` 26.0.0'a, TypeScript ise 6.0.3'e sabitlenmiştir.

Bu `cross-spawn` override, upstream 7.1.1 sürüm commit'ini sabitler
`f408280b07671b1c24d22c7282259016da80403a`, depo kuralına uygun olarak
yamalanmış Windows süreç başlatma bağımlılığı için. npm,
lockfile arşivinin bütünlüğünü doğrular; TLS atlatması gerekmez.

## Çalıştırın

```powershell
npm run client
```

İstemci, sunucuyu stdio üzerinden başlatır ve her okumanın döndürdüğünü yazdırır.
Python dersinde olduğu gibi, yinelenen bir yanıt numarası istemcinin
bu okumayı önbelleğinden sunduğu anlamına gelir:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Gerçek çıktı daha fazla satıra bölünerek girintilenmiştir. Her rapor okuması iki
istek alır: bir `input_required` tur, ardından yanıtı taşıyan bir yeniden deneme.
İkisi de önbelleğe alınmaz, bu nedenle numaralar atlar.

`npm start` stdio üzerinden herhangi bir MCP istemcisine aynı kataloğu sunar.

## Dosyaları tanıyın

| Dosya | Ne işe yarar |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Katalog sunucusu, bir `RequestLog` sunucuya ulaşan her isteğin sayacı ve fixture taşıyıcı belirteçlerinin arkasındaki süreç içi Streamable HTTP uç noktası. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` yetkilendirme bağlamı için, `createCatalogClient()`ve `readWithInput()` MRTR turları için. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ve [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Yukarıdaki stdio demosu. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Her istek sayısı senaryosu için bir test. |

Sunucu, düşük seviyeli `Server` kataloğun kendi
sayfalarını denetlemesi nedeniyle kullanır. Liste ipucunu sunucu genelinde `cacheHints` ile ayarlar ve
`ttlMs` ile `cacheScope` her okumada, Python sunucusunda olduğu gibi, döndürür.

`createCatalogClient()` sabitler `2026-07-28`, aktarır `cachePartition` ve bir
isteğe bağlı paylaşılan `responseCacheStore`ile MRTR otomatik tamamlamasını kapatır.
Sonraki bölüm bunun nedenini açıklıyor.

## TypeScript istemcisinin önbelleğe alma biçimi

TypeScript istemcisi varsayılan olarak önbelleğe alır ve her istemci için özel
bir bellek içi depo kullanır. Python istemcisinden, testlerin görünür kıldığı şekillerde ayrılır:

| Davranış | Python `mcp` 2.3.0 | TypeScript istemcisi 2.4.0 |
| --- | --- | --- |
| İmleçsiz listeleme | Yalnızca ilk sayfayı önbelleğe alır. | Her sayfada ilerler ve birleştirilmiş sonucu ilk sayfanın ipuçları altında önbelleğe alır. Soğuk bir listeleme burada iki istek gönderir. |
| İmleçli listeleme, şunları içerir: `""` | Her zaman sunucuya ulaşır. Bir `-32602` hatası, önbelleğe alınmış ilk sayfayı siler. | Her zaman sunucuya ulaşır. Bir `-32602` hatası hiçbir şeyi silmez; bu nedenle laboratuvarın yeniden `cacheMode: 'refresh'` başlaması gerekir. |
| Özel bölümleme | `CacheConfig(partition=...)` | Şu `cachePartition` seçeneği. |
| Saat | `CacheConfig(clock=...)` | `Date.now`, istemciyi oluşturduğunuzda okunur. Testler önce `Date` öğesini taklit eder. |
| Bir `subscriptions/listen` akışındaki liste değişikliği veya kaynak güncellemesi | SDK, girdiyi otomatik olarak siler. | SDK, girdiyi otomatik olarak siler. |
| Şunun üzerinden ulaşılan bir sonuç `input_required`veya önceden hazırlanmış bir yeniden deneme | Asla önbelleğe alınmaz. | `readResource()` otomatik tamamlanan bir alışverişin son sonucunu yalnızca URI'yi anahtar olarak kullanarak önbelleğe alır ve bu girdiyi daha sonra yapılan önceden hazırlanmış bir yeniden denemeye sunar. |

Belirtim, yanıtı taşıyan bir yeniden denemeden gelen sonuçların `inputResponses` veya
`requestState` **KESİNLİKLE** önbelleğe ALINMAMASI gerektiğini belirtir. Ayrıca istemcilerin **KESİNLİKLE** sunmaması gerektiğini
önbelleğe alınmış bir yanıtın yöntemi veya parametreleri, onu üreten
istekten farklı olan bir istek için. Son satır her iki kuralı da ihlal eder. Canary testi
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` bunu kanıtlar: önceden hazırlanmış bir `json` yeniden deneme, önbelleğe alınmış `csv` raporu alır.

Bu nedenle laboratuvar istemcisi `inputRequired: { autoFulfill: false }`olarak ayarlar. Ardından
`readResource()` bir `input_required` sonucunu
`UNSUPPORTED_RESULT_TYPE`ile reddeder ve `readWithInput()` her turu
`client.request()`üzerinden yürütür; bu, yanıt önbelleğini hiçbir zaman okumaz veya yazmaz. Eğer
SDK yükseltmesinden sonra canary testi başarısız olmaya başlarsa, bu korumayı
kaldırmadan önce sürüm notlarını kontrol edin.

Belirtim, her sayfayı bağımsız olarak önbelleğe alınabilir bir yanıt olarak tanımlar.
Birleştirilmiş sonuç SDK'nın tasarım tercihidir; burada güvenli kalmasının nedeni
sunucunun her sayfaya aynı `cacheScope` uygulamasıdır; belirtim de bunu
gerektirir.

## Doğrulayın

```powershell
npm test
```

Şunları bekleyin: `pass 8` ve `fail 0`. Testler sunucuyu süreç içinde
özel bir `fetch`ile çalıştırır; dolayısıyla hiçbir port dinlemede olmaz. Kullanılan
fixture belirteçleri `Bearer local-alice` ve `Bearer local-bob` yerine geçer
doğrulanmış kimlik bilgileri değildir; gerçek kimlik doğrulama sağlamazlar.

Alıştırma olarak, `cachePartition()` sabit bir değer döndürecek şekilde değiştirin ve
testleri yeniden çalıştırın. İstemci değiştirme testi başarısız olur, çünkü Bob'a Alice'in
önbelleğe alınmış profili sunulur:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Devam etmeden önce özeti geri yükleyin.

## Kaynak kökeni

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ve
  `ClientResponseCache` yayımlanan `dist` pakette.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ve `acceptedContent()`.
- [Önbelleğe alma belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ve [sayfalama belirtimi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->