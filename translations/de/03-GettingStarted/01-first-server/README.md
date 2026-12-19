# Erste Schritte mit MCP

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Anfänger. **Geschätzter Zeitaufwand:** 45–90 Minuten, ohne Einrichtung.
**Voraussetzung:** [Grundkonzepte](../../01-CoreConcepts/README.md) und grundlegende
Programmierkenntnisse in der Sprache Ihrer Wahl.

**Lernpfad:** [Zurück: Grundkonzepte](../../01-CoreConcepts/README.md) |
[Weiter: Client erstellen](../02-client/README.md).

Willkommen bei Ihren ersten Schritten mit dem Model Context Protocol (MCP)! Ganz gleich, ob Sie MCP neu kennenlernen oder Ihr Wissen vertiefen möchten – dieser Leitfaden führt Sie durch die grundlegenden Einrichtungs- und Entwicklungsschritte. Sie erfahren, wie MCP eine nahtlose Integration zwischen KI-Modellen und Anwendungen ermöglicht, und lernen, Ihre Umgebung schnell für die Entwicklung und das Testen MCP-gestützter Lösungen vorzubereiten.

> TL;DR: Wenn Sie KI-Anwendungen entwickeln, wissen Sie, dass Sie Ihrem LLM Tools und andere Ressourcen hinzufügen können (Large Language Model), damit das LLM mehr weiß. Wenn Sie diese Tools und Ressourcen jedoch auf einem Server bereitstellen, können die Funktionen der Anwendung und des Servers von jedem Client genutzt werden –/auch ohne LLM.

## Übersicht

Diese Lektion führt Sie durch die Entwicklung und das Testen eines einfachen MCP-Servers. Die
nächste Lektion stellt einen Client vor, der eine Verbindung zu ihm herstellt.

Das Model Context Protocol (MCP) ist ein offenes Protokoll, das standardisiert, wie Anwendungen LLMs Kontext bereitstellen. Stellen Sie sich MCP als USB-C-Anschluss für KI-Anwendungen vor – es bietet eine standardisierte Möglichkeit, KI-Modelle mit verschiedenen Datenquellen und Tools zu verbinden.

## Lernziele

Am Ende dieser Lektion können Sie:

- Entwicklungsumgebungen für MCP in C#, Java, Python, TypeScript und Rust einrichten
- Einen lokalen MCP-Server mit sprachspezifischen Tools und Ressourcen erstellen
- Den Server testen und häufige Einrichtungsprobleme beheben

## Ihre MCP-Umgebung einrichten

Bevor Sie mit MCP arbeiten, sollten Sie Ihre Entwicklungsumgebung vorbereiten und den grundlegenden Arbeitsablauf verstehen. In diesem Abschnitt werden Sie durch die ersten Einrichtungsschritte geführt, damit Sie reibungslos mit MCP starten können.

### Voraussetzungen

Bevor Sie mit der MCP-Entwicklung beginnen, stellen Sie Folgendes sicher:

- **Entwicklungsumgebung**: Für die Sprache Ihrer Wahl (C#, Java, Python, TypeScript oder Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm oder ein beliebiger moderner Code-Editor
- **Paketmanager**: NuGet, Maven/Gradle, pip, npm/yarn oder Cargo
- **API-Schlüssel**: Für den lokalen Server nicht erforderlich. Beispiele, die einen KI-
  Dienst aufrufen, benötigen möglicherweise einen Schlüssel. Checken Sie ihn niemals in die Versionsverwaltung ein.

## Grundstruktur eines MCP-Servers

Ein MCP-Server umfasst in der Regel:

- **Serverkonfiguration**: Einrichtung von Port, Authentifizierung und anderen Einstellungen
- **Ressourcen**: Daten und Kontext, die LLMs zur Verfügung gestellt werden
- **Tools**: Funktionen, die Modelle aufrufen können
- **Prompts**: Vorlagen zum Generieren oder Strukturieren von Text

In der Übung erstellen Sie einen Server, registrieren ein Tool und starten ihn, damit er
Anfragen verarbeitet. Im TypeScript-Beispiel werden außerdem eine Begrüßungsressource
und ein Prompt für Codeüberprüfungen registriert.

### So sehen eine Anfrage und eine Antwort aus

Das SDK erstellt für Sie den JSON-RPC-Umschlag. Es ist jedoch hilfreich, ihn zu erkennen,
wenn Sie Protokolle oder Inspector-Traces lesen. Hier ist eine `tools/call` Anfrage für das
`add` Tool, das Sie erstellen werden, gefolgt von dessen Ergebnis. Die Struktur entspricht dem
gemeinsamen [Wire-Transkript des Kurses](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Feld | Bedeutung |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC-2.0-Rahmen. Die Antwort wiederholt die `id` ID der Anfrage, damit der Client sie zuordnen kann. Bei einem erneuten Versuch wird eine neue ID verwendet. `id`. |
| `method`, `params.name`, `params.arguments` | Vorgehensweise: Rufen Sie das `add` Tool mit diesen Argumenten auf. |
| `_meta` › `protocolVersion` | Bei jeder Anfrage erforderlich. Der Server antwortet `-32022` mit einem Fehler, wenn er die Version nicht unterstützt. |
| `_meta` › `clientCapabilities` | Bei jeder Anfrage erforderlich, auch wenn es leer ist. Server DÜRFEN Fähigkeiten NICHT aus früheren Anfragen ableiten. |
| `_meta` › `clientInfo` | Optional. Clients SOLLTEN es senden. Es wird selbst angegeben und nicht überprüft. Server SOLLTEN es daher NICHT für Sicherheitsentscheidungen verwenden. Zugangsdaten werden über den Transport übertragen, etwa im HTTP- `Authorization` Header, niemals hier. |
| `result.resultType` | In Ergebnissen der Version 2026-07-28 erforderlich. `complete` bedeutet, dass dies die endgültige Antwort ist. |
| `result.content` | Die Tool-Ausgabe. Auch ein fehlgeschlagener Tool-Aufruf ist ein Ergebnis, mit `isError: true`. |
| `result._meta` › `serverInfo` | Optional. Server SOLLTEN es senden. Es wird wie `clientInfo`. |

selbst angegeben. `initialize` Vor dieser Anfrage gibt es keinen Handshake und keine Sitzungs-ID: Jede
Anfrage enthält ihre eigene Version und ihre eigenen Fähigkeiten. Über HTTP werden dieselben Werte
auch in den `Mcp-Method`, `Mcp-Name`Headern `MCP-Protocol-Version`
gespiegelt, die Sie in [HTTP-Streaming](../06-http-streaming/README.md).
kennenlernen. Die vollständige Liste der Felder pro Anfrage finden Sie unter
[Allgemeine Felder: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testen und Debuggen

Bevor Sie mit dem Testen Ihres MCP-Servers beginnen, sollten Sie die verfügbaren Tools und bewährte Vorgehensweisen zum Debuggen kennen. Gründliche Tests stellen sicher, dass sich Ihr Server wie erwartet verhält, und helfen Ihnen, Probleme schnell zu erkennen und zu beheben. Im folgenden Abschnitt werden empfohlene Ansätze zur Überprüfung Ihrer MCP-Implementierung vorgestellt.

MCP bietet Tools, mit denen Sie Ihre Server testen und debuggen können:

- **Inspector-Tool**, Mit dieser grafischen Oberfläche können Sie eine Verbindung zu Ihrem Server herstellen und Ihre Tools, Prompts und Ressourcen testen.
- **curl**, Sie können auch ein Befehlszeilentool wie curl oder andere Clients verwenden, die HTTP-Befehle erstellen und ausführen können, um eine Verbindung zu Ihrem Server herzustellen.

### MCP Inspector verwenden

Der [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ist ein visuelles Testtool, mit dem Sie Folgendes tun können:

1. **Serverfunktionen erkennen**: Verfügbare Ressourcen, Tools und Prompts automatisch erkennen
2. **Tool-Ausführung testen**: Verschiedene Parameter ausprobieren und Antworten in Echtzeit anzeigen
3. **Servermetadaten anzeigen**: Serverinformationen, Schemas und Konfigurationen prüfen

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Führen Sie dies in der erstellten [TypeScript-Lösung](./solution/typescript/README.md).
aus. Wählen Sie im Inspector die moderne Protokollgeneration aus, stellen Sie dann eine Verbindung zum Server her und
listen Sie seine Tools auf. Falls Version 2.18.0 nicht in Ihrer npm-Registry verfügbar ist, finden Sie weitere Informationen in
der [Inspector-Lektion](../13-mcp-inspector/README.md#installation) zur
Alternative mit der offiziellen Version.

Dieser ältere Screenshot von Inspector 0.8.0 zeigt einen verbundenen stdio-Server:
Die grüne **Verbunden** Anzeige ist zu sehen. Das Layout und die Tabs sind keine
Referenz für Inspector 2.18.0.

![Inspector 0.8.0 mit verbundenem stdio-Server und grüner Anzeige „Verbunden“.](../../../../translated_images/de/connected.73d1e042c24075d3.webp)

## Häufige Einrichtungsprobleme und Lösungen

| Problem | Mögliche Lösung |
|-------|-------------------|
| Verbindung abgelehnt | Prüfen Sie, ob der Server läuft und der Port korrekt ist |
| Fehler bei der Tool-Ausführung | Überprüfen Sie die Parameterprüfung und Fehlerbehandlung |
| Authentifizierungsfehler | Überprüfen Sie API-Schlüssel und Berechtigungen |
| Schema-Validierungsfehler | Stellen Sie sicher, dass die Parameter dem definierten Schema entsprechen |
| Server startet nicht | Prüfen Sie, ob es Portkonflikte oder fehlende Abhängigkeiten gibt |
| CORS-Fehler | Konfigurieren Sie geeignete CORS-Header für ursprungsübergreifende Anfragen |
| Probleme mit der Authentifizierung | Überprüfen Sie die Gültigkeit des Tokens und die Berechtigungen |

## Lokale Entwicklung

Bei der lokalen Entwicklung kann ein Client einen Server als Unterprozess starten und
Nachrichten über die Standardeingabe und -ausgabe austauschen (stdio). Die
[TypeScript-Lösung](./solution/typescript/README.md) erläutert, wie Sie ihn erstellen
und ausführen. Er wartet über stdin auf MCP-Nachrichten und öffnet keinen HTTP-Port;
versuchen Sie nicht, über eine Browser-URL eine Verbindung zu ihm herzustellen.

## Ihren ersten MCP-Server erstellen

Wir haben die [Grundkonzepte](../../01-CoreConcepts/README.md) in einer vorherigen Lektion behandelt. Jetzt ist es an der Zeit, dieses Wissen anzuwenden.

### Was ein Server tun kann

Bevor wir mit dem Programmieren beginnen, sollten wir uns kurz in Erinnerung rufen, was ein Server tun kann:

Ein MCP-Server kann beispielsweise:

- Auf lokale Dateien und Datenbanken zugreifen
- Verbindungen zu Remote-APIs herstellen
- Berechnungen durchführen
- Mit anderen Tools und Diensten integriert werden
- Eine Benutzeroberfläche für die Interaktion bereitstellen

Da wir nun wissen, was wir damit tun können, können wir mit dem Programmieren beginnen.

## Übung: Einen Server erstellen

Wählen Sie eine Sprache und folgen Sie in jedem Schritt dem entsprechenden Abschnitt. So erstellen Sie einen Server:

- Installieren Sie das MCP-SDK.
- Erstellen Sie ein Projekt und richten Sie die Projektstruktur ein.
- Schreiben Sie den Servercode.
- Testen Sie den Server.

### -1- Projekt erstellen

#### TypeScript

Verwenden Sie die eingecheckte [TypeScript-Lösung](solution/typescript/README.md)oder erstellen Sie ein neues ES-Modul-Projekt:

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

Erstellen Sie für Java ein Spring-Boot-Projekt:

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

Entpacken Sie die ZIP-Datei:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Fügen Sie die folgende vollständige Konfiguration zu Ihrer *pom.xml* Datei hinzu:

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

Das eingecheckte Beispiel verwendet Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 und Java 25. Snapshot- oder Milestone-Repositories sind nicht erforderlich.

Wählen Sie das eigenständige moderne Protokoll, das unter `/mcp`bereitgestellt wird, in
*src/main/resources/application.properties*. Verlassen Sie sich nicht auf einen Transport-
Standardwert und ersetzen Sie den Modus Streamable HTTP mit Legacy-Sitzungsverwaltung nicht durch einen anderen Modus:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Kopieren Sie für den lokalen HTTP-Server die eingecheckte
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
an denselben Paketpfad in Ihrem Projekt. Sie überprüft Host- und Origin-Header
für Loopback-Zugriffe. Der Server ist ein lokales Beispiel und nicht für eine sichere Remote-
Bereitstellung vorgesehen.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Abhängigkeiten hinzufügen

Nachdem Sie Ihr Projekt erstellt haben, fügen wir nun die Abhängigkeiten hinzu:

#### TypeScript

Verwenden Sie Node.js 26.14.0 LTS. Installieren Sie das aufgeteilte SDK und nicht das veraltete monolithische Paket:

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

Aktivieren Sie die Umgebung unter macOS oder Linux stattdessen mit `source venv/bin/activate`
.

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

### -3- Projektdateien erstellen

#### TypeScript

Das [Lösungspaket](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) enthält eine reproduzierbare Sperrdatei und Buildskripte. Verwenden Sie dessen `tsconfig.json`, erstellen Sie `src/index.ts`und erstellen Sie den Build mit `npm run build`.

#### Python

Erstellen Sie in Ihrem Editor eine Datei namens *server.py* .

#### .NET

Installieren Sie die erforderlichen NuGet-Pakete (Diese Lektion verwendet das .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Bei Java-Spring-Boot-Projekten wird die Projektstruktur automatisch erstellt.

#### Rust

Für Rust wird eine Datei *src/main.rs* standardmäßig erstellt, wenn Sie `cargo init`ausführen. Öffnen Sie die Datei und löschen Sie den Standardcode.

### -4- Servercode erstellen

#### TypeScript

Importieren Sie den modernen Server und den Einstiegspunkt zum Bereitstellen. Legen Sie Registrierungen in einer Factory ab; der Einstiegspunkt für die Bereitstellung fügt Erkennung, Metadaten pro Anfrage und Wire-Ergebnisfelder hinzu.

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

Erstellen Sie für Java die zentralen Serverkomponenten. Ändern Sie zunächst die Hauptanwendungsklasse:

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

Erstellen Sie den Rechnerservice *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Optionale Java-Diagnosekomponenten</summary>

Diese Ergänzungen sichern den Server nicht
für den Produktiveinsatz ab; für eine Remote-Bereitstellung sind zusätzliche Kontrollen erforderlich.

Erstellen Sie eine Startkonfiguration *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Erstellen Sie einen Health-Controller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Erstellen Sie einen Exception-Handler *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Erstellen Sie ein benutzerdefiniertes Banner *src/main/resources/banner.txt*:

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

Füge den folgenden Code am Anfang der *src/main.rs* -Datei hinzu. Dadurch werden die erforderlichen Bibliotheken und Module für deinen MCP-Server importiert.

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

Der Calculator-Server wird ganz einfach sein und zwei Zahlen addieren können. Erstellen wir eine Struktur, die die Calculator-Anfrage darstellt.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Erstelle als Nächstes eine Struktur für den Calculator-Server. Diese Struktur enthält den Tool-Router, mit dem Tools registriert werden.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nun können wir das `Calculator` Struct implementieren, um eine neue Serverinstanz zu erstellen, und den Server-Handler implementieren, um Serverinformationen bereitzustellen.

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

Zum Schluss müssen wir die Hauptfunktion implementieren, die den Server startet. Diese Funktion erstellt eine Instanz des `Calculator` Structs und stellt es über die Standardeingabe/-ausgabe bereit.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Der Server ist nun so eingerichtet, dass er grundlegende Informationen über sich selbst bereitstellt. Als Nächstes fügen wir ein Tool zur Addition hinzu.

### -5- Ein Tool und eine Ressource hinzufügen

Füge ein Tool und eine Ressource hinzu, indem du den folgenden Code ergänzt:

#### TypeScript

Registriere innerhalb der Factory ein Tool mit einem vollständigen Schema und eine Ressourcenvorlage:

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

Tool-Ergebnisse enthalten `content`; Ressourcenergebnisse enthalten `contents`. Das SDK fügt `resultType: "complete"` an der Übertragungsgrenze hinzu.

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

Im vorangehenden Code haben wir:

- Ein Tool definiert `add` das Parameter entgegennimmt `a` und `b`, beides Ganzzahlen.
- Eine Ressource namens `greeting` erstellt, die den Parameter `name`.

#### .NET

Füge dies deiner Datei Program.cs hinzu:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Die Tools wurden bereits im vorherigen Schritt erstellt.

#### Rust

Füge ein neues Tool innerhalb des `impl Calculator` Blocks hinzu:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Abschließender Code

Fügen wir den letzten Code hinzu, den der Server zum Starten benötigt:

#### TypeScript

Stelle die Factory bereit, anstatt eine veraltete Verbindung manuell zu verdrahten. Vervollständige `src/index.ts`:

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

Erstelle eine Datei Program.cs mit folgendem Inhalt:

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

Deine vollständige Hauptanwendungsklasse sollte so aussehen:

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

Der abschließende Code für den Rust-Server sollte so aussehen:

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

### -7- Server testen

Starte den Server mit folgendem Befehl:

#### TypeScript

Erstelle vor der Verbindung mit einem Client den Build:

```sh
npm run build
```

`npm start` wartet auf JSON-RPC über stdin. Der Client oder Inspector startet diesen Prozess normalerweise selbst.

#### Python

```sh
mcp run server.py
```

Der Server wartet über stdio auf einen Client. Beende ihn mit Ctrl+C, bevor du den
Inspector startest, der einen eigenen Serverprozess startet.

#### .NET

Im Projektverzeichnis:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Führe die folgenden Befehle aus, um den Server zu formatieren und zu starten:

```sh
cargo fmt
cargo run
```

### -8- Mit dem Inspector ausführen

Der Inspector ist ein großartiges Tool, das deinen Server starten lässt und dir die Interaktion mit ihm ermöglicht, sodass du testen kannst, ob er funktioniert. Starten wir ihn:

> [!NOTE]
> Das Feld „command“ kann anders aussehen, da es den Befehl zum Ausführen eines Servers mit deiner spezifischen Laufzeitumgebung enthält/

#### TypeScript

Führe Inspector 2.18.0 mit aktivierter moderner Erkennung aus:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Wähle die Protokollgeneration **modern** auch in der Inspector-Benutzeroberfläche aus. Ein Client muss `2026-07-28`festlegen; der Standard des SDK-Clients ist „legacy“.

#### Python

Starte im Verzeichnis, das `server.py`enthält, den festgelegten Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Wenn du ein Tool oder eine IDE verwendest, mit dem bzw. der du Befehle und Argumente für die Ausführung von Skripten konfigurieren kannst, 
stelle sicher, dass du `python` im Feld `Command` und `server.py` als `Arguments`festlegst. So wird sichergestellt, dass das Skript korrekt ausgeführt wird.

#### .NET

Im Projektverzeichnis:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Stelle sicher, dass dein Calculator-Server läuft, und starte dann den Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

In der Weboberfläche des Inspectors:

1. Wähle als Transporttyp „Streamable HTTP“ aus
2. Lege die URL fest auf: `http://127.0.0.1:8080/mcp`
3. Klicke auf „Connect“

Der folgende ältere Screenshot von Inspector 0.10.2 veranschaulicht ein Tool-Ergebnis. Er
zeigt den veralteten HTTP+SSE-Transport und nicht die aktuelle Java-Einrichtung oben.

![Inspector 0.10.2 mit einem Divisionsergebnis über das veraltete HTTP+SSE.](../../../../translated_images/de/tool.163d33e3ee307e20.webp)

Interagiere als Nächstes mit dem Server.

Die nächsten beiden Screenshots zeigen Inspector 0.8.0 mit einem anderen stdio-Server.
Sie veranschaulichen nur den Verbindungsstatus, nicht die Java-Konfiguration oder das
aktuelle Inspector-Layout.

![Inspector 0.8.0 mit einem getrennten stdio-Server und einer Schaltfläche „Connect“.](../../../../translated_images/de/connect.141db0b2bd05f096.webp)

1. Stelle eine Verbindung zum Server her. Der ältere Screenshot unten zeigt die grüne
   **Verbunden** Anzeige.

   ![Inspector 0.8.0 mit einem verbundenen stdio-Server und einer grünen Anzeige „Connected“.](../../../../translated_images/de/connected.73d1e042c24075d3.webp)

1. Wähle **Tools**, aus, um die Tools aufzulisten, wähle `add`und gib die Parameterwerte ein.

   Der ältere stdio-Screenshot unten veranschaulicht ein `add` Ergebnis:

   ![Inspector 0.8.0 mit den Add-Eingaben 7 und 9 und dem Ergebnis 16.](../../../../translated_images/de/ran-tool.a5a6ee878c1369ec.webp)

Glückwunsch, du hast deinen ersten Server erstellt und ausgeführt!

#### Rust

Verwende den folgenden Befehl, um den Rust-Server mit der MCP-Inspector-CLI auszuführen:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Offizielle SDKs

MCP bietet offizielle SDKs für mehrere Sprachen:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) – In Zusammenarbeit mit Microsoft gepflegt
- [Java-SDK](https://github.com/modelcontextprotocol/java-sdk) – In Zusammenarbeit mit Spring AI gepflegt
- [TypeScript-SDK](https://github.com/modelcontextprotocol/typescript-sdk) – Die offizielle TypeScript-Implementierung
- [Python-SDK](https://github.com/modelcontextprotocol/python-sdk) – Die offizielle Python-Implementierung
- [Kotlin-SDK](https://github.com/modelcontextprotocol/kotlin-sdk) – Die offizielle Kotlin-Implementierung
- [Swift-SDK](https://github.com/modelcontextprotocol/swift-sdk) – In Zusammenarbeit mit Loopwork AI gepflegt
- [Rust-SDK](https://github.com/modelcontextprotocol/rust-sdk) – Die offizielle Rust-Implementierung

## Wichtige Erkenntnisse

- Das Einrichten einer MCP-Entwicklungsumgebung ist mit sprachspezifischen SDKs unkompliziert
- Zum Erstellen von MCP-Servern gehört das Anlegen und Registrieren von Tools mit eindeutigen Schemas
- Tests und Debugging sind für zuverlässige MCP-Implementierungen unerlässlich

## Überprüfe dein Verständnis

Was geschieht, wenn ein Client ein Server-Tool aufruft? Der Server führt den Tool-
Handler aus und gibt dessen Ergebnis an den Client zurück. Ein sicherer Handler muss
seine Eingaben validieren.

## Beispiele

- [Java-Calculator](../samples/java/calculator/README.md)
- [.NET-Calculator](../../../../03-GettingStarted/samples/csharp)
- [JavaScript-Calculator](../samples/javascript/README.md)
- [TypeScript-Calculator](../samples/typescript/README.md)
- [Python-Calculator](../../../../03-GettingStarted/samples/python)
- [Rust-Calculator](../../../../03-GettingStarted/samples/rust)

## Aufgabe

Erstelle einen einfachen MCP-Server mit einem Tool deiner Wahl:

1. Implementiere das Tool in deiner bevorzugten Sprache (.NET, Java, Python, TypeScript oder Rust).
2. Definiere Eingabeparameter und Rückgabewerte.
3. Führe das Inspector-Tool aus, um sicherzustellen, dass der Server wie vorgesehen funktioniert.
4. Teste die Implementierung mit verschiedenen Eingaben.

## Lösung

[Lösung](./solution/README.md)

## Zusätzliche Ressourcen

- [Agents mit dem Model Context Protocol auf Azure erstellen](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Wie geht es weiter?

Weiter: [Erste Schritte mit MCP-Clients](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->