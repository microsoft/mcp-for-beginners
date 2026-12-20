# TypeScript'te ağ geçidi politikası

> Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu [Python fixture'ının](../python/README.md) modüler
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` ve
`@modelcontextprotocol/server`). Yalnızca testleri vardır; anlatımlı bir
betiği yoktur. Önce [dersin genel bakışını](../../README.md) okuyun.

## Önkoşullar ve kurulum

Node.js 26.14.0 kullanın. Bu dizinde:

```powershell
npm ci
```

`npm ci` içindeki tam sürümleri yükler `package-lock.json`. SDK paketleri
2.4.0 sürümüne sabitlenmiştir. Laboratuvar ayrıca `jose` laboratuvar belirteçlerini imzalamak ve doğrulamak için
ve `zod` araç girdi şemaları için kullanır.

## Doğrulama

```powershell
npm test
npm run build
```

27 testin geçmesini bekleyin: özetinde `tests 27`, `pass 27`, ve
`fail 0`. `npm run build`
kaynakları ve testleri katı modda tür denetiminden geçirir ve yazar `dist/`.

Testler çevrimdışıdır. Yalnızca ağ geçidi bir loopback bağlantı noktasını dinler; bu bağlantı noktasını
işletim sistemi seçer. Ağ geçidi MCP sunucusunu ve sağlayıcı stub'ını
işlem içinde çağırır; bu nedenle bu bağlantı noktasında ayrı bir sunucu veya sağlayıcı dinleyicisi yoktur.

| Test grubu | Ölçüt |
| --- | --- |
| "yönlendirme başlıkları gövdeyle eşleşmelidir" | `Mcp-Method`, `Mcp-Name`, ve protokol sürümü gövdeyle eşleşmelidir; `tools/list` olmadan `Mcp-Name` geçer. |
| "Mcp-Param-Region, açıklama eklenmiş bölge argümanını yansıtır" | SDK istemcisi `Region`; geçersiz açıklamalar ve başlık/gövde uyuşmazlıkları reddedilir. |
| "yetkilendirme başlıklardan değil, belirteçten gelir" | Yayıncı, hedef kitle ve süre sonu hataları (401) kapsam hatalarından ayrıdır (403); kimlik yalnızca belirteçten alınır. |
| "ek yetkilendirme" | Meydan okuma, izin, kapsamların birleşimi, bir yeniden deneme, ret, sınırlı yeniden denemeler ve RFC 9207 `iss`. |
| "W3C izleme bağlamı MCP geçişini aşar" | Aynı izleme kimliği, yeni span kimlikleri, korunan `tracestate`ve atılan hassas baggage. |
| "atılan bir yanıt, ikinci bir yan etki olmadan yeniden denenir" | Aynı işlem anahtarına sahip yeni bir istek kimliği tek bir rezervasyon oluşturur. |

Dersin [Davranışı doğrula](../../README.md#verify-the-behavior) tablosu
her test adını ilgili ölçütle eşleştirir.

## Dosyalar

| Dosya | İçeriği |
| --- | --- |
| `src/gateway.ts` | Politika ağ geçidi, `startStack()`ve atılan yanıt hatası. |
| `src/mcpParams.ts` | `x-mcp-header` tarama, `Mcp-Param-*` kodlama ve başlık/gövde doğrulaması. |
| `src/server.ts` | `McpServer` ile `get_forecast` ve `book_slot`, idempotent `BookingStore`ve `ProviderStub`. |
| `src/client.ts` | `HostClient`: başlık yansıtma, sınırlı ek yetkilendirme, izleme bağlamı ve güvenli yeniden denemeler. |
| `src/tokens.ts` | Laboratuvar yayıncısı: HS256 belirteçleri, kapsam hiyerarşisi, izin ve `iss`. |
| `src/tracing.ts` | W3C `traceparent` ayrıştırma, baggage filtreleme ve bellekte tutulan span günlüğü. |
| `test/gateway.test.ts` | 27 `node:test` testleri şu komutla çalıştırılır `tsx`. |

## Python fixture'ından farklılıklar

- TypeScript SDK 2.4.0, geçersiz bir açıklama için uyarı günlüğü yazar `x-mcp-header`
  ve aracı yine de kaydeder. Python ise hata verir `InvalidSignature`.
  Bu nedenle `src/mcpParams.ts` açıklamaları kendisi tarar ve ağ geçidi bu
  taramayı kullanır.
- SDK, yönlendirme başlığı denetimlerini kendi içinde tuttuğundan, `src/gateway.ts` denetler
  `Mcp-Method`, `Mcp-Name`ve protokol sürümünün kendisini.
- Yalnızca Python testleri şunları kapsar: `resources/read` URI denetimi, `Origin`
  ve GET isteklerinin reddedilmesi ile yeni anahtarla çift rezervasyon gösterimi. TypeScript
  ağ geçidi ayrıca `Origin` başlıkları ve POST dışındaki istekleri de reddeder, ancak
  bu yolları sınayan hiçbir TypeScript testi yoktur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->