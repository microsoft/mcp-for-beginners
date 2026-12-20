# MCP sunucularını dağıtma

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum hariç 60–120 dakika
ve kaynak sağlama. **Ön koşul:** [Test etme](../08-testing/README.md) ve
öğrenme yolunda açıklanan [öğrenme yolu](../README.md#your-learning-path).

**Yolculuk:** [Önceki: Test etme](../08-testing/README.md) |
[Sonraki: Uygulamalı uygulama](../../04-PracticalImplementation/README.md).

Bir barındırma platformu seçmeden önce güncel bir MCP sunucusunu paketleyin. Tek başına bir paket
yükseltmesi yeterli değildir: dağıtılan istemciler modern keşif yöntemini kullanmalı ve
her çağrıda istek meta verilerini ve HTTP yönlendirme başlıklarını göndermelidir.

## Öğrenme hedefleri

- Yerel bir alt süreç ile ağ hizmeti arasında seçim yapın.
- Depoda bulunan güncel bir sunucuyu kapsayıcıda paketleyin.
- Buluta dağıtımdan önce gereken yetkilendirme ve ağ denetimlerini belirleyin.

## Yerel alt süreçler

Bir stdio ana bilgisayarı sunucuyu kendisi başlatır. Şunu oluşturun:
[İlk TypeScript sunucusu](../01-first-server/solution/typescript/README.md)
Node.js 26.14.0 LTS ile:
Bu komutları şu konumdan çalıştırın: `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Ana bilgisayarı şunu başlatacak şekilde yapılandırın: `node` mutlak yolunu kullanarak `build/index.js`.
Şunu destekleyen bir ana bilgisayarı kullanın: `2026-07-28`; özel istemciler bu sürümü sabitlemelidir.
Başlangıç tanılama iletilerini stdout'a yazmayın.

## Yerel HTTP kapsayıcıları

Depoda bulunan şunu kullanın: [Java hesap makinesi](../samples/java/calculator/README.md),
Bu sunucu, ilgisiz ve eski bir hava durumu sunucusu yerine modern MCP'yi uygular.
Dockerfile'ı Java 25 ve Maven 3.9.16 temelinde derlenir.

Şu dizinde `03-GettingStarted/samples/java/calculator`, şunu çalıştırın:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Adres geçersiz kılması, hizmetin trafik almasını sağlar **kapsayıcı içinde**.
Ana makinedeki bağlantı noktası yalnızca loopback'e bağlı kalır. Ana makinedeki bağlantı noktası bağlamasını şu şekilde değiştirmeyin:
`0.0.0.0` veya bunu internete açmayın: bu yerel hesap makinesi
kimliği doğrulanmış bir uzak hizmet değildir.

Inspector 2.18.0'ı bağlayın:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP, kendi içinde tamamlanmış POST istekleri kullanır; `/sse`,
`initialize`veya oturum kimlikleri ya da bağımsız bir GET bildirim akışı kullanmaz. SDK
ayarlar `MCP-Protocol-Version`, `Mcp-Method`ve adlandırılmış işlemler için
`Mcp-Name`başlıklarını JSON-RPC gövdesiyle tutarlı biçimde ayarlar.

## Buluta dağıtım

Kapsayıcı hizmetleri, Kubernetes ve uygun sunucusuz platformlar
aynı protokolü barındırabilir. Bu yerel örneği internete açmadan önce şunları uygulayıp doğrulayın:

1. HTTPS ve yetkilendirme; aşağıdaki gerekliliklere uygun olmalıdır:
   [güncel yetkilendirme gereklilikleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Dağıtılan uç nokta için tam olarak güvenilen Host ve Origin ilkeleri.
1. Gizli bilgilerin depolanması, belirteç hedef kitlesinin doğrulanması ve her işlemde yetkilendirme.
1. İstek sınırları, iptal, zaman aşımı, sağlık kontrolleri ve stderr veya telemetri günlükleri.
1. Gerektiğinde açık uygulama tanıtıcıları için paylaşılan kalıcı depolama; ayrıca
   çağırana bağlama, süre sonu ve işlem başına yetkilendirme.

Protokol oturumlarını kimlik veya yetkilendirme amacıyla kullanmayın. İstemciyi
dağıtılan uç nokta için yapılandırın ve `/mcp` keşfi, sunulan her
aracı, yönlendirme başlığı reddini ve desteklenmeyen sürüm hatasını doğrulayın `-32022`.

**Doğrulama sınırları:** yerel Java protokol testleri bulut kaynakları olmadan çalışır.
Docker imajı oluşturma, platform sağlama, genel erişim ve canlı bulut
yetkilendirmesi yine de ortamınızda denetlenmelidir.
Bu alıştırma kapsamında buluta dağıtım veya ücretli kaynak oluşturma yoktur.

## Sorun giderme

Yerel kapsayıcı başlatılamıyorsa Docker çıktısını ve bağlantı noktası
8080'in zaten kullanımda olup olmadığını kontrol edin. Inspector bağlanamıyorsa kapsayıcının
çalıştığını ve ana makinedeki bağlantı noktasının loopback'e bağlı olduğunu kontrol edin.

## Anladığınızı kontrol edin

1. Kapsayıcı örneği ana makinedeki bağlantı noktasını neden şuna bağlar: `127.0.0.1`?
2. MCP protokol oturumu bir kimlik doğrulama mekanizması mıdır?

Loopback bağlantısı diğer ana makinelerden erişimi sınırlar. Protokol oturumları
kimlik doğrulama mekanizması değildir; bunun yerine her işleme yetkilendirme uygulayın.

## Özet

Yerel sunucuları sınırlı erişimle çalıştırın ve bir sunucuyu uzaktan erişime
açmadan önce aktarım ve yetkilendirme denetimlerini doğrulayın.

## Ek kaynaklar

- [Azure Container Apps'e genel bakış](https://learn.microsoft.com/azure/container-apps/overview)
- [MCP aktarım gereksinimleri](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [MCP güvenlik en iyi uygulamaları](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Sırada ne var?

Şuraya devam edin: [uygulamalı uygulama](../../04-PracticalImplementation/README.md).
İsteğe bağlı olarak konuyu daha derinlemesine incelemek için şunları keşfedin: [gelişmiş sunucu konuları](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->