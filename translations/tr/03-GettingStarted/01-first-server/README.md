# MCP'yi Kullanmaya Başlarken

Bu ders şu sürümü temel alır: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [Temel kavramlar](../../01-CoreConcepts/README.md) ve seçtiğiniz dilde temel
programlama bilgisi.

**Öğrenme yolu:** [Önceki: Temel kavramlar](../../01-CoreConcepts/README.md) |
[Sonraki: İstemci oluşturma](../02-client/README.md).

Model Context Protocol ile ilk adımlarınıza hoş geldiniz (MCP)! MCP'ye yeni başlıyor ya da bilginizi derinleştirmek istiyor olun, bu kılavuz temel kurulum ve geliştirme sürecinde size yol gösterecek. MCP'nin yapay zekâ modelleriyle uygulamalar arasında sorunsuz tümleştirmeyi nasıl sağladığını keşfedecek ve MCP destekli çözümler oluşturup test etmek için ortamınızı hızla hazırlamayı öğreneceksiniz.

> Özetle; yapay zekâ uygulamaları geliştiriyorsanız, LLM'nize araçlar ve başka kaynaklar ekleyebileceğinizi biliyorsunuzdur (büyük dil modeli); böylece LLM daha fazla bilgiye sahip olur. Ancak bu araçları ve kaynakları bir sunucuya yerleştirirseniz, uygulama ve sunucu özellikleri şu istemciler tarafından kullanılabilir:/LLM olmadan.

## Genel Bakış

Bu ders, temel bir MCP sunucusu oluşturma ve test etme sürecinde size yol gösterir.
Sonraki ders, bu sunucuya bağlanan bir istemciyi tanıtır.

Model Context Protocol (MCP) uygulamaların LLM'lere nasıl bağlam sağlayacağını standartlaştıran açık bir protokoldür. MCP'yi yapay zekâ uygulamaları için bir USB-C bağlantı noktası gibi düşünebilirsiniz: Yapay zekâ modellerini farklı veri kaynaklarına ve araçlara bağlamak için standart bir yol sağlar.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- MCP için geliştirme ortamlarını şu dillerde kurma: C#, Java, Python, TypeScript ve Rust
- Dile özgü araç ve kaynaklarla yerel bir MCP sunucusu oluşturma
- Sunucuyu test etme ve yaygın kurulum sorunlarını giderme

## MCP Ortamınızı Kurma

MCP ile çalışmaya başlamadan önce geliştirme ortamınızı hazırlamak ve temel iş akışını anlamak önemlidir. Bu bölüm, MCP'ye sorunsuz bir başlangıç yapabilmeniz için ilk kurulum adımlarında size yol gösterecek.

### Ön Koşullar

MCP geliştirmeye başlamadan önce şunlara sahip olduğunuzdan emin olun:

- **Geliştirme Ortamı**: Seçtiğiniz dil için (C#, Java, Python, TypeScript veya Rust)
- **IDE/Düzenleyici**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm veya herhangi bir modern kod düzenleyici
- **Paket Yöneticileri**: NuGet, Maven/Gradle, pip, npm/yarn veya Cargo
- **API anahtarları**: Yerel sunucu için gerekli değildir. Yapay zekâ hizmetini çağıran örnekler
  anahtar gerektirebilir; anahtarı asla kaynak denetimine göndermeyin.

## Temel MCP Sunucu Yapısı

Bir MCP sunucusu genellikle şunları içerir:

- **Sunucu Yapılandırması**: Bağlantı noktasını, kimlik doğrulamayı ve diğer ayarları yapılandırma
- **Kaynaklar**: LLM'lerin kullanımına sunulan veriler ve bağlam
- **Araçlar**: Modellerin çağırabileceği işlevler
- **İstemler**: Metin oluşturma veya yapılandırma şablonları

Alıştırmada bir sunucu oluşturacak, bir araç kaydedecek ve istekleri
işlemesi için sunucuyu başlatacaksınız. TypeScript örneği ayrıca bir karşılama kaynağı
ve bir kod inceleme istemi kaydeder.

### Bir istek ve yanıt nasıl görünür?

SDK, JSON-RPC sarmalayıcısını sizin için oluşturur; ancak günlükleri veya Inspector izlerini okurken bunu
tanımak yararlıdır. Aşağıda, oluşturacağınız araç için bir `tools/call` istek
`add` ve ardından sonucunu görebilirsiniz. Biçim,
kursun [paylaşılan ileti dökümüyle eşleşir](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Alan | Anlamı |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 çerçevelemesi. Yanıt, isteğin `id` değerini yineler; böylece istemci istekle eşleştirebilir. Yeniden denemede yeni bir değer kullanılır. `id`. |
| `method`, `params.name`, `params.arguments` | Yapılacak işlem: şu bağımsız değişkenlerle `add` aracını çağırın. |
| `_meta` › `protocolVersion` | Her istekte zorunludur. Sunucu, sürümü desteklemiyorsa `-32022` yanıtını verir. |
| `_meta` › `clientCapabilities` | Boş olsa bile her istekte zorunludur. Sunucular, önceki isteklerden özellik çıkarımı YAPMAMALIDIR. |
| `_meta` › `clientInfo` | İsteğe bağlıdır. İstemcilerin göndermesi ÖNERİLİR. İstemcinin bildirimine dayanır ve doğrulanmaz; bu nedenle sunucular bunu güvenlik kararlarında KULLANMAMALIDIR. Kimlik bilgileri buraya değil, HTTP gibi taşıma katmanına ait `Authorization` üstbilgide iletilir. |
| `result.resultType` | 2026-07-28 sonuçlarında zorunludur. `complete` yanıtı, bunun son yanıt olduğunu belirtir. |
| `result.content` | Araç çıktısıdır. Başarısız bir araç çağrısı da sonuçtur ve `isError: true`. |
| `result._meta` › `serverInfo` | değerini içerir. İsteğe bağlıdır. Sunucuların göndermesi ÖNERİLİR; `clientInfo`. |

değeri gibi `initialize` bu istekten önce el sıkışma yapılmaz ve oturum kimliği yoktur: Her
istek kendi sürümünü ve özelliklerini taşır. HTTP üzerinden aynı değerler
ayrıca `Mcp-Method`, `Mcp-Name`ve `MCP-Protocol-Version`
üstbilgilerinde de yer alır; bunları [HTTP akışları](../06-http-streaming/README.md).
bölümünde göreceksiniz.
[İstek başına kullanılan alanların tam listesi için bkz. `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Test Etme ve Hata Ayıklama

MCP sunucunuzu test etmeye başlamadan önce hata ayıklama için kullanılabilir araçları ve en iyi uygulamaları anlamak önemlidir. Etkili testler, sunucunuzun beklendiği gibi çalışmasını sağlar ve sorunları hızla belirleyip çözmenize yardımcı olur. Aşağıdaki bölüm, MCP uygulamanızı doğrulamak için önerilen yaklaşımları özetler.

MCP, sunucularınızı test edip hata ayıklamanıza yardımcı olacak araçlar sağlar:

- **Inspector aracı**, Bu grafik arayüz, sunucunuza bağlanıp araçlarınızı, istemlerinizi ve kaynaklarınızı test etmenizi sağlar.
- **curl**, Sunucunuza curl gibi bir komut satırı aracıyla veya HTTP komutları oluşturup çalıştırabilen başka istemcilerle de bağlanabilirsiniz.

### MCP Inspector'ı Kullanma

MCP Inspector, [MCP Inspector](https://github.com/modelcontextprotocol/inspector) şunları yapmanıza yardımcı olan görsel bir test aracıdır:

1. **Sunucu Özelliklerini Keşfetme**: Kullanılabilir kaynakları, araçları ve istemleri otomatik olarak algılama
2. **Araç Yürütmesini Test Etme**: Farklı parametreleri deneyip yanıtları gerçek zamanlı görme
3. **Sunucu Meta Verilerini Görüntüleme**: Sunucu bilgilerini, şemaları ve yapılandırmaları inceleme

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Bunu, derlenmiş [TypeScript çözümünden](./solution/typescript/README.md).
çalıştırın. Inspector'da modern protokol dönemini seçin, ardından sunucuya bağlanıp
araçlarını listeleyin. npm kayıt defterinizde 2.18.0 sürümü yoksa
alternatif olarak [Inspector dersine](../13-mcp-inspector/README.md#installation) bakın; bu ders
resmî sürüm seçeneğini açıklar.

Bu eski Inspector 0.8.0 ekran görüntüsü, bağlanmış bir stdio sunucusunu gösterir:
yeşil **Bağlandı** göstergesi görünür. Düzeni ve sekmeleri Inspector 2.18.0 için
başvuru kaynağı olarak kullanmayın.

![Inspector 0.8.0'da bağlanmış bir stdio sunucusu ve yeşil Bağlandı göstergesi görüntüleniyor.](../../../../translated_images/tr/connected.73d1e042c24075d3.webp)

## Yaygın Kurulum Sorunları ve Çözümleri

| Sorun | Olası Çözüm |
|-------|-------------------|
| Bağlantı reddedildi | Sunucunun çalıştığını ve bağlantı noktasının doğru olduğunu kontrol edin |
| Araç yürütme hataları | Parametre doğrulamasını ve hata işlemeyi gözden geçirin |
| Kimlik doğrulama başarısızlıkları | API anahtarlarını ve izinleri doğrulayın |
| Şema doğrulama hataları | Parametrelerin tanımlı şemayla eşleştiğinden emin olun |
| Sunucu başlamıyor | Bağlantı noktası çakışmalarını veya eksik bağımlılıkları kontrol edin |
| CORS hataları | Çapraz kaynaklı istekler için uygun CORS üstbilgilerini yapılandırın |
| Kimlik doğrulama sorunları | Belirtecin geçerliliğini ve izinleri doğrulayın |

## Yerel Geliştirme

Yerel geliştirmede bir istemci, sunucuyu alt süreç olarak başlatabilir ve
standart girdi ve çıktı üzerinden ileti alışverişi yapabilir (stdio).
[TypeScript çözümü](./solution/typescript/README.md) sunucunun nasıl oluşturulacağını
ve çalıştırılacağını açıklar. MCP iletilerini stdin üzerinden bekler ve bir HTTP bağlantı noktası açmaz;
bir tarayıcı URL'siyle bağlanmayı denemeyin.

## İlk MCP Sunucunuzu Oluşturma

Önceki derste [temel kavramları](../../01-CoreConcepts/README.md) ele aldık; şimdi bu bilgileri uygulamaya koyma zamanı.

### Bir sunucu neler yapabilir?

Kod yazmaya başlamadan önce bir sunucunun neler yapabileceğini hatırlayalım:

Örneğin bir MCP sunucusu şunları yapabilir:

- Yerel dosyalara ve veritabanlarına erişme
- Uzak API'lere bağlanma
- Hesaplamalar yapma
- Diğer araçlar ve hizmetlerle tümleşme
- Etkileşim için kullanıcı arayüzü sağlama

Güzel, artık neler yapabileceğimizi bildiğimize göre kod yazmaya başlayalım.

## Alıştırma: Sunucu oluşturma

Bir dil seçin ve her adımda o dilin bölümünü izleyin. Sunucu oluşturmak için:

- MCP SDK'sını yükleyin.
- Bir proje oluşturun ve proje yapısını kurun.
- Sunucu kodunu yazın.
- Sunucuyu test edin.

### -1- Proje oluşturma

#### TypeScript

Depodaki [TypeScript çözümünü](solution/typescript/README.md)kullanın veya yeni bir ES modülü projesi oluşturun:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Java için bir Spring Boot projesi oluşturun:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Zip dosyasını çıkarın:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Aşağıdaki yapılandırmanın tamamını *pom.xml* dosyanıza ekleyin:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

Depodaki örnekte Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 ve Java 25 kullanılır. Snapshot veya milestone depoları gerekmez.

Şu adreste sunulan, kendi içinde yeterli modern protokolü seçin: `/mcp`,
*src/main/resources/application.properties*. Bir taşıma katmanı
varsayılanına güvenmeyin veya eski oturum tabanlı Streamable HTTP modunu kullanmayın:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Yerel HTTP sunucusu için depodaki
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
dosyayı projenizde aynı paket yoluna kopyalayın. Bu dosya, döngüsel adres erişimi için Host ve Origin üstbilgilerini doğrular.
Sunucu yerel bir örnektir; güvenli bir uzak
dağıtım değildir.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Bağımlılıkları ekleme

Projenizi oluşturduğunuza göre şimdi bağımlılıkları ekleyelim:

#### TypeScript

Node.js 26.14.0 LTS kullanın. Eski monolitik paket yerine bölünmüş SDK'yı yükleyin:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

macOS veya Linux'ta ortamı etkinleştirmek için `source venv/bin/activate`
komutunu kullanın.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Proje dosyalarını oluşturma

#### TypeScript

Bu [çözüm paketi](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) yeniden üretilebilir bir kilit dosyası ve derleme betikleri içerir. Paketin `tsconfig.json`komutunu kullanın, `src/index.ts`komutunu çalıştırın ve `npm run build`.

#### ile derleyin.

Düzenleyicinizde *server.py* adlı bir dosya oluşturun.

#### .NET

Gerekli NuGet paketlerini yükleyin (bu derste .NET 10 SDK kullanılır):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot projelerinde proje yapısı otomatik olarak oluşturulur.

#### Rust

Rust'ta, *src/main.rs* dosyası, `cargo init`komutunu çalıştırdığınızda varsayılan olarak oluşturulur. Dosyayı açıp varsayılan kodu silin.

### -4- Sunucu kodunu oluşturma

#### TypeScript

Modern sunucu ve sunma giriş noktasını içe aktarın. Kayıtları bir fabrika işlevine yerleştirin; sunma giriş noktası keşif, istek başına meta veriler ve ileti sonucu alanlarını ekler.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Java için temel sunucu bileşenlerini oluşturun. Önce ana uygulama sınıfını değiştirin:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Hesap makinesi hizmetini oluşturun *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>İsteğe bağlı Java tanılama bileşenleri</summary>

Bu eklemeler sunucuyu üretim ortamı için güvenli hâle getirmez;
uzak dağıtım ek denetimler gerektirir.

Bir başlangıç yapılandırması oluşturun *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Bir sistem durumu denetleyicisi oluşturun *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Bir özel durum işleyicisi oluşturun *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Özel bir başlık oluşturun *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Aşağıdaki kodu *src/main.rs* dosyasının en üstüne ekleyin. Bu, MCP sunucunuz için gerekli kitaplıkları ve modülleri içe aktarır.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

Hesap makinesi sunucusu, iki sayıyı toplayabilen basit bir sunucu olacak. Hesap makinesi isteğini temsil edecek bir yapı oluşturalım.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Ardından, hesap makinesi sunucusunu temsil edecek bir yapı oluşturun. Bu yapı, araçları kaydetmek için kullanılan araç yönlendiricisini barındıracak.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Şimdi, `Calculator` yeni bir sunucu örneği oluşturmak için yapısını uygulayabilir ve sunucu bilgilerini sağlamak üzere sunucu işleyicisini uygulayabiliriz.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Son olarak, sunucuyu başlatmak için ana işlevi uygulamamız gerekiyor. Bu işlev, `Calculator` yapısının bir örneğini oluşturacak ve onu standart girdi/çıktı üzerinden sunacak.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Sunucu artık kendisi hakkında temel bilgiler sağlayacak şekilde hazır. Şimdi toplama işlemi gerçekleştirecek bir araç ekleyeceğiz.

### -5- Araç ve kaynak ekleme

Aşağıdaki kodu ekleyerek bir araç ve kaynak oluşturun:

#### TypeScript

Fabrika içinde, eksiksiz bir şemaya sahip bir araç ve bir kaynak şablonu kaydedin:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Araç sonuçları şunları içerir: `content`; kaynak sonuçları şunları içerir: `contents`. SDK, `resultType: "complete"` kablo sınırında ekler.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

Önceki kodda şunları yaptık:

- Şu parametreleri alan bir araç tanımladık: `add` ve `a` ; her ikisi de `b`tamsayıdır.
- Şu adlı bir kaynak oluşturduk: `greeting` parametresini alan `name`.

#### .NET

Bunu Program.cs dosyanıza ekleyin:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Araçlar önceki adımda zaten oluşturuldu.

#### Rust

İçine yeni bir araç ekleyin: `impl Calculator` bloğu:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Son kod

Sunucunun başlatılabilmesi için gereken son kodu ekleyelim:

#### TypeScript

Eski bir bağlantıyı elle bağlamak yerine fabrikayı sunun. Tamamlayın `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Aşağıdaki içeriğe sahip bir Program.cs dosyası oluşturun:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Eksiksiz ana uygulama sınıfınız şöyle görünmelidir:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Rust sunucusunun son kodu şöyle görünmelidir:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Sunucuyu test etme

Sunucuyu aşağıdaki komutla başlatın:

#### TypeScript

Bir istemci bağlamadan önce derleyin:

```sh
npm run build
```

`npm start` stdin üzerinden JSON-RPC bekler. İstemci veya Inspector bu işlemi genellikle kendisi başlatır.

#### Python

```sh
mcp run server.py
```

Sunucu, stdio üzerinden bir istemci bekler. Kendi sunucu sürecini başlatan
Inspector'ı başlatmadan önce Ctrl+C ile sunucuyu durdurun.

#### .NET

Proje dizininde:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Sunucuyu biçimlendirmek ve çalıştırmak için aşağıdaki komutları kullanın:

```sh
cargo fmt
cargo run
```

### -8- Inspector ile çalıştırma

Inspector, sunucunuzu başlatıp onunla etkileşim kurmanıza olanak tanıyan harika bir araçtır; böylece çalıştığını test edebilirsiniz. Haydi başlatalım:

> [!NOTE]
> "command" alanı farklı görünebilir; çünkü bu alan, sunucuyu kullandığınız belirli çalışma zamanı ortamında çalıştırma komutunu içerir/

#### TypeScript

Modern keşif etkin olarak Inspector 2.18.0'ı çalıştırın:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Protokol dönemini seçin **modern** değerini Inspector kullanıcı arayüzünde de seçin. İstemcinin şu değeri sabitlemesi gerekir: `2026-07-28`; SDK istemcisinin varsayılanı legacy'dir.

#### Python

Şu dosyanın bulunduğu dizinden `server.py`, sabitlenmiş Inspector'ı başlatın:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Komutları ve bağımsız değişkenleri yapılandırmanıza olanak tanıyan bir araç veya IDE kullanıyorsanız, 
şunu ayarladığınızdan emin olun: `python` şu `Command` alanında ve `server.py` olarak `Arguments`. Bu, betiğin doğru çalışmasını sağlar.

#### .NET

Proje dizininde:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Hesap makinesi sunucunuzun çalıştığından emin olun, ardından Inspector'ı başlatın:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector web arayüzünde:

1. Taşıma türü olarak "Streamable HTTP" seçeneğini belirleyin
2. URL'yi şu şekilde ayarlayın: `http://127.0.0.1:8080/mcp`
3. "Connect" seçeneğine tıklayın

Aşağıdaki eski Inspector 0.10.2 ekran görüntüsünde bir araç sonucu gösterilmektedir. Görüntü
güncel Java kurulumunu değil, kullanımdan kaldırılmış HTTP+SSE taşımasını gösterir.

![Inspector 0.10.2'de eski HTTP+SSE üzerinden bir bölme işleminin sonucu gösteriliyor.](../../../../translated_images/tr/tool.163d33e3ee307e20.webp)

Ardından sunucuyla etkileşim kurun.

Sonraki iki ekran görüntüsünde farklı bir stdio sunucusuyla Inspector 0.8.0 gösterilmektedir.
Bunlar yalnızca bağlantı durumunu gösterir; Java yapılandırmasını veya
güncel Inspector düzenini göstermez.

![Inspector 0.8.0'da bağlantısı kesilmiş bir stdio sunucusu ve Connect düğmesi gösteriliyor.](../../../../translated_images/tr/connect.141db0b2bd05f096.webp)

1. Sunucuya bağlanın. Aşağıdaki eski ekran görüntüsünde yeşil
   **Bağlandı** göstergesi yer alıyor.

   ![Inspector 0.8.0'da bağlı bir stdio sunucusu ve yeşil Bağlandı göstergesi gösteriliyor.](../../../../translated_images/tr/connected.73d1e042c24075d3.webp)

1. Şunu seçin: **Araçlar**, araçları listelemek için; ardından şunu seçin: `add`ve parametre değerlerini girin.

   Aşağıdaki eski stdio ekran görüntüsünde bir `add` sonucu gösterilmektedir:

   ![Inspector 0.8.0'da 7 ve 9 toplama girdileri ile 16 sonucu gösteriliyor.](../../../../translated_images/tr/ran-tool.a5a6ee878c1369ec.webp)

Tebrikler, ilk sunucunuzu oluşturup çalıştırmayı başardınız!

#### Rust

Rust sunucusunu MCP Inspector CLI ile çalıştırmak için aşağıdaki komutu kullanın:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Resmî SDK'lar

MCP, birden fazla dil için resmî SDK'lar sunar:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft ile iş birliği içinde sürdürülmektedir
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI ile iş birliği içinde sürdürülmektedir
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Resmî TypeScript uygulaması
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Resmî Python uygulaması
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Resmî Kotlin uygulaması
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI ile iş birliği içinde sürdürülmektedir
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Resmî Rust uygulaması

## Önemli noktalar

- MCP geliştirme ortamı kurmak, dile özgü SDK'larla kolaydır
- MCP sunucuları oluşturmak, açık şemalara sahip araçlar oluşturmayı ve kaydetmeyi içerir
- Güvenilir MCP uygulamaları için test ve hata ayıklama çok önemlidir

## Bilginizi sınayın

Bir istemci sunucu aracını çağırdığında ne olur? Sunucu, aracın
işleyicisini çalıştırır ve sonucu istemciye döndürür. Güvenli bir işleyici,
girdileri doğrulamalıdır.

## Örnekler

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../../../../03-GettingStarted/samples/python)
- [Rust Hesap Makinesi](../../../../03-GettingStarted/samples/rust)

## Ödev

Seçtiğiniz bir araca sahip basit bir MCP sunucusu oluşturun:

1. Aracı tercih ettiğiniz dilde uygulayın (.NET, Java, Python, TypeScript veya Rust).
2. Girdi parametrelerini ve dönüş değerlerini tanımlayın.
3. Sunucunun beklendiği gibi çalıştığından emin olmak için Inspector aracını çalıştırın.
4. Uygulamayı çeşitli girdilerle test edin.

## Çözüm

[Çözüm](./solution/README.md)

## Ek kaynaklar

- [Azure üzerinde Model Context Protocol kullanarak aracı oluşturma](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Sırada ne var?

Sonraki: [MCP İstemcilerini kullanmaya başlama](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->