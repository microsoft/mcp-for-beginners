# Bermula dengan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Konsep teras](../../01-CoreConcepts/README.md) dan asas
pengaturcaraan dalam bahasa pilihan anda.

**Perjalanan:** [Sebelumnya: Konsep teras](../../01-CoreConcepts/README.md) |
[Seterusnya: Cipta klien](../02-client/README.md).

Selamat datang ke langkah pertama anda dengan Model Context Protocol (MCP)! Sama ada anda baru mengenali MCP atau ingin memperdalam pemahaman anda, panduan ini akan membimbing anda melalui proses persediaan dan pembangunan yang penting. Anda akan mengetahui cara MCP membolehkan penyepaduan lancar antara model AI dengan aplikasi, serta mempelajari cara menyediakan persekitaran anda dengan cepat untuk membina dan menguji penyelesaian berkuasa MCP.

> Ringkasnya; Jika anda membina aplikasi AI, anda tahu bahawa anda boleh menambahkan alat dan sumber lain pada LLM anda (model bahasa besar), supaya LLM lebih berpengetahuan. Namun, jika anda meletakkan alat dan sumber tersebut pada pelayan, aplikasi dan keupayaan pelayan boleh digunakan oleh mana-mana klien/tanpa LLM.

## Gambaran keseluruhan

Pelajaran ini membimbing anda membina dan menguji pelayan MCP asas. Pelajaran
seterusnya memperkenalkan klien yang bersambung kepadanya.

Model Context Protocol (MCP) ialah protokol terbuka yang menyeragamkan cara aplikasi menyediakan konteks kepada LLM. Anggap MCP seperti port USB-C untuk aplikasi AI - ia menyediakan cara yang diseragamkan untuk menyambungkan model AI kepada pelbagai sumber data dan alat.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menyediakan persekitaran pembangunan untuk MCP dalam C#, Java, Python, TypeScript dan Rust
- Membina pelayan MCP setempat dengan alat dan sumber khusus bahasa
- Menguji pelayan dan menyelesaikan masalah persediaan yang lazim

## Menyediakan Persekitaran MCP Anda

Sebelum mula menggunakan MCP, penting untuk menyediakan persekitaran pembangunan dan memahami aliran kerja asas. Bahagian ini akan membimbing anda melalui langkah persediaan awal untuk memastikan permulaan yang lancar dengan MCP.

### Prasyarat

Sebelum mendalami pembangunan MCP, pastikan anda mempunyai:

- **Persekitaran Pembangunan**: Untuk bahasa pilihan anda (C#, Java, Python, TypeScript atau Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm atau mana-mana editor kod moden
- **Pengurus Pakej**: NuGet, Maven/Gradle, pip, npm/yarn atau Cargo
- **Kunci API**: Tidak diperlukan untuk pelayan setempat. Contoh yang memanggil perkhidmatan AI
  mungkin memerlukan kunci; jangan sekali-kali serahkannya ke kawalan sumber.

## Struktur Pelayan MCP Asas

Pelayan MCP lazimnya merangkumi:

- **Konfigurasi Pelayan**: Persediaan port, pengesahan dan tetapan lain
- **Sumber**: Data dan konteks yang disediakan kepada LLM
- **Alat**: Fungsi yang boleh dipanggil oleh model
- **Prompt**: Templat untuk menjana atau menyusun teks

Dalam latihan ini, anda akan mencipta pelayan, mendaftarkan alat dan memulakannya untuk
mengendalikan permintaan. Contoh TypeScript turut mendaftarkan sumber sapaan
dan prompt semakan kod.

### Rupa satu permintaan dan respons

SDK membina sampul JSON-RPC untuk anda, tetapi ada baiknya anda mengenalinya
apabila membaca log atau jejak Inspector. Berikut ialah `tools/call` permintaan untuk
`add` alat yang akan anda bina, diikuti hasilnya. Bentuknya sepadan dengan
transkrip wayar [kongsi kursus](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Medan | Maksudnya |
| --- | --- |
| `jsonrpc`, `id` | Pembingkaian JSON-RPC 2.0. Respons mengulangi `id` permintaan supaya klien dapat memadankannya. Percubaan semula menggunakan `id`. |
| `method`, `params.name`, `params.arguments` | Tindakan: panggil alat `add` dengan argumen ini. |
| `_meta` › `protocolVersion` | Wajib ada pada setiap permintaan. Pelayan menjawab `-32022` jika tidak menyokong versi tersebut. |
| `_meta` › `clientCapabilities` | Wajib ada pada setiap permintaan, walaupun kosong. Pelayan TIDAK BOLEH membuat inferens tentang keupayaan daripada permintaan terdahulu. |
| `_meta` › `clientInfo` | Pilihan. Klien SEPATUTNYA menghantarnya. Maklumat ini dilaporkan sendiri dan tidak disahkan, jadi pelayan TIDAK SEPATUTNYA menggunakannya untuk keputusan keselamatan. Bukti kelayakan dihantar melalui pengangkutan, seperti pengepala HTTP `Authorization` , bukan di sini. |
| `result.resultType` | Wajib ada dalam hasil 2026-07-28. `complete` bermaksud ini jawapan terakhir. |
| `result.content` | Output alat. Panggilan alat yang gagal tetap merupakan hasil, dengan `isError: true`. |
| `result._meta` › `serverInfo` | Pilihan. Pelayan SEPATUTNYA menghantarnya; maklumat ini dilaporkan sendiri, seperti `clientInfo`. |

Tiada `initialize` jabat tangan sebelum permintaan ini dan tiada ID sesi: setiap
permintaan membawa versi dan keupayaannya sendiri. Melalui HTTP, nilai yang sama
juga dicerminkan dalam pengepala `Mcp-Method`, `Mcp-Name`dan `MCP-Protocol-Version`
, yang akan anda temui dalam [penstriman HTTP](../06-http-streaming/README.md).
Untuk senarai penuh medan bagi setiap permintaan, lihat
[Medan umum: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Pengujian dan Penyahpepijatan

Sebelum mula menguji pelayan MCP anda, penting untuk memahami alat yang tersedia dan amalan terbaik untuk penyahpepijatan. Pengujian yang berkesan memastikan pelayan anda berfungsi seperti yang dijangka serta membantu anda mengenal pasti dan menyelesaikan masalah dengan cepat. Bahagian berikut menghuraikan pendekatan yang disyorkan untuk mengesahkan pelaksanaan MCP anda.

MCP menyediakan alat untuk membantu anda menguji dan menyahpepijat pelayan:

- **Alat Inspector**, antara muka grafik ini membolehkan anda bersambung ke pelayan dan menguji alat, prompt serta sumber anda.
- **curl**, anda juga boleh bersambung ke pelayan menggunakan alat baris perintah seperti curl atau klien lain yang boleh mencipta dan menjalankan perintah HTTP.

### Menggunakan MCP Inspector

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ialah alat pengujian visual yang membantu anda:

1. **Mengesan Keupayaan Pelayan**: Mengesan sumber, alat dan prompt yang tersedia secara automatik
2. **Menguji Pelaksanaan Alat**: Mencuba parameter yang berbeza dan melihat respons masa nyata
3. **Melihat Metadata Pelayan**: Memeriksa maklumat, skema dan konfigurasi pelayan

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Jalankan ini daripada penyelesaian TypeScript [penyelesaian TypeScript](./solution/typescript/README.md).
Pilih era protokol moden dalam Inspector, kemudian sambung ke pelayan dan
senaraikan alatnya. Jika versi 2.18.0 tidak tersedia dalam daftar npm anda, lihat
pelajaran [Inspector](../13-mcp-inspector/README.md#installation) untuk alternatif keluaran
rasmi.

Tangkapan skrin Inspector 0.8.0 yang lebih lama ini menunjukkan pelayan stdio yang bersambung:
penunjuk **Bersambung** berwarna hijau kelihatan. Reka letak dan tabnya bukan
rujukan untuk Inspector 2.18.0.

![Inspector 0.8.0 menunjukkan pelayan stdio yang bersambung dan penunjuk Bersambung berwarna hijau.](../../../../translated_images/ms/connected.73d1e042c24075d3.webp)

## Masalah Persediaan Lazim dan Penyelesaiannya

| Masalah | Penyelesaian yang Mungkin |
|-------|-------------------|
| Sambungan ditolak | Periksa sama ada pelayan sedang berjalan dan portnya betul |
| Ralat pelaksanaan alat | Semak pengesahan parameter dan pengendalian ralat |
| Kegagalan pengesahan | Sahkan kunci API dan keizinan |
| Ralat pengesahan skema | Pastikan parameter sepadan dengan skema yang ditakrifkan |
| Pelayan tidak bermula | Periksa konflik port atau kebergantungan yang tiada |
| Ralat CORS | Konfigurasikan pengepala CORS yang betul untuk permintaan merentas asal |
| Masalah pengesahan | Sahkan kesahan token dan keizinan |

## Pembangunan Setempat

Untuk pembangunan setempat, klien boleh memulakan pelayan sebagai subproses dan
bertukar-tukar mesej melalui input dan output standard (stdio). Penyelesaian
[TypeScript](./solution/typescript/README.md) menerangkan cara membina
dan menjalankannya. Ia menunggu mesej MCP pada stdin dan tidak membuka port HTTP;
jangan cuba menyambung kepadanya menggunakan URL pelayar.

## Membina Pelayan MCP Pertama Anda

Kita telah membincangkan [Konsep teras](../../01-CoreConcepts/README.md) dalam pelajaran terdahulu; kini tiba masanya untuk menggunakan pengetahuan itu.

### Perkara yang boleh dilakukan oleh pelayan

Sebelum mula menulis kod, mari kita ingat semula perkara yang boleh dilakukan oleh pelayan:

Contohnya, pelayan MCP boleh:

- Mengakses fail dan pangkalan data setempat
- Bersambung kepada API jauh
- Melakukan pengiraan
- Bersepadu dengan alat dan perkhidmatan lain
- Menyediakan antara muka pengguna untuk interaksi

Baiklah, sekarang kita tahu perkara yang boleh kita lakukan dengannya, mari mula menulis kod.

## Latihan: Mencipta pelayan

Pilih satu bahasa dan ikuti bahagiannya pada setiap langkah. Untuk mencipta pelayan:

- Pasang SDK MCP.
- Cipta projek dan sediakan struktur projek.
- Tulis kod pelayan.
- Uji pelayan.

### -1- Cipta projek

#### TypeScript

Gunakan penyelesaian TypeScript [penyelesaian TypeScript](solution/typescript/README.md), atau cipta projek modul ES baharu:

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

Untuk Java, cipta projek Spring Boot:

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

Ekstrak fail zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Tambahkan konfigurasi lengkap berikut pada fail *pom.xml* :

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

Contoh yang disertakan menggunakan Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 dan Java 25. Repositori snapshot atau milestone tidak diperlukan.

Pilih protokol moden kendiri, yang disediakan pada `/mcp`, dalam
*src/main/resources/application.properties*. Jangan bergantung pada pengangkutan
lalai atau menggantikannya dengan mod Streamable HTTP berasaskan sesi legasi:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Untuk pelayan HTTP setempat, salin
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
yang disertakan ke laluan pakej yang sama dalam projek anda. Ia mengesahkan pengepala Host dan Origin
untuk akses gelung balik. Pelayan ini ialah contoh setempat, bukan pemasangan
jauh yang selamat.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Tambah kebergantungan

Setelah projek anda dicipta, mari tambah kebergantungan seterusnya:

#### TypeScript

Gunakan Node.js 26.14.0 LTS. Pasang SDK berasingan, bukan pakej monolitik legasi:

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

Pada macOS atau Linux, aktifkan persekitaran dengan `source venv/bin/activate`
sebaliknya.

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

### -3- Cipta fail projek

#### TypeScript

Pakej [penyelesaian](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) merangkumi fail kunci yang boleh dihasilkan semula dan skrip binaan. Gunakan skrip `tsconfig.json`, cipta `src/index.ts`, dan bina menggunakan `npm run build`.

#### Python

Cipta fail bernama *server.py* dalam editor anda.

#### .NET

Pasang pakej NuGet yang diperlukan (pelajaran ini menggunakan .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Bagi projek Java Spring Boot, struktur projek dicipta secara automatik.

#### Rust

Untuk Rust, fail *src/main.rs* dicipta secara lalai apabila anda menjalankan `cargo init`. Buka fail itu dan padamkan kod lalai.

### -4- Cipta kod pelayan

#### TypeScript

Import pelayan moden dan titik masuk penyediaan. Letakkan pendaftaran dalam kilang; titik masuk penyediaan menambahkan penemuan, metadata bagi setiap permintaan dan medan hasil wayar.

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

Untuk Java, cipta komponen teras pelayan. Mula-mula, ubah suai kelas aplikasi utama:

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

Cipta perkhidmatan kalkulator *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Komponen diagnostik Java pilihan</summary>

Tambahan ini tidak melindungi pelayan
untuk kegunaan produksi; pemasangan jauh memerlukan kawalan tambahan.

Cipta konfigurasi permulaan *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Cipta pengawal kesihatan *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Cipta pengendali pengecualian *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Cipta sepanduk tersuai *src/main/resources/banner.txt*:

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

Tambahkan kod berikut pada bahagian atas fail *src/main.rs* . Fail ini mengimport pustaka dan modul yang diperlukan untuk pelayan MCP anda.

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

Pelayan kalkulator ini akan menjadi pelayan ringkas yang boleh menjumlahkan dua nombor. Mari cipta struct untuk mewakili permintaan kalkulator.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Seterusnya, cipta struct untuk mewakili pelayan kalkulator. Struct ini akan menyimpan penghala alat, yang digunakan untuk mendaftarkan alat.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Kini, kita boleh melaksanakan `Calculator` struct untuk mencipta tika pelayan yang baharu dan melaksanakan pengendali pelayan bagi menyediakan maklumat pelayan.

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

Akhir sekali, kita perlu melaksanakan fungsi utama untuk memulakan pelayan. Fungsi ini akan mencipta tika `Calculator` struct dan menyediakannya melalui input standard/output.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Pelayan kini telah disediakan untuk memberikan maklumat asas tentang dirinya. Seterusnya, kita akan menambah alat untuk melakukan penambahan.

### -5- Menambah alat dan sumber

Tambahkan alat dan sumber dengan menambah kod berikut:

#### TypeScript

Di dalam kilang, daftarkan alat dengan skema lengkap dan templat sumber:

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

Hasil alat mengandungi `content`; hasil sumber mengandungi `contents`. SDK menambah `resultType: "complete"` pada sempadan protokol.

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

Dalam kod sebelumnya, kita telah:

- Menentukan alat `add` yang menerima parameter `a` dan `b`, kedua-duanya integer.
- Mencipta sumber bernama `greeting` yang menerima parameter `name`.

#### .NET

Tambahkan ini pada fail Program.cs anda:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Alat telah dicipta dalam langkah sebelumnya.

#### Rust

Tambahkan alat baharu di dalam blok `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Kod akhir

Mari tambahkan kod terakhir yang diperlukan supaya pelayan boleh dimulakan:

#### TypeScript

Sediakan kilang, bukannya menyambungkan sambungan legasi secara manual. Lengkapkan `src/index.ts`:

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

Cipta fail Program.cs dengan kandungan berikut:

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

Kelas aplikasi lengkap anda sepatutnya kelihatan seperti ini:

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

Kod akhir untuk pelayan Rust sepatutnya kelihatan seperti ini:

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

### -7- Menguji pelayan

Mulakan pelayan dengan arahan berikut:

#### TypeScript

Bina sebelum menyambungkan klien:

```sh
npm run build
```

`npm start` menunggu JSON-RPC pada stdin. Klien atau Inspector biasanya melancarkan proses ini sendiri.

#### Python

```sh
mcp run server.py
```

Pelayan menunggu klien melalui stdio. Hentikannya dengan Ctrl+C sebelum memulakan
Inspector, yang melancarkan proses pelayannya sendiri.

#### .NET

Dari direktori projek:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Jalankan arahan berikut untuk memformat dan menjalankan pelayan:

```sh
cargo fmt
cargo run
```

### -8- Menjalankan menggunakan Inspector

Inspector ialah alat yang hebat untuk memulakan pelayan anda dan membolehkan anda berinteraksi dengannya supaya anda boleh menguji sama ada ia berfungsi. Mari mulakannya:

> [!NOTE]
> Paparan dalam medan "command" mungkin berbeza kerana medan itu mengandungi arahan untuk menjalankan pelayan dengan runtime khusus anda/

#### TypeScript

Jalankan Inspector 2.18.0 dengan penemuan moden diaktifkan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Pilih era protokol **moden** dalam UI Inspector juga. Klien mesti menetapkan `2026-07-28`; tetapan lalai klien SDK ialah legasi.

#### Python

Dari direktori yang mengandungi `server.py`, mulakan Inspector yang dipinkan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Jika anda menggunakan alat atau IDE yang membolehkan anda mengkonfigurasi arahan dan argumen untuk menjalankan skrip, 
pastikan anda menetapkan `python` dalam medan `Command` dan `server.py` sebagai `Arguments`. Ini memastikan skrip berjalan dengan betul.

#### .NET

Dari direktori projek:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Pastikan pelayan kalkulator anda sedang berjalan, kemudian mulakan Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Dalam antara muka web Inspector:

1. Pilih "Streamable HTTP" sebagai jenis pengangkutan
2. Tetapkan URL kepada: `http://127.0.0.1:8080/mcp`
3. Klik "Connect"

Tangkapan skrin Inspector 0.10.2 yang lebih lama berikut menunjukkan hasil alat. Ia
menunjukkan pengangkutan HTTP+SSE yang telah ditamatkan, bukannya persediaan Java semasa di atas.

![Inspector 0.10.2 yang menunjukkan hasil pembahagian melalui HTTP+SSE legasi.](../../../../translated_images/ms/tool.163d33e3ee307e20.webp)

Seterusnya, berinteraksilah dengan pelayan.

Dua tangkapan skrin seterusnya menunjukkan Inspector 0.8.0 dengan pelayan stdio yang berbeza.
Tangkapan skrin itu hanya menunjukkan status sambungan, bukannya konfigurasi Java atau
susun atur Inspector semasa.

![Inspector 0.8.0 yang menunjukkan pelayan stdio terputus sambungan dan butang Connect.](../../../../translated_images/ms/connect.141db0b2bd05f096.webp)

1. Sambungkan kepada pelayan. Tangkapan skrin lama di bawah menunjukkan penunjuk
   **Disambungkan** berwarna hijau.

   ![Inspector 0.8.0 yang menunjukkan pelayan stdio bersambung dan penunjuk Disambungkan berwarna hijau.](../../../../translated_images/ms/connected.73d1e042c24075d3.webp)

1. Pilih **Alat**, untuk menyenaraikan alat, pilih `add`, dan isi nilai parameter.

   Tangkapan skrin stdio lama di bawah menunjukkan hasil `add` :

   ![Inspector 0.8.0 yang menunjukkan input tambah 7 dan 9 serta hasil 16.](../../../../translated_images/ms/ran-tool.a5a6ee878c1369ec.webp)

Tahniah, anda telah berjaya mencipta dan menjalankan pelayan pertama anda!

#### Rust

Untuk menjalankan pelayan Rust dengan CLI MCP Inspector, gunakan arahan berikut:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK rasmi

MCP menyediakan SDK rasmi untuk berbilang bahasa:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Diselenggarakan dengan kerjasama Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Diselenggarakan dengan kerjasama Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Pelaksanaan TypeScript rasmi
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Pelaksanaan Python rasmi
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Pelaksanaan Kotlin rasmi
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Diselenggarakan dengan kerjasama Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Pelaksanaan Rust rasmi

## Perkara utama

- Menyediakan persekitaran pembangunan MCP adalah mudah dengan SDK khusus untuk setiap bahasa
- Membina pelayan MCP melibatkan penciptaan dan pendaftaran alat dengan skema yang jelas
- Pengujian dan penyahpepijatan penting untuk pelaksanaan MCP yang boleh dipercayai

## Uji pemahaman anda

Apakah yang berlaku apabila klien memanggil alat pelayan? Pelayan menjalankan pengendali
alat tersebut dan memulangkan hasilnya kepada klien. Pengendali yang selamat mesti mengesahkan
inputnya.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Tugasan

Cipta pelayan MCP ringkas dengan alat pilihan anda:

1. Laksanakan alat dalam bahasa pilihan anda (.NET, Java, Python, TypeScript atau Rust).
2. Tentukan parameter input dan nilai pulangan.
3. Jalankan alat Inspector untuk memastikan pelayan berfungsi seperti yang dimaksudkan.
4. Uji pelaksanaan dengan pelbagai input.

## Penyelesaian

[Penyelesaian](./solution/README.md)

## Sumber tambahan

- [Bina Ejen menggunakan Model Context Protocol di Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Langkah seterusnya

Seterusnya: [Bermula dengan Klien MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->