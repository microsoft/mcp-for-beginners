# MCP Java hesap makinesi istemcisi

Bu ders, [MCP 2026-07-28 belirtimini](https://modelcontextprotocol.io/specification/2026-07-28).
Spring AI 2.1.0 aracılığıyla yönetilen resmi MCP Java SDK 2.2.0'ı kullanır,
Spring Boot 4.1.2 üzerinde.

## Öğrenecekleriniz

- Bir sunucuyu keşfedin ve araçlarını listeleyin.
- Türlendirilmiş SDK istek oluşturucularıyla her hesap makinesi aracını çağırın.
- Oturum veya başlangıç el sıkışması olmadan bağımsız HTTP istekleri gönderin.

## Ön koşullar

- Temurin 25.0.5.1+2 gibi Java 25 LTS.
- Maven 3.9.16 veya dahil edilen Maven sarmalayıcısı.
- Bölüm [1. bölümdeki hesap makinesi sunucusu](../../../01-first-server/solution/java/README.md)
  şu adreste çalışıyor olmalı: `http://127.0.0.1:8080/mcp` kullanarak `spring.ai.mcp.server.protocol=MODERN`.
- Şu dersi inceleyin: [ilk istemci dersi](../../README.md).

## Derleyin ve test edin

Bu dizinden:

```powershell
.\mvnw.cmd clean verify
```

macOS veya Linux'ta şunu kullanın: `./mvnw clean verify`.

## Çalıştırın

Hesap makinesi sunucusunu başka bir terminalde çalışır durumda tutun:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

İstemci; keşif bilgilerini, araç listesini ve toplama,
çıkarma, çarpma, bölme, üs alma, karekök, mod alma,
mutlak değer ve yardım sonuçlarını yazdırır. Örneğin, toplama işlemi şunu döndürür: `5.00 + 3.00 = 8.00`.
Ondalık ayırıcı yerel ayarınıza bağlıdır.

## İstekler nasıl çalışır

`SDKClient.java` resmi SDK'nın modern paketlerini kullanır:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Eşzamanlı bir istemci oluşturun ve sunucuyu keşfedin:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Bir aracı çağırın:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK, istek başına sürüm ve yetenek meta verilerinin yanı sıra
`MCP-Protocol-Version`, `Mcp-Method` ve `Mcp-Name` HTTP üstbilgilerini sağlar.
Sunucu, sonuçları şu bilgilerle birlikte döndürür: `resultType: "complete"` ve önbellek meta verileri
keşif ve listeleme işlemleri için.

## Sorun giderme

Bağlantı reddedilirse önce 1. bölümdeki sunucuyu başlatın. Keşif
başarısız olursa Spring AI 2.1.0 kullandığından ve `MODERN`eski oturum tabanlı aktarım değil,
kullandığından emin olun. Bu istemci gömülü bir sunucu başlatmaz.

## Anladıklarınızı kontrol edin

Hesap makinesi sunucusu neden ayrı olarak başlatılmalı? Bu istemci sunucunun
bir sunucu işlemi başlatmak yerine Streamable HTTP uç noktasına bağlanır.

## Özet

İstemci, çalışan bir HTTP sunucusunu keşfeder ve hesap makinesi araçlarını çağırır.

## Sıradaki adım

Şu dersle devam edin: [LLM istemcisi dersi](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->