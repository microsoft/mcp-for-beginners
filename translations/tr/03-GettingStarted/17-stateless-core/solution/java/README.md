# Java ile durumsuz çekirdek

> Bu ders, [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Keşif, istek başına meta verileri, açık tanıtıcıları ve çoğaltmalar arası
yetkilendirmeyi resmî MCP Java SDK'sıyla öğrenin. HTTP
[dersini ve yalnızca yerel kimlik uyarısını](../../README.md) modunu çalıştırmadan önce okuyun
.

Bu taşıma yalnızca SDK'nın modern API'sini kullanır, `io.modelcontextprotocol.modern`.
Eski `io.modelcontextprotocol.server` ve
`io.modelcontextprotocol.client` paketlerini veya Spring'i kullanmaz. Python,
TypeScript ve C# çözümleriyle aynı şekilde çalışır ve dilden bağımsız testlerin aynısını geçer.

## Ön koşullar ve kurulum

Standart kitaplık test çalıştırıcıları için Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x ve Python 3.13.17 kullanın.
Bu dizinde:

```powershell
mvn -B -ntp clean verify
```

Bu, `--release 25`ile derlenir, üç JUnit testi çalıştırır ve iki
çalıştırılabilir JAR oluşturur: `target\server.jar` ve `target\client.jar`. Derleme sırasında
uyarılar hata sayılır.

Sabitlenen sürümler şunlardır:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` ve Jackson 3 JSON
  eşleyicisi).
- `tomcat-embed-core` 11.0.29; SDK'yı çalıştıran servlet kapsayıcısı
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20; STDIO'yu temiz tutmak için stderr'a günlük kaydı yazar.
- JUnit 6.1.3.

SDK'nin kendisi `reactor-core` 3.9.0-RC1 sürümünü getirir; bu,
`mcp-core` 2.2.0'ın bildirdiği sürümdür. Bu örnek bunu geçersiz kılmaz.

Kaynak dosyalar şurada bulunur: `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` iki aracı ve paylaşılan sepet deposunu içerir:
  çağırana bağlı, sunucu tarafından verilen tanıtıcılar; 300 saniyelik süre aşımı ve
  100 sepet sınırı.
- `StatelessServer.java` STDIO üzerinde tek bir SDK `McpServer` çalıştırır veya `--http`
  bir ağ geçidinin arkasında iki Tomcat çoğaltması çalıştırır.
- `LocalBoundary.java` Origin, Host ve
  öğretim belirteci denetimlerini yapan bir servlet filtresidir. Çağıranı taşıma
  bağlamı üzerinden SDK'ya iletir.
- `Gateway.java` her yanıta bir `X-Replica` üstbilgisi
  ekleyen, istekleri sırayla dağıtan bir HTTP ağ geçididir.
- `StatelessClient.java` SDK istemcisidir: keşif, desteklenmeyen sürüm
  yoklaması, önbellek ipuçları ve başka bir çoğaltmada devam eden bir tanıtıcı.

## Çalıştırma

```powershell
java -jar target\client.jar
```

İstemci, `target\server.jar` üzerinden başlatır ve şunu yazdırır:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

İstemci sürümü sabitler ve eski
yedeklemesi olmadan gerçek keşif gerçekleştirir.

HTTP için bu sunucuyu çalışır durumda tutun:

```powershell
java -jar target\server.jar --http
```

Şunu yazdırır `{"url":"http://127.0.0.1:8017/mcp"}`. Bir `--port 0` boş bağlantı noktası seçmek için kullanın. Başka bir terminalde:
çalıştırın:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Şunu bekleyin: `Created on A; continued on B` (veya `B` ardından `A`) ve
`Documents: guide`. Sunucuyu durdurmak için Ctrl+C'ye basın.

## Doğrulama

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Beklenen:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokol testi:** beş test başarılı.
- **Kayıt testi:** paylaşılan iletişim dökümündeki dokuz adımın tamamını yeniden oynatan bir başarılı test.
  paylaşılan iletişim dökümü.
- **Denetleyici:** sırasıyla listelenen iki araç: `create_basket` ardından
  `add_document`.

Testler kendi sunucularını başlatıp durdurur. API kaynağı ve kanıt
sınırları [dersinde](../../README.md#inspector-and-source-provenance).

## Java SDK'sı burada neleri yapıyor, neleri yapmıyor

Protokol çekirdeğini SDK yönetir. Bu örnek şunlar için SDK'ya güvenir:

- `server/discover` ve istek başına `_meta` sarmalayıcı. Şunu içermeyen bir istek
  `_meta` Geçersiz Parametreler hatası alır (`-32602`). Desteklenmeyen bir sürüm
  `-32022`hatası alır; bu hatada desteklenen sürümler listelenir. `data.supported`.
- Önbellek ipuçları. `ToolsFeature.ofSync` varsayılan olarak `tools/list` şuna `ttlMs=0` ve
  `cacheScope=private`ayarlanır. Depo, araçları sabit bir sırayla döndürür.
- Şunların `Mcp-Method` ve `Mcp-Name` üstbilgilerinin gövdeyle eşleştiğini denetleme; eşleşme yoksa
  `-32020` hata verir.
- Araç bağımsız değişkenlerini ve yapılandırılmış sonuçları her aracın girdi
  ve çıktı şemalarına göre doğrulama.
- Host üstbilgisi denetimleri `DefaultServerTransportSecurityValidator`.
- HTTP üzerinden oturum üstbilgisi yoktur. Her istek kendi başına işlendiğinden
  ağ geçidi isteği iki çoğaltmadan herhangi birine gönderebilir.

Örnek bazı şeyleri kendisi ekler; bazı kısımlar ise uygulanmamıştır:

- **Origin doğrulaması.** Ders yalnızca şu `http` Origin'lere izin verir:
  `localhost` veya `127.0.0.1`; boş ve döngüsel olmayan Origin'ler 403 yanıtı alır.
- **Çağıran kimliği.** Bearer belirtecinin çağırana eşlenmesi örnek kodudur ve
  yalnızca belgelenen iki yerel öğretim belirtecini kabul eder. SDK, çağıranı araçlara ileten
  `contextExtractor` bağlantı noktasını sağlar. STDIO üzerinden
  üstbilgi olmadığından çağıran `local-process`.
- **Desteklenmeyen sürüm yoklaması.** SDK istemcisi her zaman kendi protokol
  sürümünü gönderir. İstemci `1900-01-01` istek sarmalayıcısını elle oluşturur ve
  SDK taşımasının `exchange` yöntemi üzerinden gönderir.
- **Çoğaltmalar ve ağ geçidi.** Her iki çoğaltma da aynı JVM'de çalışır ve sepet
  deposunu ve çok turlu istek durumunu mühürleyen anahtarı paylaşır. Ayrı
  işlemlerden oluşan bir küme için veritabanı ve yapılandırılmış ortak anahtar gerekir.
  Ağ geçidi örnek koddur, SDK'nın parçası değildir.
- **Kullanılmayan özellikler.** Çok turlu istekler (`input_required`),
  `subscriptions/listen`ve kaynaklar SDK tarafından desteklenir, ancak
  bu derste kullanılmadıklarından testler bunları denetlemez.
- **Desteklenmiyor.** Tasks uzantısı Java SDK 2.2.0 tarafından desteklenmez
  ([sunucu](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [istemci](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Bu örnek, uzantı desteği olduğu iddiasında bulunmaz.
- **API kararlılığı.** Modern API, 3.0 sürümüne kadar ara sürümlerde değişebilir.
- **Geçici dizinler.** Tomcat, altında boş geçici dizinler oluşturur:
  `%TEMP%\mcp-for-beginners-17-java`. Çalıştırma sonrasında bunları silebilirsiniz.

## Geçiş farkları

Bunlar, 2025-11-25 sürümü için yazılmış bir Java sunucusundaki değişikliklerdir.
Kaynaklar:
[Java SDK 2.2.0 sürüm notları](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Sunucusu (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP İstemcisi (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
ve [belirtim değişiklik günlüğü](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x serisindeki API değişiklikleri için bkz.
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API seçimi.** 2025-11-25 dönemi sunucusu eski
  `io.modelcontextprotocol.server.McpServer`API'sini kullanır. Bu sunucu
  `io.modelcontextprotocol.modern.server.McpServer`API'sini kullanır. Protokolü
  paketi seçerek belirlersiniz; hiçbir şey otomatik olarak değiştirilmez.
- **El sıkışma.** ve `initialize` alışverişi `notifications/initialized` ortadan kalktı. Modern sunucu,
  isteğini desteklenmeyen sürüm `initialize` hatasıyla reddeder. İstemciler
  çağrısı yapar `server/discover`veya doğrudan bir istek gönderir.
- **Yetenekler ve sürüm.** Bunlar bağlantı başına bir kez görüşülürdü. Artık
  her istek bunları `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`içinde taşır ve
  `clientInfo`).
- **Oturumlar.** yoktur `Mcp-Session-Id` üstbilgisi ve oturum başına durum da yoktur.
  Sunucu oturum üstbilgisi göndermez. Durum, çağırana bağlı sunucu tarafından
  verilen tanıtıcılarda tutulur.
- **HTTP üstbilgileri.** İstemciler `Mcp-Method` ve `Mcp-Name`gönderir; sunucu da
  bunları gövdeyle karşılaştırır.
- **Kataloglar.** Sunucuda kaydedilen belirtimlerin yerini, sizin uyguladığınız
  depolar alır; örneğin `McpSyncToolRepository`; bunlar önbellek
  ipuçları içerir.
- **Sunucudan istemciye istekler.** Örnekleme, bilgi isteme, kökler ve ping'in yerini
  sonuçlar alır. Kökler, örnekleme ve günlük kaydı `input_required` kullanımdan kaldırılmıştır.
  kullanımdan kaldırılmıştır.

Eski durumsuz seçenek (`McpStatelessSyncServer` ile
`HttpServletStatelessServerTransport`) 2026-07-28 protokolü değildir. Hâlâ
2025-11-25 ve önceki sürümleri kullanır. 2.2.0 sürüm notları, modern
paketin "bu 'modern, durumsuz' protokolü
'eski, durumsuz' uygulamadan ayırmak için" var olduğunu belirtir. Spring AI 2.1.0 kullanıyorsanız
`MODERN` modunu açıkça seçin; varsayılan eski mod, sunucuyu uygun hâle getirmez.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->