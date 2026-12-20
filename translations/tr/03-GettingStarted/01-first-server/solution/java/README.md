# Temel hesap makinesi MCP hizmeti

> [!NOTE]
> Bu ders [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 ve Java 25 LTS kullanır.
> Bu `MODERN` iletim katmanı, şu adreste bağımsız POST isteklerine hizmet verir `/mcp`.

Bu hizmet, Model Context Protocol üzerinden temel hesap makinesi işlemleri sunar (MCP) ve Streamable HTTP aktarımı için Spring Boot kullanır. MCP uygulamalarını öğrenen yeni başlayanlar için basit bir örnek olarak tasarlanmıştır.

## Öğrenecekleriniz

Yerel bir HTTP sunucusu oluşturun ve hesap makinesi araçlarını keşfedin veya çağırın.

Daha fazla bilgi için [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) başvuru belgelerine bakın.


## Hizmeti kullanma

Hizmet, MCP protokolü üzerinden şu araçları sunar:

- `add(a, b)`: İki sayıyı toplar
- `subtract(a, b)`: İkinci sayıyı birinciden çıkarır
- `multiply(a, b)`: İki sayıyı çarpar
- `divide(a, b)`: İlk sayıyı ikinci sayıya böler (sıfır kontrolüyle)
- `power(base, exponent)`: Bir sayının kuvvetini hesaplar
- `squareRoot(number)`: Karekökü hesaplar (negatif sayı kontrolüyle)
- `modulus(a, b)`: Bölme işlemindeki kalanı hesaplar
- `absolute(number)`: Mutlak değeri hesaplar
- `help()`: Kullanılabilir hesap makinesi işlemlerini listeler

## Ön koşullar

- Java 25 LTS (JDK), örneğin [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Dahil edilen Maven sarmalayıcısı Maven 3.9.16'yı indirir.
- [Node.js 26.14.0 LTS](https://nodejs.org/) sunucuyu test etmek `npx`için
  MCP Inspector ile.

Aşağıdaki komutları bu dizinden çalıştırın.

## Bağımlılıklar

Proje aşağıdaki temel bağımlılıkları gerektirir:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

İletim katmanı şu dosyada seçilir: `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Sunucu şu adrese bağlanır: `127.0.0.1`. SDK başlık doğrulayıcısı yalnızca loopback
Host ve Origin değerlerine izin verir. Oturum veya başlatma
el sıkışması gerektirmez: her istek kendi sürümünü ve yeteneklerini taşır.
Bu yerel örnek, çağıranların kimliğini doğrulamaz; herkese açık hâle getirmeyin.

## Projeyi derleme

Maven sarmalayıcısını kullanarak projeyi derleyin:

```bash
./mvnw clean verify
```

Windows'ta şunu kullanın: `.\mvnw.cmd clean verify`. Testler rastgele bir yerel bağlantı noktası açar,
dokuz aracın tümünü keşfetmek ve çağırmak için resmî SDK istemcisini kullanır ve
tel düzeyindeki sonuç türlerini, önbellek ilkesini, sürüm uyuşmazlığını ve Origin reddini denetler.

## Sunucuyu çalıştırma

### Java'yı kullanın

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Sunucu şu adreste dinler: `127.0.0.1:8080`. Test ederken sunucuyu çalışır durumda tutun,
çünkü Inspector ona HTTP üzerinden bağlanır. Şunu kullanarak denetleyin:
`curl http://127.0.0.1:8080/health`; yanıt şunları içerir: `"status":"UP"`.

### MCP Inspector'ı kullanma

MCP Inspector, MCP hizmetleriyle etkileşim kurmak için kullanışlı bir araçtır. Bu hesap makinesi hizmetiyle kullanmak için:

1. **MCP Inspector'ı yükleyip çalıştırın** yeni bir terminal penceresinde:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web arayüzüne erişin** uygulamanın gösterdiği URL'ye tıklayarak (genellikle http://localhost:6274)

3. **Bağlantıyı yapılandırın**:
   - Aktarım türünü "Streamable HTTP" olarak ayarlayın
   - URL'yi çalışan sunucunuzun MCP uç noktası olarak ayarlayın:
     `http://127.0.0.1:8080/mcp`
   - "Connect" seçeneğine tıklayın

4. **Araçları kullanın**:
   - Kullanılabilir hesap makinesi işlemlerini görmek için "List Tools" seçeneğine tıklayın
   - Bir araç seçin ve işlemi yürütmek için "Run Tool" seçeneğine tıklayın

Bu tarihî Inspector 0.10.2 görselinde bir araç çağrısı gösterilmektedir. Görselde
kullanımdan kaldırılmış HTTP+SSE aktarımı yer alır; yukarıdaki güncel bağlantı ayarları değil.

![Bölme girdilerini ve başarılı 0.50 sonucunu gösteren eski Inspector ekranı.](../../../../../../translated_images/tr/tool.40e180a7b0d0fe20.webp)

### MCP Inspector'ı CLI modunda kullanma

Sunucu çalışırken komut satırından da test edebilirsiniz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Sonuç metni `add` şudur `5.00 + 3.00 = 8.00`.
Inspector çıktısındaki diğer alanlar değişiklik gösterebilir.

Şunu `--protocol-era modern` açıkça belirtin: geçici Inspector hedefleri aksi hâlde
varsayılan olarak eski protokol dönemini kullanır. Inspector, CLI çıktısını standartlaştırır;
ham sunucu yanıtı ayrıca `resultType: "complete"`içerir; bu da
otomatik tel testlerinde kapsanır.

## Sorun giderme

İstemci bağlanamıyorsa sunucunun 8080 bağlantı noktasında çalıştığını kontrol edin.
Sabitlenmiş Inspector paketi npm kayıt deponuzda yoksa
[kaynak koddan derleme talimatlarını](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
yalnızca CLI kullanabileceğiniz bir alternatif olarak izleyin.

## Anladığınızı kontrol edin

Inspector kullanırken Java sunucusunu neden çalışır durumda tutmalısınız? Inspector,
sunucuyu başlatmak yerine sunucunun mevcut HTTP uç noktasına bağlanır.

## Özet

Yerel sunucu, hesap makinesi araçlarını Streamable HTTP üzerinden sunar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->