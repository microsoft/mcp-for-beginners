# Guida introduttiva a MCP

Questa lezione si basa sulla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Principiante. **Stima dei tempi:** 45–90 minuti, esclusa la configurazione.
**Prerequisiti:** [Concetti fondamentali](../../01-CoreConcepts/README.md) e nozioni di base di
programmazione nel linguaggio scelto.

**Percorso:** [Precedente: Concetti fondamentali](../../01-CoreConcepts/README.md) |
[Successiva: Creare un client](../02-client/README.md).

Benvenuto ai primi passi con il Model Context Protocol (MCP)! Che tu sia alle prime armi con MCP o voglia approfondirne la conoscenza, questa guida ti accompagnerà attraverso i passaggi essenziali di configurazione e sviluppo. Scoprirai come MCP consente un'integrazione fluida tra modelli di IA e applicazioni e imparerai a preparare rapidamente l'ambiente per creare e testare soluzioni basate su MCP.

> In breve: se sviluppi app di IA, sai che puoi aggiungere strumenti e altre risorse al tuo LLM (modello linguistico di grandi dimensioni), per renderlo più informato. Tuttavia, se metti questi strumenti e risorse su un server, le funzionalità dell'app e del server possono essere usate da qualsiasi client,/anche senza un LLM.

## Panoramica

Questa lezione ti guida nella creazione e nel test di un server MCP di base. La
lezione successiva presenta un client che vi si connette.

Il Model Context Protocol (MCP) è un protocollo aperto che standardizza il modo in cui le applicazioni forniscono contesto agli LLM. Pensa a MCP come a una porta USB-C per le applicazioni di IA: offre un modo standardizzato per collegare i modelli di IA a diverse origini dati e strumenti.

## Obiettivi di apprendimento

Al termine di questa lezione, saprai:

- Configurare ambienti di sviluppo MCP in C#, Java, Python, TypeScript e Rust
- Creare un server MCP locale con strumenti e risorse specifici del linguaggio
- Testare il server e risolvere i problemi di configurazione più comuni

## Configurare l'ambiente MCP

Prima di iniziare a lavorare con MCP, è importante preparare l'ambiente di sviluppo e comprendere il flusso di lavoro di base. Questa sezione ti guiderà attraverso i passaggi iniziali di configurazione per iniziare a usare MCP senza intoppi.

### Prerequisiti

Prima di iniziare a sviluppare con MCP, assicurati di avere:

- **Ambiente di sviluppo**: Per il linguaggio scelto (C#, Java, Python, TypeScript o Rust)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm o qualsiasi editor di codice moderno
- **Gestori di pacchetti**: NuGet, Maven/Gradle, pip, npm/yarn o Cargo
- **Chiavi API**: Non sono necessarie per il server locale. Gli esempi che chiamano un servizio di IA
  potrebbero richiedere una chiave; non inserirla mai nel controllo del codice sorgente.

## Struttura di base di un server MCP

Un server MCP include in genere:

- **Configurazione del server**: Configurazione della porta, autenticazione e altre impostazioni
- **Risorse**: Dati e contesto resi disponibili agli LLM
- **Strumenti**: Funzionalità che i modelli possono richiamare
- **Prompt**: Modelli per generare o strutturare il testo

Nell'esercizio creerai un server, registrerai uno strumento e lo avvierai per
gestire le richieste. L'esempio TypeScript registra anche una risorsa di saluto
e un prompt per la revisione del codice.

### Come appare una richiesta con la relativa risposta

L'SDK crea per te l'involucro JSON-RPC, ma è utile saperlo riconoscere
quando leggi i log o le tracce di Inspector. Ecco una `tools/call` richiesta per lo
`add` strumento che creerai, seguita dal risultato. La struttura corrisponde alla
trascrizione condivisa del corso sul [protocollo](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Campo | Significato |
| --- | --- |
| `jsonrpc`, `id` | Inquadramento JSON-RPC 2.0. La risposta ripete l'ID della richiesta `id` così che il client possa associarli. Un nuovo tentativo usa un nuovo ID. `id`. |
| `method`, `params.name`, `params.arguments` | Azione: chiama lo `add` strumento con questi argomenti. |
| `_meta` › `protocolVersion` | Obbligatorio per ogni richiesta. Il server risponde `-32022` se non supporta la versione. |
| `_meta` › `clientCapabilities` | Obbligatorio per ogni richiesta, anche quando è vuoto. I server NON DEVONO dedurre le funzionalità dalle richieste precedenti. |
| `_meta` › `clientInfo` | Facoltativo. I client DOVREBBERO inviarlo. È autodichiarato e non verificato, quindi i server NON DOVREBBERO usarlo per prendere decisioni di sicurezza. Le credenziali viaggiano nel trasporto, per esempio nell'intestazione HTTP `Authorization` , mai qui. |
| `result.resultType` | Obbligatorio nei risultati del 2026-07-28. `complete` indica che questa è la risposta finale. |
| `result.content` | L'output dello strumento. Anche una chiamata non riuscita restituisce un risultato, con `isError: true`. |
| `result._meta` › `serverInfo` | Facoltativo. I server DOVREBBERO inviarlo; è autodichiarato, come `clientInfo`. |

Non c'è alcun `initialize` handshake prima di questa richiesta né un ID di sessione: ogni
richiesta include la propria versione e le proprie funzionalità. Su HTTP, gli stessi valori
sono riportati anche nelle intestazioni `Mcp-Method`, `Mcp-Name`e `MCP-Protocol-Version`
, che vedrai in [HTTP streaming](../06-http-streaming/README.md).
Per l'elenco completo dei campi per richiesta, consulta
[Campi generali: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Test e debug

Prima di iniziare a testare il server MCP, è importante comprendere gli strumenti disponibili e le procedure consigliate per il debug. Test efficaci assicurano che il server si comporti come previsto e ti aiutano a individuare e risolvere rapidamente i problemi. La sezione seguente illustra gli approcci consigliati per convalidare l'implementazione MCP.

MCP mette a disposizione strumenti per testare e fare il debug dei server:

- **Strumento Inspector**, questa interfaccia grafica consente di connettersi al server e testare strumenti, prompt e risorse.
- **curl**, puoi anche connetterti al server con uno strumento a riga di comando come curl o con altri client in grado di creare ed eseguire richieste HTTP.

### Usare MCP Inspector

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) è uno strumento di test visivo che ti aiuta a:

1. **Individuare le funzionalità del server**: Rilevare automaticamente le risorse, gli strumenti e i prompt disponibili
2. **Testare l'esecuzione degli strumenti**: Provare diversi parametri e visualizzare le risposte in tempo reale
3. **Visualizzare i metadati del server**: Esaminare le informazioni, gli schemi e le configurazioni del server

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Esegui questo comando dalla soluzione [TypeScript](./solution/typescript/README.md).
Seleziona l'era moderna del protocollo in Inspector, quindi connettiti al server e
visualizza l'elenco dei suoi strumenti. Se la versione 2.18.0 non è disponibile nel tuo registro npm, consulta
la [lezione su Inspector](../13-mcp-inspector/README.md#installation) per l'alternativa con la
versione ufficiale.

Questa vecchia schermata di Inspector 0.8.0 mostra un server stdio connesso:
è visibile l'indicatore verde **Connesso** . Il layout e le schede non sono un
riferimento per Inspector 2.18.0.

![Inspector 0.8.0 mostra un server stdio connesso e un indicatore verde Connesso.](../../../../translated_images/it/connected.73d1e042c24075d3.webp)

## Problemi comuni di configurazione e soluzioni

| Problema | Possibile soluzione |
|-------|-------------------|
| Connessione rifiutata | Controlla che il server sia in esecuzione e che la porta sia corretta |
| Errori di esecuzione degli strumenti | Esamina la convalida dei parametri e la gestione degli errori |
| Errori di autenticazione | Verifica le chiavi API e le autorizzazioni |
| Errori di convalida dello schema | Assicurati che i parametri corrispondano allo schema definito |
| Il server non si avvia | Controlla che non vi siano conflitti di porte o dipendenze mancanti |
| Errori CORS | Configura intestazioni CORS appropriate per le richieste tra origini diverse |
| Problemi di autenticazione | Verifica la validità e le autorizzazioni del token |

## Sviluppo locale

Per lo sviluppo locale, un client può avviare un server come sottoprocesso e
scambiare messaggi tramite input e output standard (stdio). La
[soluzione TypeScript](./solution/typescript/README.md) spiega come crearlo
e avviarlo. Il server attende i messaggi MCP su stdin e non apre una porta HTTP;
non provare a connetterti usando l'URL di un browser.

## Creare il tuo primo server MCP

Abbiamo trattato i [concetti fondamentali](../../01-CoreConcepts/README.md) in una lezione precedente; ora è il momento di mettere in pratica ciò che hai imparato.

### Cosa può fare un server

Prima di iniziare a scrivere codice, ricordiamo cosa può fare un server:

Ad esempio, un server MCP può:

- Accedere a file e database locali
- Connettersi ad API remote
- Eseguire calcoli
- Integrarsi con altri strumenti e servizi
- Fornire un'interfaccia utente per l'interazione

Ora che sappiamo cosa possiamo realizzare, iniziamo a scrivere codice.

## Esercizio: creare un server

Scegli un linguaggio e segui la relativa sezione in ogni passaggio. Per creare un server:

- Installa l'SDK MCP.
- Crea un progetto e impostane la struttura.
- Scrivi il codice del server.
- Testa il server.

### -1- Creare il progetto

#### TypeScript

Usa la soluzione [TypeScript](solution/typescript/README.md)inclusa nel repository oppure crea un nuovo progetto con moduli ES:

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

Per Java, crea un progetto Spring Boot:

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

Estrai il file zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Aggiungi la seguente configurazione completa al file *pom.xml* :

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

L'esempio incluso nel repository usa Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 e Java 25. Non sono necessari repository snapshot o milestone.

Seleziona il protocollo moderno autonomo, servito su `/mcp`, in
*src/main/resources/application.properties*. Non affidarti al trasporto predefinito né sostituirlo con la modalità legacy Streamable HTTP basata su sessione:
Per il server HTTP locale, copia il file incluso nel repository

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

nello stesso percorso del pacchetto nel tuo progetto. Convalida le intestazioni Host e Origin
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
per l'accesso tramite loopback. Il server è un esempio locale, non una
distribuzione remota protetta.
Rust

#### -2- Aggiungere le dipendenze

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### Ora che hai creato il progetto, aggiungiamo le dipendenze:

TypeScript

#### Usa Node.js 26.14.0 LTS. Installa l'SDK suddiviso in pacchetti, non il vecchio pacchetto monolitico:

Python

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Su macOS o Linux, attiva l'ambiente con

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

invece. `source venv/bin/activate`
Java

#### Rust

```bash
./mvnw clean install -DskipTests
```

#### -3- Creare i file del progetto

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### TypeScript

#### Il

pacchetto della soluzione [include un file lock riproducibile e script di compilazione. Usa i suoi script](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) , crea `tsconfig.json`e compila con `src/index.ts`Python `npm run build`.

#### Crea un file chiamato

server.py *nell'editor.* .NET

#### Installa i pacchetti NuGet richiesti

questa lezione usa .NET 10 SDK (Java):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Per i progetti Java Spring Boot, la struttura del progetto viene creata automaticamente.

Rust

#### Per Rust, un file

src *main.rs/viene creato per impostazione predefinita quando esegui* . Apri il file ed elimina il codice predefinito. `cargo init`-4- Creare il codice del server

### TypeScript

#### Importa il server moderno e l'entry point di servizio. Inserisci le registrazioni in una factory; l'entry point di servizio aggiunge l'individuazione, i metadati per richiesta e i campi dei risultati sul protocollo.

Python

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

#### .NET

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### Java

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

#### Per Java, crea i componenti principali del server. Per prima cosa, modifica la classe principale dell'applicazione:

src

*main/java/com/microsoft/mcp/sample/server/McpServerApplication.java/Crea il servizio calcolatrice*:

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

src *main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java/Componenti diagnostici Java facoltativi*:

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
<summary>Queste aggiunte non proteggono il server</summary>

per l'uso in produzione; la distribuzione remota richiede ulteriori controlli.
Crea una configurazione di avvio

src *main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java/Crea un controller di stato*:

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

src *main/java/com/microsoft/mcp/sample/server/controller/HealthController.java/Crea un gestore delle eccezioni*:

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

src *main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java/Crea un banner personalizzato*:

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

src *main/resources/banner.txt/Rust*:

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

Aggiungi il seguente codice all'inizio del file *src/main.rs* . Questo importa le librerie e i moduli necessari per il server MCP.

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

Il server della calcolatrice sarà molto semplice: potrà sommare due numeri. Creiamo una struct che rappresenti la richiesta alla calcolatrice.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Ora crea una struct che rappresenti il server della calcolatrice. Questa struct conterrà il router degli strumenti, usato per registrarli.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Ora possiamo implementare la `Calculator` struct per creare una nuova istanza del server e implementare il gestore del server, così da fornire informazioni sul server.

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

Infine, dobbiamo implementare la funzione main per avviare il server. Questa funzione creerà un'istanza della `Calculator` struct e la servirà tramite lo standard input/output.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Il server è ora configurato per fornire informazioni di base su se stesso. Ora aggiungeremo uno strumento per eseguire un'addizione.

### -5- Aggiungere uno strumento e una risorsa

Aggiungi uno strumento e una risorsa inserendo il seguente codice:

#### TypeScript

All'interno della factory, registra uno strumento con uno schema completo e un template di risorsa:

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

I risultati degli strumenti contengono `content`; i risultati delle risorse contengono `contents`. L'SDK aggiunge `resultType: "complete"` al confine del protocollo.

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

Nel codice precedente abbiamo:

- Definito uno strumento `add` che accetta parametri `a` e `b`, entrambi interi.
- Creato una risorsa chiamata `greeting` che accetta il parametro `name`.

#### .NET

Aggiungi questo al file Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Gli strumenti sono già stati creati nel passaggio precedente.

#### Rust

Aggiungi un nuovo strumento all'interno del `impl Calculator` blocco:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Codice finale

Aggiungiamo l'ultimo codice necessario per avviare il server:

#### TypeScript

Avvia la factory anziché configurare manualmente una connessione legacy. Completa `src/index.ts`:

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

Crea un file Program.cs con il seguente contenuto:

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

La classe completa dell'applicazione principale dovrebbe essere simile a questa:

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

Il codice finale del server Rust dovrebbe essere simile a questo:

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

### -7- Testare il server

Avvia il server con il seguente comando:

#### TypeScript

Compila prima di connettere un client:

```sh
npm run build
```

`npm start` attende messaggi JSON-RPC su stdin. Normalmente è il client o Inspector ad avviare direttamente questo processo.

#### Python

```sh
mcp run server.py
```

Il server attende un client tramite stdio. Arrestalo con Ctrl+C prima di avviare
Inspector, che avvia un proprio processo server.

#### .NET

Dalla directory del progetto:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Esegui i seguenti comandi per formattare e avviare il server:

```sh
cargo fmt
cargo run
```

### -8- Eseguire con Inspector

Inspector è un ottimo strumento che può avviare il server e consentirti di interagirci, così da verificare che funzioni. Avviamolo:

> [!NOTE]
> potrebbe apparire diversamente nel campo "command", poiché contiene il comando per eseguire un server con il runtime specifico/

#### TypeScript

Esegui Inspector 2.18.0 con il rilevamento moderno abilitato:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Seleziona l'era del protocollo **modern** anche nell'interfaccia utente di Inspector. Un client deve fissare `2026-07-28`; il valore predefinito del client SDK è legacy.

#### Python

Dalla directory che contiene `server.py`, avvia la versione bloccata di Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Se usi uno strumento o un IDE che consente di configurare i comandi e gli argomenti per eseguire gli script, 
assicurati di impostare `python` nel campo `Command` e `server.py` come `Arguments`. In questo modo lo script verrà eseguito correttamente.

#### .NET

Dalla directory del progetto:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Assicurati che il server della calcolatrice sia in esecuzione, quindi avvia Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Nell'interfaccia web di Inspector:

1. Seleziona "Streamable HTTP" come tipo di trasporto
2. Imposta l'URL su: `http://127.0.0.1:8080/mcp`
3. Fai clic su "Connect"

La seguente schermata meno recente di Inspector 0.10.2 mostra il risultato di uno strumento. Mostra
il trasporto HTTP+SSE deprecato, non l'attuale configurazione Java qui sopra.

![Inspector 0.10.2 mostra un risultato di divisione tramite il trasporto HTTP+SSE legacy.](../../../../translated_images/it/tool.163d33e3ee307e20.webp)

Ora interagisci con il server.

Le due schermate seguenti mostrano Inspector 0.8.0 con un server stdio diverso.
Illustrano solo lo stato della connessione, non la configurazione Java né il
layout attuale di Inspector.

![Inspector 0.8.0 mostra un server stdio disconnesso e il pulsante Connect.](../../../../translated_images/it/connect.141db0b2bd05f096.webp)

1. Connettiti al server. La schermata meno recente qui sotto mostra l'indicatore verde
   **Connected** .

   ![Inspector 0.8.0 mostra un server stdio connesso e l'indicatore verde Connected.](../../../../translated_images/it/connected.73d1e042c24075d3.webp)

1. Seleziona **Strumenti**, per visualizzare l'elenco degli strumenti, seleziona `add`e inserisci i valori dei parametri.

   La schermata stdio meno recente qui sotto illustra il risultato di `add` :

   ![Inspector 0.8.0 mostra gli input 7 e 9 per l'addizione e il risultato 16.](../../../../translated_images/it/ran-tool.a5a6ee878c1369ec.webp)

Congratulazioni, hai creato ed eseguito il tuo primo server!

#### Rust

Per eseguire il server Rust con la CLI di MCP Inspector, usa il seguente comando:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK ufficiali

MCP fornisce SDK ufficiali per più linguaggi:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Sviluppato in collaborazione con Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Sviluppato in collaborazione con Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - L'implementazione ufficiale per TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - L'implementazione ufficiale per Python
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - L'implementazione ufficiale per Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Sviluppato in collaborazione con Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - L'implementazione ufficiale per Rust

## Concetti chiave

- Configurare un ambiente di sviluppo MCP è semplice grazie agli SDK specifici per i vari linguaggi
- Per creare server MCP occorre definire e registrare strumenti con schemi chiari
- Test e debug sono essenziali per realizzare implementazioni MCP affidabili

## Verifica la tua comprensione

Cosa succede quando un client chiama uno strumento del server? Il server esegue il gestore
dello strumento e restituisce il risultato al client. Un gestore sicuro deve convalidare
i dati di input.

## Esempi

- [Calcolatrice Java](../samples/java/calculator/README.md)
- [Calcolatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calcolatrice JavaScript](../samples/javascript/README.md)
- [Calcolatrice TypeScript](../samples/typescript/README.md)
- [Calcolatrice Python](../../../../03-GettingStarted/samples/python)
- [Calcolatrice Rust](../../../../03-GettingStarted/samples/rust)

## Esercizio

Crea un semplice server MCP con uno strumento a tua scelta:

1. Implementa lo strumento nel linguaggio che preferisci (.NET, Java, Python, TypeScript o Rust).
2. Definisci i parametri di input e i valori restituiti.
3. Esegui lo strumento Inspector per verificare che il server funzioni come previsto.
4. Testa l'implementazione con vari input.

## Soluzione

[Soluzione](./solution/README.md)

## Risorse aggiuntive

- [Creare agenti usando Model Context Protocol su Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Prossimi passi

Prossimo: [Introduzione ai client MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->