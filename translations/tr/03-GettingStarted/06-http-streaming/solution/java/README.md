# HTTP üzerinden MCP hesaplama ilerlemesini akış olarak iletin

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

HTTP üzerinden hesaplama ilerlemesini akış olarak ileten bir Java sunucusu ve istemcisi çalıştırın.

## Ön koşullar

Java 25 LTS kullanın (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 ve MCP Java SDK 2.2.0.
Önce [Streamable HTTP dersi](../../README.md) gözden geçirin.

## Öğrenecekleriniz

- Aritmetiği, Streamable HTTP üzerinden gerçek bir MCP aracı olarak sunun.
- Hesaplama tamamlanmadan önce ilerleme bildirimleri gönderin.
- Akış hâlindeki ilerlemeyi ve nihai sonucu resmî SDK ile alın.
- Geçersiz işlemler için açık araç hataları döndürün.

**Eski sürüme ilişkin not:** Önceki gelişigüzel `GET /calculate` SSE gösteriminin yerini
aldı `POST /mcp`. SSE, akışlı bir POST yanıtını hâlâ çerçeveler; ancak
ayrı bir eski aktarım yöntemi veya devam ettirilebilir bir GET bağlantısı değildir.

## Kurulum

dizininde `calculator-server` komutunu çalıştırın:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Sunucu şu adrese bağlanır: `127.0.0.1:8080` ve yalnızca döngü geri döngüsü Host ve Origin
başlıklarına izin verir. Oturum veya başlatma el sıkışması gerektirmez.
Bu yerel örnekte kimlik doğrulama yoktur; herkese açık hâle getirmeyin.

Başka bir terminalde, `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

macOS ve Linux'ta, JAR yollarında `/` kullanın.

## Akış nasıl çalışır?

`CalculatorController.calculate` bir `@McpTool` yöntemidir. Bunun
`McpSyncNotifier` parametresi, Spring AI'ye yanıtı akış olarak göndermesini söyler.
`notifier.progress` araç bir
nihai MCP sonucu döndürmeden önce ilerleme bildirimleri yayar. SDK, HTTP çerçevelemesini ve istek meta verilerini yönetir.

İstemci sunucuyu keşfeder ve şunu çağırır:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Şunları görürsünüz: `Calculating: 7.0 mul 5.0`, `Calculation complete`, ve nihai bir
şunları içeren araç sonucu `35.0`. Her sonuç şunları taşır: `resultType`.

## İşlemler ve hatalar

Araç `calculate` sayısal `a`, sayısal `b`ve bir `op` dize gerektirir:
`add`, `sub`, `mul`, ya da `div`. Sıfıra bölme ve bilinmeyen işlemler
başarılı bir `NaN`.

## Testler

`mvn clean verify` sunucuda rastgele bir yerel bağlantı noktası açar ve bir
resmî SDK istemcisi çalıştırır. Keşfi, araç listesini, dört işlemin tümünü,
sıralı ilerleme olaylarını, hata durumlarını ve boş kaynak/istem listelerini denetler.
Kimlik bilgileri veya harici hizmetler gerekmez.

Sunucu çalışırken, aracı komut satırından inceleyin:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Açık protokol dönemi, Inspector'ın gelişigüzel
hedefler için kullandığı eski varsayılanı önler. Nihai araç içeriği `35.0`.

İstemci, sabit uç noktası olarak `127.0.0.1:8080` kullanır. 8080 bağlantı noktası
kullanımdaysa ve diğer hizmet size aitse onu durdurun, ardından sunucuyu başlatın. Uygulamaları
kendi terminallerinde Ctrl+C ile durdurun.

## Sorun giderme

İstemci bağlanamıyorsa, sunucunun şu adreste çalıştığını kontrol edin
`127.0.0.1:8080`. Maven komutları bulunamıyorsa, Maven 3.9.16'yı yükleyin ve
PATH'inizde olduğundan emin olun.

## Anlayıp anlamadığınızı kontrol edin

İstemci ilerleme bildirimlerini ne zaman alır? İstek sırasında,
nihai araç sonucundan önce.

## Özet

Sunucu, araç sonucunu döndürmeden önce ilerleme bildirimlerini akış olarak iletir.

## Sırada ne var?

Şununla devam edin: [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->