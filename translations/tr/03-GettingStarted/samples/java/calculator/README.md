# Temel hesap makinesi MCP hizmeti

> [!NOTE]
> Bu ders şu hedefleri temel alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Java 25 LTS kullanın (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ve LangChain4j 1.24.1.
> Bu `MODERN` aktarım, şu adreste bağımsız POST isteklerine hizmet verir `/mcp`.

Bu hizmet, Model Context Protocol aracılığıyla temel hesap makinesi işlemleri sunar (MCP) WebFlux Streamable HTTP aktarımını kullanan Spring Boot ile. MCP uygulamalarını öğrenen yeni başlayanlara yönelik basit bir örnek olarak tasarlanmıştır.

Daha fazla bilgi için [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referans belgelerine bakın.

## Öğrenecekleriniz

Yerel bir hesap makinesi sunucusu oluşturacak, araçlarını keşfedecek ve model destekli bir istemciyle
çevrimdışı protokol testi arasındaki farkı ayırt edeceksiniz.

## Ön koşullar

Şu belgeyi inceleyin: [ilk sunucu dersi](../../../01-first-server/README.md) ve
Java 25'i yükleyin. Maven sarmalayıcısı, gerektiğinde Maven'i indirir.
Inspector için Node.js 26.14.0 gerekir; isteğe bağlı model istemcisi ayrıca bir
Microsoft Foundry dağıtımı ve kimlik bilgileri gerektirir.

## Genel bakış

Hizmet şunları sunar:
- Streamable HTTP aktarımını destekleme (`/mcp` uç noktası)
- Spring AI'nin `@Tool` açıklama ek açıklamasını kullanarak otomatik araç kaydı
- Temel hesap makinesi işlevleri:
  - Toplama, çıkarma, çarpma, bölme
  - Üs alma ve karekök
  - Mod (kalanı) ve mutlak değer
  - İşlem açıklamalarına yönelik yardım işlevi

## Hizmeti kullanma

Hizmet, MCP protokolü aracılığıyla aşağıdaki API uç noktalarını sunar:

- `add(a, b)`: İki sayıyı toplar
- `subtract(a, b)`: İkinci sayıyı birinciden çıkarır
- `multiply(a, b)`: İki sayıyı çarpar
- `divide(a, b)`: İlk sayıyı ikinci sayıya böler (sıfır denetimiyle)
- `power(base, exponent)`: Bir sayının üssünü hesaplar
- `squareRoot(number)`: Bir sayının karekökünü hesaplar (negatif sayı denetimiyle)
- `modulus(a, b)`: Bölme işleminde kalanı hesaplar
- `absolute(number)`: Mutlak değeri hesaplar
- `help()`: Kullanılabilir işlemler hakkında bilgi verir

## İstemciyi test etme

Basit bir test istemcisi `com.microsoft.mcp.sample.client` pakete dahildir. Bu `SDKClient` sınıfı, hesap makinesi hizmetinin kullanılabilir işlemlerini gösterir.

## LangChain4j istemcisini kullanma

Proje,
`com.microsoft.mcp.sample.client.LangChain4jClient` konumunda LangChain4j örnek istemcisi içerir; bu istemci,
hesap makinesi hizmetinin Microsoft Foundry modeliyle tümleştirilmesini gösterir.

### Ön koşullar

1. Bir Microsoft Foundry kaynağı oluşturun ve şu türde etkin bir model dağıtın:
   `gpt-5.1`.
2. Model uç noktasını, API anahtarını ve dağıtım adını ayarlayın:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   PowerShell'de şunu kullanın:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Bir dağıtım seçmeden önce
   [Microsoft Foundry model kullanımdan kaldırma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   kontrol edin.
4. Hesap makinesi sunucusunun şu adreste çalıştığından emin olun: `localhost:8080`.

### LangChain4j istemcisini çalıştırma

Bu örnek şunları gösterir:
- Streamable HTTP aktarımı üzerinden hesap makinesi MCP sunucusuna bağlanma (`http://localhost:8080/mcp`)
- Hesap makinesi işlemlerinden yararlanan bir sohbet botu oluşturmak için LangChain4j kullanma
- Dağıtılmış bir Microsoft Foundry modeliyle tümleştirme

İstemci, işlevselliği göstermek için aşağıdaki örnek sorguları gönderir:
1. İki sayının toplamını hesaplama
2. Bir sayının karekökünü bulma
3. Kullanılabilir hesap makinesi işlemleri hakkında yardım bilgisi alma

Sunucu çalışırken bu proje dizininde ikinci bir terminal açın ve
istemciyi çalıştırın. İstemci test kaynaklarında olduğundan test
sınıf yoluna ihtiyaç duyar:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

PowerShell'de şunu kullanın:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Modelin hesap makinesi araçlarını nasıl kullandığını görmek için konsol çıktısını inceleyin.
Yanıtlar dağıtılan modele bağlıdır. İstemci istekleri ve
yanıtları günlüğe kaydeder; bu nedenle hassas bilgiler içeren günlükleri paylaşmayın.

### Microsoft Foundry model yapılandırması

LangChain4j istemcisi, Microsoft Foundry'nin sunduğu Azure OpenAI v1 uyumlu uç noktasını kullanır:
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` model dağıtıldığında atanan adla eşleşmelidir; bu ad, temel alınan model adından farklı olabilir.
dağıtıldı; bu ad, temel alınan model adından farklı olabilir.

## Bağımlılıklar

Proje için aşağıdaki temel bağımlılıklar gerekir:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Sunucu, Streamable HTTP aktarımına şu sürümde geçer: `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projeyi derleme

Projeyi Maven kullanarak derleyin:
```bash
./mvnw clean verify
```

Windows'ta şunu çalıştırın: `.\mvnw.cmd clean verify`. Testler rastgele bir döngüsel geri döngü
bağlantı noktası başlatır ve her hesap makinesi aracını keşfedip çağırmak için MCP Java SDK 2.2.0 ile LangChain4j 1.24.1 kullanır.
her hesap makinesi aracını keşfedip çağırır.
Bulut kimlik bilgileri gerekmez. Canlı Microsoft Foundry çağrıları ayrı ve
kimlik bilgilerine bağlı bir adımdır.

Sunucu şu adrese bağlanır: `127.0.0.1` ve Host ile Origin üstbilgilerini döngüsel geri döngü izin listelerine göre doğrular. Her istek kendi sürümünü ve yeteneklerini taşır.
Her istek kendi sürümünü ve yeteneklerini taşır.

## Sunucuyu çalıştırma

### Java'yı kullanın

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### MCP Inspector'ı kullanın

MCP Inspector, MCP hizmetleriyle etkileşim kurmak için kullanışlı bir araçtır. Bu hesap makinesi hizmetiyle kullanmak için:

1. **MCP Inspector'ı yükleyip çalıştırın** yeni bir terminal penceresinde:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Web arayüzüne erişin** uygulamanın gösterdiği URL'ye tıklayarak (genellikle http://localhost:6274)

3. **Bağlantıyı yapılandırın**:
   - Aktarım türünü "Streamable HTTP" olarak ayarlayın
   - URL'yi çalışan sunucunuzun MCP uç noktası olarak ayarlayın: `http://127.0.0.1:8080/mcp`
   - "Connect" düğmesine tıklayın

4. **Araçları kullanın**:
   - Kullanılabilir hesap makinesi işlemlerini görmek için "List Tools" düğmesine tıklayın
   - Bir araç seçin ve işlemi yürütmek için "Run Tool" düğmesine tıklayın

Aşağıdaki geçmiş Inspector v0.10.2 ekran görüntüsü yalnızca bir `divide`
sonucu gösterir. SSE aktarımı ve `/sse` URL'si yukarıdaki güncel kurulumla aynı değildir.

![Bölme işleminin 1'i 2'ye böldüğünü ve 0,50 sonucunu başarıyla verdiğini gösteren eski Inspector.](../../../../../../translated_images/tr/tool.c75a0b2380efcf1a.webp)

Geçerli protokolü kullanarak belirleyici bir CLI denetimi için protokol dönemini açıkça belirtin:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Araç şunu döndürür: `5.00 + 3.00 = 8.00`. Geçici Inspector hedefleri aksi durumda
varsayılan olarak daha eski protokol dönemini kullanır.

### Docker kullanma

Proje, kapsayıcı dağıtımı için bir Dockerfile içerir:

1. **Docker imajını oluşturun**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Docker kapsayıcısını çalıştırın**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Bu işlem şunları yapar:
- Maven 3.9.16 ve Eclipse Temurin 25 içeren çok aşamalı bir Docker imajı oluşturur
- Optimize edilmiş bir kapsayıcı imajı oluşturur
- Hizmeti 8080 numaralı bağlantı noktasında sunar
- Kapsayıcı içinde MCP hesap makinesi hizmetini başlatır

Hizmete şu adresten erişebilirsiniz: `http://localhost:8080` kapsayıcı çalışmaya başladıktan sonra.
`SERVER_ADDRESS` kapsayıcı bağlantı noktası yönlendirmesine izin verir; yayımlanan ana bilgisayar bağlantı noktası
yalnızca loopback'e bağlı kalır. Yerel olmayan herhangi bir
dağıtımdan önce izin listelerini ve yetkilendirmeyi gözden geçirin. Kapsayıcıda çalıştırma, Maven testlerinden ayrıdır.

## Sorun giderme

### Yaygın model bağlantısı sorunları

1. **Kimlik doğrulama hataları**: Şunu doğrulayın: `AZURE_OPENAI_API_KEY` şu kaynağa
   aittir: `AZURE_OPENAI_ENDPOINT`.
2. **Dağıtım bulunamadı**: Şunu doğrulayın: `AZURE_OPENAI_DEPLOYMENT` tam olarak eşleştiğini
   Microsoft Foundry'deki dağıtım adıyla.
3. **Hız sınırlaması**: Dağıtım kotasını inceleyin ve hizmetin
   bildirdiği aralığın ardından yeniden deneyin.
4. **Hesap makinesi bağlantısı reddedildi**: Sunucunun şu bağlantı noktasında çalıştığını doğrulayın:
   8080. LangChain4j istemcisi şunu kullanır: `localhost`, sunucu ise şu bağlantı noktasını dinler:
   IPv4 loopback (`127.0.0.1`). Eğer `localhost` makinenizde IPv6 olarak çözümleniyorsa, Maven istemcisini başlatmadan önce Java'yı IPv4'ü tercih edecek şekilde yapılandırın:
   Maven istemcisini başlatmadan önce Java'yı IPv4'ü tercih edecek şekilde yapılandırın:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX kabuğunda şunu kullanın:
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` yerine.

Daha fazla yardım için şu belgelere bakın:
[LangChain4j belgeleri](https://github.com/langchain4j/langchain4j) ve
[Microsoft Foundry belgeleri](https://learn.microsoft.com/azure/ai-foundry/).

## Anladıklarınızı kontrol edin

Başarılı bir yerel test için canlı model dağıtımı gerekir mi? Hayır. Maven testleri
yerel sabit düzenekleri kullanır; canlı model çağrıları için ayrı kimlik bilgileri ve bir dağıtım gerekir.

## Özet

Hesap makinesi, yerel Streamable HTTP üzerinden aritmetik araçları sunar. Çevrimdışı
testler, MCP hizmetini isteğe bağlı model istemcisinden ayrı olarak sınar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->