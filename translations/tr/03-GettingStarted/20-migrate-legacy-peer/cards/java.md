# Java geçiş kartı

> Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Java MCP eşini 2025-11-25 revizyonundan
2026-07-28'e taşımak için bu kartı kullanın. Yalnızca temel özellik eşitliğini kapsar ve uzantı alıştırmaları içermez.

## Kitaplığı seçin

- **Resmî SDK.** MCP Java SDK 2.2.0'ı kullanın (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API'si şu pakettedir: `io.modelcontextprotocol.modern.server` (giriş
  noktası `McpServer`) ve `io.modelcontextprotocol.modern.client` (giriş noktası
  `McpClient`). Eski `io.modelcontextprotocol.server` ve
  `io.modelcontextprotocol.client` paketleri değişmeden kaldı ve hâlâ
  daha eski revizyonları kullanıyor. Protokolü paketi seçerek belirlersiniz. Bkz.
  [2.2.0 sürüm notları](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ve
  [modern sunucu kılavuzu](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Modern protokolü açıkça seçin. Ayar
  olmadan sunucu veya bağlantı eski protokolde kalır:
  - Sunucu: `spring.ai.mcp.server.protocol=MODERN`. Bkz.
    [MCP 2026-07-28 ("Modern") Sunucular](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - İstemci: her birinde `protocol: MODERN` ayarlayın
    `spring.ai.mcp.client.streamable-http.connections.<name>` giriş. Bkz.
    [MCP 2026-07-28 ("Modern") Bağlantılar](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** resmî MCP SDK'sı değildir.
  [SDK listesi](https://modelcontextprotocol.io/docs/sdk) Java için
  `modelcontextprotocol/java-sdk` adını verir. LangChain4j örneği
  2026-07-28 uyumluluğunu göstermez.

## Eski durum bilgisi tutmayan sürüm, Temmuz'daki durum bilgisi tutmayan sürüm değildir

SDK'nın eski durum bilgisi tutmayan sunucusu (`McpStatelessSyncServer` ile
`HttpServletStatelessServerTransport`) 2025-11-25 ve önceki
revizyonları kullanır. Oturumlar olmadan çalıştırmak, onu 2026-07-28 sunucusu yapmaz.
2.2.0 sürüm notlarında, yeni protokolün kendi paketine alındığı ve bunun "
bu 'modern, durum bilgisi tutmayan' protokolü 'eski, durum bilgisi tutmayan'
uygulamadan ayırmak" için yapıldığı belirtiliyor.

## Neler değişiyor

- Artık `initialize` el sıkışması yoktur. Modern sunucu, desteklenmeyen sürüm hatasıyla `initialize`
  isteği reddeder. İstemciler `server/discover`çağrısı yapar veya doğrudan bir
  isteği gönderir.
- Her istek; protokol sürümünü, istemci yeteneklerini ve istemci
  bilgilerini `_meta`içinde taşır. Zarf yoksa Invalid Params hatası alınır (`-32602`), ve
  desteklenmeyen sürümde `-32022`.
- Artık `Mcp-Session-Id` başlığı yoktur. Durum, sunucu tarafından verilen ve çağırana bağlanan tutamaçlarda
  tutulur.
- HTTP istemcileri `Mcp-Method` ve `Mcp-Name`gönderir; sunucu bunları
  istek gövdesindekiyle (`-32020` uyuşmazlık durumunda).
- Sunucunun başlattığı isteklerin yerini çok turlu istekler alır: sunucu bir sonucu
  ile döndürür `resultType: "input_required"`. Roots,
  örnekleme ve günlük kaydı
  [kullanımdan kaldırılmıştır](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Bkz.
  [değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Katman ve uzantılar

Java, [SDK listesinde](https://modelcontextprotocol.io/docs/sdk).
Tier 2'dir [SDK katmanları sayfası](https://modelcontextprotocol.io/community/sdk-tiers) şunu belirtiyor:
Tier 2 SDK'lar "aktif olarak bakımı yapılan ve belirtimin tamamını desteklemek için çalışan" SDK'lardır. Bir katman hiçbir zaman uzantı desteği vaat etmez: aynı sayfada
Tasks gibi protokol uzantılarının "hiçbir katman için zorunlu olmadığı" belirtiliyor. Java SDK
2.2.0, Tasks'ı
sunucu
[için "Henüz Desteklenmiyor" altında listeliyor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ve
[istemcisi için "Tasks dâhil uzantılar" ifadesini kullanıyor](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Bu karta dayanarak Java'nın uzantıları desteklediğini iddia etmeyin.

## Eşitlik denetimini çalıştırın

Java'ya aktarılmış
[durum bilgisi tutmayan temel ders](../../17-stateless-core/solution/java/README.md) Python, TypeScript ve C
çözümleriyle aynı dilden bağımsız testleri çalıştırır.# çözümleri.
Temurin JDK 25.0.5.1+2, Maven 3.9.x ve Python 3.13.17 kullanın. Şuradan
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Beklenenler:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Protokol testi:** `Ran 5 tests` ve `OK`.
- **İleti dökümü testi:** `Ran 1 test` ve `OK`. Test, paylaşılan kablo ileti dökümündeki dokuz adımın tümünü yeniden oynatır
  adımını.

Bu denetimler; keşfi, istek başına zarfı ve sürüm hatalarını, sabit araç sırasıyla önbellek ipuçlarını ve iki çoğaltma örneğinde çağırana bağlı bir tutamacı kapsar.
Çok turlu istekleri,
kaynakları veya herhangi bir uzantıyı kapsamaz.
`subscriptions/listen`uzantı.

## Eski eş alıştırmasını çalıştırın

Bu [Java eski eş alıştırması](../solution/java/README.md) SDK 2.2.0'ın
modern ve eski istemcilerini, Python çözümüyle aynı dondurulmuş Python eşlerine bağlar ve kablodaki iletiyi denetler. Aynı JDK ve Maven'i, ayrıca Python 3.10 veya
daha yeni bir sürümünü kullanın;
olarak `python`. Şuradan
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Beklenenler `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testler
SDK 2.2.0 hakkında şunları gözlemledi:

- **Otomatik geri dönüş yoktur.** Modern istemci hiçbir zaman
  `initialize`göndermez; eski istemci ise her zaman gönderir. Paketi seçmek, dönemi seçmektir; bu nedenle çözüm yalnızca siz etkinleştirdiğinizde geri dönüş yapar.
  dönemi seçmektir; bu nedenle çözüm yalnızca siz etkinleştirdiğinizde geri dönüş yapar.
- **Modern istemci kendi başına yoklama yapmaz.** Önce `discover()` çağırın.
  Bu olmadan, bir `tools/call` 2025-11-25 eşine yapılan istek hatasız başarılı olur;
  çünkü istemci, bulunmayan bir `resultType` öğeyi tamamlanmış kabul eder. Bunu yalnızca bir iz
  koruması yakalar.
- **Modern istemci, `structuredContent`** değerini
  `outputSchema`ile doğrulamaz. Çözüm, SDK'nın
  `JsonSchemaValidator`kullanarak doğrulama yapar. Eski istemci yalnızca siz
  `enableCallToolSchemaCaching(true)`.
- **çağırdığınızda doğrular `McpHttpStatusException`** HTTP 401 ve 403 yanıtları; durum,
  üstbilgiler ve gövdeyle birlikte `WWW-Authenticate` olarak gelir, bu nedenle
  meydan okuma yanıtı korunur. Çözüm, bunların ardından hiçbir zaman `initialize` göndermez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->