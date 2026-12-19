# Memulai MCP

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan.
**Prasyarat:** [Konsep inti](../../01-CoreConcepts/README.md) dan dasar-dasar
pemrograman dalam bahasa pilihan Anda.

**Panduan:** [Sebelumnya: Konsep inti](../../01-CoreConcepts/README.md) |
[Berikutnya: Membuat klien](../02-client/README.md).

Selamat datang di langkah pertama Anda mempelajari Model Context Protocol (MCP)! Baik Anda baru mengenal MCP maupun ingin memperdalam pemahaman, panduan ini akan memandu Anda melalui proses penyiapan dan pengembangan yang penting. Anda akan mengetahui cara MCP memungkinkan integrasi yang lancar antara model AI dan aplikasi, serta mempelajari cara menyiapkan lingkungan dengan cepat untuk membangun dan menguji solusi yang didukung MCP.

> TLDR; Jika Anda membangun aplikasi AI, Anda pasti tahu bahwa Anda dapat menambahkan alat dan sumber daya lain ke LLM (model bahasa besar), agar LLM memiliki lebih banyak pengetahuan. Namun, jika Anda menempatkan alat dan sumber daya tersebut di server, kemampuan aplikasi dan server dapat digunakan oleh klien mana pun/tanpa LLM.

## Ringkasan

Pelajaran ini memandu Anda membuat dan menguji server MCP dasar. Pelajaran
berikutnya memperkenalkan klien yang terhubung ke server tersebut.

Model Context Protocol (MCP) adalah protokol terbuka yang menstandarkan cara aplikasi menyediakan konteks bagi LLM. Anggap MCP seperti port USB-C untuk aplikasi AI—protokol ini menyediakan cara standar untuk menghubungkan model AI ke berbagai sumber data dan alat.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menyiapkan lingkungan pengembangan MCP dalam C#, Java, Python, TypeScript, dan Rust
- Membangun server MCP lokal dengan alat dan sumber daya khusus bahasa
- Menguji server dan mengatasi masalah penyiapan umum

## Menyiapkan Lingkungan MCP Anda

Sebelum mulai bekerja dengan MCP, penting untuk menyiapkan lingkungan pengembangan dan memahami alur kerja dasar. Bagian ini akan memandu Anda melalui langkah-langkah penyiapan awal agar Anda dapat memulai dengan lancar menggunakan MCP.

### Prasyarat

Sebelum mulai mengembangkan MCP, pastikan Anda memiliki:

- **Lingkungan Pengembangan**: Untuk bahasa pilihan Anda (C#, Java, Python, TypeScript, atau Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, atau editor kode modern lainnya
- **Manajer Paket**: NuGet, Maven/Gradle, pip, npm/yarn, atau Cargo
- **Kunci API**: Tidak diperlukan untuk server lokal. Contoh yang memanggil layanan AI
  mungkin memerlukan kunci; jangan pernah memasukkannya ke kontrol sumber.

## Struktur Server MCP Dasar

Server MCP biasanya mencakup:

- **Konfigurasi Server**: Atur port, autentikasi, dan pengaturan lainnya
- **Sumber daya**: Data dan konteks yang tersedia bagi LLM
- **Alat**: Fungsionalitas yang dapat dipanggil oleh model
- **Prompt**: Templat untuk membuat atau menyusun teks

Dalam latihan ini, Anda akan membuat server, mendaftarkan alat, dan menjalankannya untuk
menangani permintaan. Contoh TypeScript juga mendaftarkan sumber daya sapaan
dan prompt peninjauan kode.

### Seperti apa satu permintaan dan respons

SDK menyusun amplop JSON-RPC untuk Anda, tetapi ada baiknya mengenalinya
saat membaca log atau jejak Inspector. Berikut `tools/call` permintaan untuk
`add` alat yang akan Anda bangun, diikuti hasilnya. Bentuknya sesuai dengan
transkrip di kawat bersama [yang digunakan kursus ini](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Kolom | Artinya |
| --- | --- |
| `jsonrpc`, `id` | Pembingkaian JSON-RPC 2.0. Respons mengulangi ID permintaan `id` agar klien dapat mencocokkannya. Percobaan ulang menggunakan ID baru `id`. |
| `method`, `params.name`, `params.arguments` | Tindakan: panggil alat `add` dengan argumen berikut. |
| `_meta` › `protocolVersion` | Wajib ada di setiap permintaan. Server menjawab `-32022` jika tidak mendukung versi tersebut. |
| `_meta` › `clientCapabilities` | Wajib ada di setiap permintaan, bahkan jika kosong. Server TIDAK BOLEH menyimpulkan kemampuan dari permintaan sebelumnya. |
| `_meta` › `clientInfo` | Opsional. Klien SEBAIKNYA mengirimkannya. Nilainya dilaporkan sendiri dan tidak diverifikasi, sehingga server SEBAIKNYA TIDAK menggunakannya untuk keputusan keamanan. Kredensial dikirim melalui transport, seperti header HTTP `Authorization` , bukan di sini. |
| `result.resultType` | Wajib ada pada hasil dalam 2026-07-28. `complete` berarti ini jawaban akhir. |
| `result.content` | Keluaran alat. Pemanggilan alat yang gagal tetap merupakan hasil, dengan `isError: true`. |
| `result._meta` › `serverInfo` | Opsional. Server SEBAIKNYA mengirimkannya; nilainya dilaporkan sendiri, seperti `clientInfo`. |

Tidak ada `initialize` jabat tangan sebelum permintaan ini dan tidak ada ID sesi: setiap
permintaan membawa versinya sendiri dan kemampuan. Melalui HTTP, nilai yang sama
juga dicerminkan dalam `Mcp-Method`, `Mcp-Name`, serta `MCP-Protocol-Version`
header, yang akan Anda pelajari di [HTTP streaming](../06-http-streaming/README.md).
Untuk daftar lengkap kolom per permintaan, lihat
[Kolom umum: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Pengujian dan Debugging

Sebelum mulai menguji server MCP, penting untuk memahami alat yang tersedia dan praktik terbaik untuk debugging. Pengujian yang efektif memastikan server Anda berperilaku sesuai harapan dan membantu Anda mengidentifikasi serta mengatasi masalah dengan cepat. Bagian berikut menguraikan pendekatan yang disarankan untuk memvalidasi implementasi MCP Anda.

MCP menyediakan alat untuk membantu menguji dan men-debug server:

- **Alat Inspector**, antarmuka grafis ini memungkinkan Anda terhubung ke server serta menguji alat, prompt, dan sumber daya.
- **curl**, Anda juga dapat terhubung ke server menggunakan alat baris perintah seperti curl atau klien lain yang dapat membuat dan menjalankan perintah HTTP.

### Menggunakan MCP Inspector

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) adalah alat pengujian visual yang membantu Anda:

1. **Menemukan Kemampuan Server**: Mendeteksi sumber daya, alat, dan prompt yang tersedia secara otomatis
2. **Menguji Eksekusi Alat**: Mencoba berbagai parameter dan melihat respons secara langsung
3. **Melihat Metadata Server**: Memeriksa informasi, skema, dan konfigurasi server

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Jalankan ini dari solusi [TypeScript yang sudah dibangun](./solution/typescript/README.md).
Pilih era protokol modern di Inspector, lalu hubungkan ke server dan
daftarkan alatnya. Jika versi 2.18.0 tidak tersedia di registri npm Anda, lihat
pelajaran [Inspector](../13-mcp-inspector/README.md#installation) untuk alternatif
rilis resmi.

Tangkapan layar Inspector 0.8.0 yang lebih lama ini memperlihatkan server stdio yang terhubung:
indikator **Terhubung** berwarna hijau terlihat. Tata letak dan tabnya bukan
acuan untuk Inspector 2.18.0.

![Inspector 0.8.0 memperlihatkan server stdio yang terhubung dan indikator Terhubung berwarna hijau.](../../../../translated_images/id/connected.73d1e042c24075d3.webp)

## Masalah Penyiapan Umum dan Solusinya

| Masalah | Solusi yang Mungkin |
|-------|-------------------|
| Koneksi ditolak | Periksa apakah server berjalan dan port sudah benar |
| Kesalahan eksekusi alat | Tinjau validasi parameter dan penanganan kesalahan |
| Kegagalan autentikasi | Verifikasi kunci API dan izin |
| Kesalahan validasi skema | Pastikan parameter sesuai dengan skema yang ditentukan |
| Server tidak dapat dimulai | Periksa konflik port atau dependensi yang hilang |
| Kesalahan CORS | Konfigurasikan header CORS yang tepat untuk permintaan lintas asal |
| Masalah autentikasi | Verifikasi validitas token dan izin |

## Pengembangan Lokal

Untuk pengembangan lokal, klien dapat menjalankan server sebagai subproses dan
bertukar pesan melalui masukan dan keluaran standar (stdio). Solusi
[TypeScript](./solution/typescript/README.md) menjelaskan cara membangun
dan menjalankannya. Server menunggu pesan MCP di stdin dan tidak membuka port HTTP;
jangan coba menghubungkannya dengan URL browser.

## Membangun Server MCP Pertama Anda

Kita telah membahas [Konsep inti](../../01-CoreConcepts/README.md) dalam pelajaran sebelumnya; sekarang saatnya menerapkan pengetahuan tersebut.

### Kemampuan server

Sebelum mulai menulis kode, mari ingat kembali hal-hal yang dapat dilakukan server:

Contohnya, server MCP dapat:

- Mengakses berkas dan basis data lokal
- Terhubung ke API jarak jauh
- Melakukan komputasi
- Berintegrasi dengan alat dan layanan lain
- Menyediakan antarmuka pengguna untuk berinteraksi

Baik, setelah mengetahui apa yang dapat kita lakukan dengannya, mari mulai menulis kode.

## Latihan: Membuat server

Pilih satu bahasa dan ikuti bagian yang sesuai pada setiap langkah. Untuk membuat server:

- Instal SDK MCP.
- Buat proyek dan siapkan struktur proyek.
- Tulis kode server.
- Uji server.

### -1- Membuat proyek

#### TypeScript

Gunakan solusi [TypeScript](solution/typescript/README.md)yang sudah disertakan, atau buat proyek modul ES baru:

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

Untuk Java, buat proyek Spring Boot:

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

Ekstrak berkas zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Tambahkan konfigurasi lengkap berikut ke berkas *pom.xml* :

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
2.2.0, dan Java 25. Repositori snapshot maupun milestone tidak diperlukan.

Pilih protokol modern mandiri yang disajikan di `/mcp`, dalam
*src/main/resources/application.properties*. Jangan mengandalkan transport
default atau menggantinya dengan mode Streamable HTTP lama yang berbasis sesi:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Untuk server HTTP lokal, salin berkas yang sudah disertakan
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ke jalur paket yang sama di proyek Anda. Berkas ini memvalidasi header Host dan Origin
untuk akses loopback. Server ini adalah contoh lokal, bukan untuk penerapan jarak jauh
yang aman.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Menambahkan dependensi

Setelah membuat proyek, mari tambahkan dependensinya:

#### TypeScript

Gunakan Node.js 26.14.0 LTS. Instal SDK terpisah, bukan paket monolitik lama:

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

Di macOS atau Linux, aktifkan lingkungan dengan `source venv/bin/activate`
sebagai gantinya.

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

### -3- Membuat berkas proyek

#### TypeScript

Paket [solusi](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) mencakup berkas lock dan skrip build yang dapat direproduksi. Gunakan skrip `tsconfig.json`, buat `src/index.ts`, dan build dengan `npm run build`.

#### Python

Buat berkas bernama *server.py* di editor Anda.

#### .NET

Instal paket NuGet yang diperlukan (pelajaran ini menggunakan .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Untuk proyek Java Spring Boot, struktur proyek dibuat secara otomatis.

#### Rust

Untuk Rust, berkas *src/main.rs* dibuat secara default saat Anda menjalankan `cargo init`. Buka berkas tersebut dan hapus kode bawaannya.

### -4- Membuat kode server

#### TypeScript

Impor server modern dan entri penyaji. Tempatkan pendaftaran dalam factory; entri penyaji menambahkan penemuan, metadata per permintaan, dan kolom hasil pada kawat.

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

Untuk Java, buat komponen inti server. Pertama, ubah kelas aplikasi utama:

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

Buat layanan kalkulator *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Komponen diagnostik Java opsional</summary>

Penambahan ini tidak mengamankan server
untuk produksi; penerapan jarak jauh memerlukan kontrol tambahan.

Buat konfigurasi startup *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Buat pengendali kesehatan *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Buat penangan pengecualian *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Buat banner khusus *src/main/resources/banner.txt*:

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

Tambahkan kode berikut di bagian atas *src/main.rs* file ini. Ini mengimpor pustaka dan modul yang diperlukan untuk server MCP Anda.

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

Server kalkulator akan dibuat sederhana, yaitu dapat menjumlahkan dua angka. Mari buat struct untuk merepresentasikan permintaan kalkulator.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Selanjutnya, buat struct untuk merepresentasikan server kalkulator. Struct ini akan menyimpan tool router, yang digunakan untuk mendaftarkan tool.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Sekarang, kita dapat mengimplementasikan `Calculator` struct untuk membuat instance server baru dan mengimplementasikan handler server guna menyediakan informasi server.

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

Terakhir, kita perlu mengimplementasikan fungsi main untuk memulai server. Fungsi ini akan membuat instance `Calculator` struct dan menyajikannya melalui input standar/output.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Server kini telah disiapkan untuk menyediakan informasi dasar tentang dirinya. Selanjutnya, kita akan menambahkan tool untuk melakukan penjumlahan.

### -5- Menambahkan tool dan resource

Tambahkan tool dan resource dengan menambahkan kode berikut:

#### TypeScript

Di dalam factory, daftarkan tool dengan skema lengkap dan template resource:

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

Hasil tool berisi `content`; hasil resource berisi `contents`. SDK menambahkan `resultType: "complete"` di batas wire.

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

Dalam kode sebelumnya, kita telah:

- Mendefinisikan tool `add` yang menerima parameter `a` dan `b`, keduanya bilangan bulat.
- Membuat resource bernama `greeting` yang menerima parameter `name`.

#### .NET

Tambahkan ini ke file Program.cs Anda:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Tool sudah dibuat pada langkah sebelumnya.

#### Rust

Tambahkan tool baru di dalam blok `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Kode akhir

Mari tambahkan kode terakhir yang diperlukan agar server dapat dimulai:

#### TypeScript

Sajikan factory alih-alih merangkai koneksi lama secara manual. Lengkapi `src/index.ts`:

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

Buat file Program.cs dengan konten berikut:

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

Kelas aplikasi utama Anda yang lengkap seharusnya terlihat seperti ini:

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

Kode akhir untuk server Rust seharusnya terlihat seperti ini:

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

### -7- Menguji server

Mulai server dengan perintah berikut:

#### TypeScript

Build sebelum menghubungkan klien:

```sh
npm run build
```

`npm start` menunggu JSON-RPC melalui stdin. Klien atau Inspector biasanya meluncurkan proses ini sendiri.

#### Python

```sh
mcp run server.py
```

Server menunggu klien melalui stdio. Hentikan dengan Ctrl+C sebelum memulai
Inspector, yang meluncurkan proses servernya sendiri.

#### .NET

Dari direktori proyek:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Jalankan perintah berikut untuk memformat dan menjalankan server:

```sh
cargo fmt
cargo run
```

### -8- Menjalankan dengan inspector

Inspector adalah tool hebat yang dapat memulai server dan memungkinkan Anda berinteraksi dengannya untuk menguji apakah server berfungsi. Mari kita mulai:

> [!NOTE]
> tampilan kolom "command" mungkin berbeda karena berisi perintah untuk menjalankan server dengan runtime tertentu yang Anda gunakan/

#### TypeScript

Jalankan Inspector 2.18.0 dengan penemuan modern diaktifkan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Pilih era protokol **modern** juga di UI Inspector. Klien harus menetapkan `2026-07-28`; default klien SDK adalah legacy.

#### Python

Dari direktori yang berisi `server.py`, mulai Inspector yang versinya telah ditetapkan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Jika Anda menggunakan tool atau IDE yang memungkinkan Anda mengonfigurasi perintah dan argumen untuk menjalankan skrip, 
pastikan untuk menetapkan `python` di kolom `Command` dan `server.py` sebagai `Arguments`. Ini memastikan skrip berjalan dengan benar.

#### .NET

Dari direktori proyek:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Pastikan server kalkulator Anda berjalan, lalu mulai Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Di antarmuka web Inspector:

1. Pilih "Streamable HTTP" sebagai jenis transport
2. Atur URL ke: `http://127.0.0.1:8080/mcp`
3. Klik "Connect"

Tangkapan layar Inspector 0.10.2 yang lebih lama berikut menunjukkan hasil tool. Tangkapan layar ini
menampilkan transport HTTP+SSE yang sudah tidak digunakan lagi, bukan pengaturan Java saat ini di atas.

![Inspector 0.10.2 menampilkan hasil pembagian melalui HTTP+SSE lama.](../../../../translated_images/id/tool.163d33e3ee307e20.webp)

Selanjutnya, berinteraksilah dengan server.

Dua tangkapan layar berikutnya menampilkan Inspector 0.8.0 dengan server stdio yang berbeda.
Keduanya hanya menunjukkan status koneksi, bukan konfigurasi Java atau
tata letak Inspector saat ini.

![Inspector 0.8.0 menampilkan server stdio yang terputus dan tombol Connect.](../../../../translated_images/id/connect.141db0b2bd05f096.webp)

1. Hubungkan ke server. Tangkapan layar lama di bawah ini menampilkan indikator
   **Terhubung** .

   ![Inspector 0.8.0 menampilkan server stdio yang terhubung dan indikator Terhubung berwarna hijau.](../../../../translated_images/id/connected.73d1e042c24075d3.webp)

1. Pilih **Tools**, untuk menampilkan daftar tool, pilih `add`, lalu isi nilai parameter.

   Tangkapan layar stdio lama di bawah ini menunjukkan hasil `add` :

   ![Inspector 0.8.0 menampilkan input penjumlahan 7 dan 9 serta hasil 16.](../../../../translated_images/id/ran-tool.a5a6ee878c1369ec.webp)

Selamat, Anda berhasil membuat dan menjalankan server pertama Anda!

#### Rust

Untuk menjalankan server Rust dengan CLI MCP Inspector, gunakan perintah berikut:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK resmi

MCP menyediakan SDK resmi untuk berbagai bahasa:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Dikelola bersama Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Dikelola bersama Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Implementasi resmi TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Implementasi resmi Python
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Implementasi resmi Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Dikelola bersama Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Implementasi resmi Rust

## Hal-hal penting

- Menyiapkan lingkungan pengembangan MCP mudah dilakukan dengan SDK khusus bahasa
- Membangun server MCP mencakup pembuatan dan pendaftaran tool dengan skema yang jelas
- Pengujian dan penelusuran kesalahan sangat penting untuk implementasi MCP yang andal

## Uji pemahaman Anda

Apa yang terjadi ketika klien memanggil tool server? Server menjalankan
handler tool dan mengembalikan hasilnya kepada klien. Handler yang aman harus memvalidasi
inputnya.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Tugas

Buat server MCP sederhana dengan tool pilihan Anda:

1. Implementasikan tool dalam bahasa pilihan Anda (.NET, Java, Python, TypeScript, atau Rust).
2. Tentukan parameter input dan nilai yang dikembalikan.
3. Jalankan tool Inspector untuk memastikan server berfungsi sebagaimana mestinya.
4. Uji implementasi dengan berbagai input.

## Solusi

[Solusi](./solution/README.md)

## Sumber daya tambahan

- [Membangun Agen menggunakan Model Context Protocol di Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Selanjutnya

Berikutnya: [Memulai dengan Klien MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->