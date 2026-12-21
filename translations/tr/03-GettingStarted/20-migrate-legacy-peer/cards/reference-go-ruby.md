# Go ve Ruby başvuru notları

> Bu dersin hedeflediği [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bunlar bir öğrenme yolu değil, başvuru notlarıdır. Kursta Go veya Ruby
çözümü yok; dolayısıyla burada ortak transkript üzerinde çalıştırılacak bir şey bulunmuyor. Her
not, geçiş yapan bir ekibin sorma eğiliminde olduğu bir soruyu yanıtlar ve yanıtı veren
sürüme bağlantı verir.

> [!NOTE]
> **DOĞRULANMADI:** Bu laboratuvar için ne Go ne de Ruby kuruldu veya çalıştırıldı. Aşağıdaki her
> ifade, bağlantı verilen etiketli kaynaktan ve sürüm
> notlarından alıntılanmış veya bu kaynaklar başka sözcüklerle aktarılmıştır.

## Go 1.9.0: durum bilgili HTTP fark ettirmeden daha eski sürüme geçiş yapar

Go SDK 1.9.0, hata düzeltmeleri ve sağlamlaştırma odaklı bir sürümdür. Sürümün
[sürüm notları](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
şöyle diyor: "yeni bir protokol sürümü eklemiyor: `2026-07-28` SDK'nın pazarlık ettiği en yeni sürüm olmaya devam ediyor
SDK'da 2026-07-28 desteği
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
eklendi ve bu sürüm kontrol edilmesi gereken ayarı belirtiyor:

> Akışa uygun HTTP aktarımı, istekleri yalnızca protokol sürümü
> `2026-07-28` olduğunda kabul eder `StreamableHTTPOptions.Stateless = true`. Eğer
> yeni protokolü HTTP üzerinden kullanıma sunmak istiyorsanız `Stateless = true`; eğer
> durum bilgili oturumları korumak istiyorsanız, istemcileriniz şu sürüme geri pazarlık yapar `2025-11-25`.

Alan `Stateless bool` üzerinde `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 sürümünde L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Yorumu, bunu oturumsuz MCP ile ilişkilendiriyor
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
Durumsuz modda işleyici yalnızca `POST`kabul eder ve `GET` ve `DELETE` değerlerini alır
`405 Method Not Allowed` (L157, L414-423).

**Bu laboratuvar açısından önemi.** Durum bilgili bir Go sunucusu, modern bir
istemciyi başarısızlığa uğratmaz. Yanıt verir ve istemci 2025-11-25 sürümünde kalır. Python SDK 2.3.0'da bu durum için bir yorum bile
bulunur: yanıt veren ancak `server/discover` ancak
güncel bir sürüm duyurmayan bir sunucu ("go-sdk'nin durum bilgili, akışa uygun varsayılanı bunu
yapar") geri dönüş `initialize` sürümüne (`mcp/client/_probe.py` L104-111). Bu,
bu laboratuvarın yakaladığı sessiz sürüm düşürme davranışıdır. Eğer `require_modern()` korumayı devreye alır. Bir
Go HTTP sunucusunu geçiriyorsanız, `Stateless = true` yalnızca derlemeyi değil, bir iz kaydını da kontrol edin;
derlemeyi de.

## Ruby 1.13.0: birden fazla süreç için abonelik veri yolu

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
takılabilir bir abonelik veri yolu ekliyor
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Çözdüğü
sorun ölçeklendirmeyle ilgili: bir `subscriptions/listen` akış, onu kabul eden
süreçte kalır; bu nedenle başka bir çalışan veya çoğaltma tarafından yayımlanan bir değişiklik
ona hiçbir zaman ulaşmaz. PR bunu, "modern yaşam döngüsünde süreçler arası durumun geriye kalan tek parçası"
olarak adlandırıyor.

- Akışa uygun HTTP aktarımına bir veri yolunu şu `subscription_bus:`
  anahtar sözcüğüyle aktarın
  ([`streamable_http_transport.rb` v1.13.0 sürümünde L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Şunlara yanıt vermesi gerekir: `publish` ve `subscribe`; aksi halde aktarım şu hatayı verir:
  `ArgumentError` (L380-382).
- Varsayılan `MCP::Server::SubscriptionBus` süreç içidir
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- abonelikler [kılavuzu](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis destekli bir veri yolunun taslağını sunuyor. SDK ile birlikte herhangi bir aracı bağdaştırıcısı gelmiyor.

**Python ile karşılaştırın.** Python'daki
[abonelikler dersi](../../19-subscriptions/README.md) şunu kullanıyor
`InMemorySubscriptionBus` ve yük dengeleyicinin arkasındaki çoğaltmaların şuna ihtiyaç duyduğunu belirtiyor:
paylaşılan bir yayımlama-abonelik hizmeti tarafından `SubscriptionBus` desteklenen bir yapı. Ruby PR'ı, Python'daki
ve TypeScript'teki `SubscriptionBus` ile aynı bağlantı noktasını taşıdığını
`ServerEventBus`söylüyor. Üçünde de tasarım sorusu aynı: akışı hangi
süreç tutuyor ve başka bir yerde yapılan değişiklik bu sürece nasıl ulaşıyor?

## Katmanlar özellik vaatleri değildir

SDK [listesinde](https://modelcontextprotocol.io/docs/sdk)Go ve Ruby
de Tier 1'dir. SDK [katmanları sayfası](https://modelcontextprotocol.io/community/sdk-tiers)
Tasks gibi protokol uzantılarının "hiçbir katman için zorunlu olmadığını" söylüyor. İhtiyacınız olan özellik için
her sürümün notlarını kontrol edin.

Ders [genel bakışına dön](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->