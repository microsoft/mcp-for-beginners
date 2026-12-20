# Pierwsze kroki z MCP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez czasu na konfigurację.
**Wymagania wstępne:** [Podstawowe pojęcia](../../01-CoreConcepts/README.md) oraz podstawy
programowania w wybranym języku.

**Ścieżka:** [Poprzednia: Podstawowe pojęcia](../../01-CoreConcepts/README.md) |
[Następna: Tworzenie klienta](../02-client/README.md).

Witamy na początku Twojej przygody z Model Context Protocol (MCP)! Niezależnie od tego, czy dopiero poznajesz MCP, czy chcesz pogłębić swoją wiedzę, ten przewodnik przeprowadzi Cię przez najważniejsze etapy konfiguracji i programowania. Dowiesz się, jak MCP umożliwia płynną integrację modeli AI z aplikacjami, oraz nauczysz się szybko przygotowywać środowisko do tworzenia i testowania rozwiązań opartych na MCP.

> W skrócie: jeśli tworzysz aplikacje AI, wiesz, że możesz dodawać narzędzia i inne zasoby do swojego LLM (dużego modelu językowego), aby zwiększyć jego wiedzę. Jeśli jednak umieścisz te narzędzia i zasoby na serwerze, możliwości aplikacji i serwera będą dostępne dla każdego klienta/niezależnie od tego, czy korzysta z LLM.

## Omówienie

W tej lekcji dowiesz się, jak utworzyć i przetestować podstawowy serwer MCP.
W następnej lekcji przedstawimy klienta, który się z nim łączy.

Model Context Protocol (MCP) to otwarty protokół, który ujednolica sposób udostępniania kontekstu modelom LLM przez aplikacje. Można go porównać do portu USB-C dla aplikacji AI — zapewnia ustandaryzowany sposób łączenia modeli AI z różnymi źródłami danych i narzędziami.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Skonfigurować środowiska programistyczne MCP w językach C#, Java, Python, TypeScript i Rust
- Utworzyć lokalny serwer MCP z narzędziami i zasobami specyficznymi dla danego języka
- Przetestować serwer i rozwiązywać typowe problemy z konfiguracją

## Konfigurowanie środowiska MCP

Zanim zaczniesz pracę z MCP, przygotuj środowisko programistyczne i poznaj podstawowy przepływ pracy. W tej sekcji omówimy początkowe kroki konfiguracji, które pozwolą Ci sprawnie rozpocząć pracę z MCP.

### Wymagania wstępne

Zanim rozpoczniesz programowanie z użyciem MCP, upewnij się, że masz:

- **Środowisko programistyczne**: dla wybranego języka (C#, Java, Python, TypeScript lub Rust)
- **Środowisko IDE/Edytor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm lub dowolny nowoczesny edytor kodu
- **Menedżery pakietów**: NuGet, Maven/Gradle, pip, npm/yarn lub Cargo
- **Klucze API**: Nie są potrzebne w przypadku serwera lokalnego. Przykłady wywołujące usługę AI
  mogą wymagać klucza; nigdy nie umieszczaj go w systemie kontroli wersji.

## Podstawowa struktura serwera MCP

Serwer MCP zazwyczaj obejmuje:

- **Konfigurację serwera**: Konfigurację portu, uwierzytelniania i innych ustawień
- **Zasoby**: Dane i kontekst udostępniane modelom LLM
- **Narzędzia**: Funkcje, które mogą wywoływać modele
- **Polecenia**: Szablony służące do generowania lub strukturyzowania tekstu

W ćwiczeniu utworzysz serwer, zarejestrujesz narzędzie i uruchomisz go, aby
obsługiwał żądania. Przykład w TypeScript rejestruje też zasób powitalny
i polecenie do przeglądu kodu.

### Jak wygląda pojedyncze żądanie i odpowiedź

SDK tworzy za Ciebie otoczkę JSON-RPC, ale warto wiedzieć, jak ją rozpoznawać,
czytając dzienniki lub ślady z Inspectora. Oto `tools/call` żądanie dla
`add` narzędzia, które utworzysz, a następnie jego wynik. Ten format odpowiada
wspólnemu [zapisowi komunikacji przewidzianemu w kursie](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| Pole | Znaczenie |
| --- | --- |
| `jsonrpc`, `id` | Oprawa JSON-RPC 2.0. Odpowiedź powtarza identyfikator żądania, `id` dzięki czemu klient może je dopasować. Ponowienie używa nowego identyfikatora. `id`. |
| `method`, `params.name`, `params.arguments` | Co zrobić: wywołać `add` narzędzie z tymi argumentami. |
| `_meta` › `protocolVersion` | Wymagane w każdym żądaniu. Serwer odpowiada `-32022` jeśli nie obsługuje danej wersji. |
| `_meta` › `clientCapabilities` | Wymagane w każdym żądaniu, nawet jeśli jest puste. Serwery NIE MOGĄ wnioskować o możliwościach na podstawie wcześniejszych żądań. |
| `_meta` › `clientInfo` | Opcjonalne. Klienci POWINNI je wysyłać. Jest deklarowane samodzielnie i niezweryfikowane, więc serwery NIE POWINNY używać go do podejmowania decyzji dotyczących bezpieczeństwa. Dane uwierzytelniające należy przesyłać w warstwie transportowej, na przykład w nagłówku HTTP `Authorization` , nigdy tutaj. |
| `result.resultType` | Wymagane w wynikach w wersji 2026-07-28. `complete` oznacza, że jest to odpowiedź końcowa. |
| `result.content` | Wynik działania narzędzia. Nieudane wywołanie narzędzia również zwraca wynik, zawierający `isError: true`. |
| `result._meta` › `serverInfo` | Opcjonalne. Serwery POWINNY je wysyłać; jest deklarowane samodzielnie, podobnie jak `clientInfo`. |

Przed tym żądaniem nie ma `initialize` uzgadniania połączenia ani identyfikatora sesji: każde
żądanie zawiera własną wersję i własne możliwości. W przypadku HTTP te same wartości
są również powielane w nagłówkach `Mcp-Method`, `Mcp-Name`i `MCP-Protocol-Version`
, które poznasz w lekcji [strumieniowania HTTP](../06-http-streaming/README.md).
Pełną listę pól poszczególnych żądań znajdziesz w sekcji
[Pola ogólne: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Testowanie i debugowanie

Zanim zaczniesz testować serwer MCP, warto poznać dostępne narzędzia i sprawdzone metody debugowania. Skuteczne testowanie pozwala upewnić się, że serwer działa zgodnie z oczekiwaniami, a także szybko wykrywać i rozwiązywać problemy. W poniższej sekcji przedstawiono zalecane sposoby sprawdzania implementacji MCP.

MCP udostępnia narzędzia, które pomagają testować i debugować serwery:

- **Narzędzie Inspector**, ten graficzny interfejs pozwala połączyć się z serwerem i testować jego narzędzia, polecenia oraz zasoby.
- **curl**, możesz również połączyć się z serwerem za pomocą narzędzia wiersza poleceń, takiego jak curl, lub innych klientów umożliwiających tworzenie i wysyłanie żądań HTTP.

### Korzystanie z MCP Inspector

Narzędzie [MCP Inspector](https://github.com/modelcontextprotocol/inspector) to wizualne narzędzie testowe, które pomaga:

1. **Poznawać możliwości serwera**: Automatycznie wykrywać dostępne zasoby, narzędzia i polecenia
2. **Testować wykonywanie narzędzi**: Wypróbowywać różne parametry i obserwować odpowiedzi w czasie rzeczywistym
3. **Wyświetlać metadane serwera**: Sprawdzać informacje o serwerze, schematy i konfiguracje

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Uruchom to rozwiązanie zbudowane w [TypeScript](./solution/typescript/README.md).
Wybierz w Inspectorze nowoczesną wersję protokołu, połącz się z serwerem i
wyświetl listę jego narzędzi. Jeśli wersja 2.18.0 nie jest dostępna w Twoim rejestrze npm, zobacz
lekcję [poświęconą Inspectorowi](../13-mcp-inspector/README.md#installation) zawierającą
alternatywny sposób użycia oficjalnego wydania.

Ten zrzut ekranu starszej wersji Inspector 0.8.0 przedstawia połączony serwer stdio:
widoczny jest zielony wskaźnik **Połączono** . Układ i karty nie stanowią
punktu odniesienia dla Inspector 2.18.0.

![Inspector 0.8.0 przedstawiający połączony serwer stdio i zielony wskaźnik Połączono.](../../../../translated_images/pl/connected.73d1e042c24075d3.webp)

## Typowe problemy z konfiguracją i ich rozwiązania

| Problem | Możliwe rozwiązanie |
|-------|-------------------|
| Odmowa połączenia | Sprawdź, czy serwer działa i czy port jest prawidłowy |
| Błędy wykonania narzędzia | Sprawdź walidację parametrów i obsługę błędów |
| Błędy uwierzytelniania | Sprawdź klucze API i uprawnienia |
| Błędy walidacji schematu | Upewnij się, że parametry są zgodne ze zdefiniowanym schematem |
| Serwer się nie uruchamia | Sprawdź, czy nie występuje konflikt portów ani brakujące zależności |
| Błędy CORS | Skonfiguruj prawidłowe nagłówki CORS dla żądań międzydomenowych |
| Problemy z uwierzytelnianiem | Sprawdź ważność tokenu i uprawnienia |

## Programowanie lokalne

Podczas programowania lokalnego klient może uruchomić serwer jako podproces i
wymieniać komunikaty za pośrednictwem standardowego wejścia i wyjścia (stdio). Rozwiązanie w
[TypeScript](./solution/typescript/README.md) wyjaśnia, jak je zbudować
i uruchomić. Serwer oczekuje komunikatów MCP na stdin i nie otwiera portu HTTP;
nie próbuj łączyć się z nim za pomocą adresu URL w przeglądarce.

## Tworzenie pierwszego serwera MCP

Omówiliśmy już [podstawowe pojęcia](../../01-CoreConcepts/README.md) w poprzedniej lekcji, więc teraz czas wykorzystać zdobytą wiedzę w praktyce.

### Możliwości serwera

Zanim zaczniemy pisać kod, przypomnijmy sobie, co potrafi serwer:

Serwer MCP może na przykład:

- Uzyskiwać dostęp do lokalnych plików i baz danych
- Łączyć się ze zdalnymi interfejsami API
- Wykonywać obliczenia
- Integrować się z innymi narzędziami i usługami
- Udostępniać interfejs użytkownika do interakcji

Skoro wiemy już, co możemy dzięki niemu zrobić, zacznijmy programować.

## Ćwiczenie: tworzenie serwera

Wybierz jeden język i wykonaj instrukcje z odpowiedniej sekcji na każdym etapie. Aby utworzyć serwer:

- Zainstaluj SDK MCP.
- Utwórz projekt i skonfiguruj jego strukturę.
- Napisz kod serwera.
- Przetestuj serwer.

### -1- Tworzenie projektu

#### TypeScript

Skorzystaj z dołączonego do repozytorium [rozwiązania w TypeScript](solution/typescript/README.md)lub utwórz nowy projekt modułu ES:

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

W przypadku Javy utwórz projekt Spring Boot:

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

Rozpakuj plik zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Dodaj do pliku *pom.xml* następującą pełną konfigurację:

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

Dołączony przykład korzysta z Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 i Java 25. Nie są potrzebne żadne repozytoria snapshot ani milestone.

Wybierz samodzielny wariant nowoczesnego protokołu, dostępny pod adresem `/mcp`, w pliku
*src/main/resources/application.properties*. Nie polegaj na domyślnym transporcie ani nie zastępuj go starszym trybem Streamable HTTP opartym na sesjach:
Nie korzystaj z domyślnego transportu ani ze starszego trybu Streamable HTTP opartego na sesjach:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

W przypadku lokalnego serwera HTTP skopiuj do projektu dołączony do repozytorium plik
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
do tej samej ścieżki pakietu. Weryfikuje on nagłówki Host i Origin
w przypadku dostępu przez interfejs loopback. Serwer jest lokalnym przykładem, a nie
zabezpieczonym wdrożeniem zdalnym.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Dodawanie zależności

Po utworzeniu projektu dodajmy teraz zależności:

#### TypeScript

Użyj Node.js 26.14.0 LTS. Zainstaluj osobne pakiety SDK, a nie przestarzały pakiet monolityczny:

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

W systemie macOS lub Linux aktywuj środowisko za pomocą `source venv/bin/activate`
zamiast tego.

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

### -3- Tworzenie plików projektu

#### TypeScript

Pakiet [rozwiązania](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) zawiera powtarzalny plik blokady zależności i skrypty kompilacji. Użyj jego poleceń `tsconfig.json`, `src/index.ts`i kompiluj za pomocą `npm run build`.

#### Python

Utwórz w edytorze plik o nazwie *server.py* .

#### .NET

Zainstaluj wymagane pakiety NuGet (w tej lekcji używamy zestawu SDK .NET 10):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

W projektach Java Spring Boot struktura projektu jest tworzona automatycznie.

#### Rust

W języku Rust plik *src/main.rs* jest tworzony domyślnie po uruchomieniu polecenia `cargo init`. Otwórz plik i usuń domyślny kod.

### -4- Tworzenie kodu serwera

#### TypeScript

Zaimportuj nowoczesny serwer i punkt wejścia obsługujący żądania. Umieść rejestracje w fabryce; punkt wejścia dodaje mechanizm wykrywania, metadane każdego żądania i pola wyników przesyłane w komunikatach.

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

W przypadku Javy utwórz podstawowe składniki serwera. Najpierw zmodyfikuj główną klasę aplikacji:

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

Utwórz usługę kalkulatora *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>Opcjonalne komponenty diagnostyczne dla Javy</summary>

Te dodatki nie zabezpieczają serwera
na potrzeby produkcyjne; wdrożenie zdalne wymaga dodatkowych zabezpieczeń.

Utwórz konfigurację uruchamiania *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

Utwórz kontroler stanu *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

Utwórz procedurę obsługi wyjątków *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

Utwórz niestandardowy baner *src/main/resources/banner.txt*:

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

Dodaj poniższy kod na początku pliku *src/main.rs* . Importuje on biblioteki i moduły niezbędne dla serwera MCP.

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

Serwer kalkulatora będzie prosty — będzie dodawać do siebie dwie liczby. Utwórzmy strukturę reprezentującą żądanie kalkulatora.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Następnie utwórz strukturę reprezentującą serwer kalkulatora. Będzie ona zawierać router narzędzi używany do ich rejestrowania.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Teraz możemy zaimplementować `Calculator` strukturę, aby utworzyć nową instancję serwera, a także zaimplementować procedurę obsługi serwera, która udostępni informacje o serwerze.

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

Na koniec musimy zaimplementować funkcję main, aby uruchomić serwer. Funkcja ta utworzy instancję `Calculator` struktury i będzie ją obsługiwać za pośrednictwem standardowego wejścia/i wyjścia.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Serwer jest już skonfigurowany tak, aby udostępniać podstawowe informacje o sobie. Następnie dodamy narzędzie wykonujące dodawanie.

### -5- Dodawanie narzędzia i zasobu

Dodaj narzędzie i zasób, wprowadzając poniższy kod:

#### TypeScript

Wewnątrz fabryki zarejestruj narzędzie z kompletnym schematem i szablonem zasobu:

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

Wyniki narzędzi zawierają `content`, a wyniki zasobów zawierają `contents`. SDK dodaje `resultType: "complete"` na granicy komunikacji.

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

W powyższym kodzie wykonaliśmy następujące czynności:

- Zdefiniowano narzędzie `add` przyjmujące parametry `a` i `b`, oba będące liczbami całkowitymi.
- Utworzono zasób o nazwie `greeting` przyjmujący parametr `name`.

#### .NET

Dodaj to do pliku Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Narzędzia zostały już utworzone w poprzednim kroku.

#### Rust

Dodaj nowe narzędzie wewnątrz bloku `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Końcowy kod

Dodajmy ostatni potrzebny kod, aby uruchomić serwer:

#### TypeScript

Udostępnij fabrykę zamiast ręcznie konfigurować starsze połączenie. Uzupełnij `src/index.ts`:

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

Utwórz plik Program.cs o następującej zawartości:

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

Kompletna klasa głównej aplikacji powinna wyglądać następująco:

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

Końcowy kod serwera w Rust powinien wyglądać następująco:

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

### -7- Testowanie serwera

Uruchom serwer za pomocą następującego polecenia:

#### TypeScript

Zbuduj aplikację przed połączeniem klienta:

```sh
npm run build
```

`npm start` oczekuje na komunikaty JSON-RPC na standardowym wejściu. Klient lub Inspector zazwyczaj sam uruchamia ten proces.

#### Python

```sh
mcp run server.py
```

Serwer oczekuje na klienta przez stdio. Zatrzymaj go za pomocą Ctrl+C przed uruchomieniem
Inspector, który uruchamia własny proces serwera.

#### .NET

W katalogu projektu:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Uruchom następujące polecenia, aby sformatować i uruchomić serwer:

```sh
cargo fmt
cargo run
```

### -8- Uruchamianie za pomocą inspectora

Inspector to świetne narzędzie, które może uruchomić serwer i umożliwia interakcję z nim, dzięki czemu możesz sprawdzić, czy działa. Uruchommy go:

> [!NOTE]
> pole „command” może wyglądać inaczej, ponieważ zawiera polecenie uruchamiające serwer w używanym środowisku wykonawczym/

#### TypeScript

Uruchom Inspector 2.18.0 z włączonym nowoczesnym wykrywaniem:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Wybierz erę protokołu **nowoczesną** również w interfejsie Inspector. Klient musi przypiąć `2026-07-28`; domyślnie klient SDK używa starszej wersji.

#### Python

Z katalogu zawierającego `server.py`uruchom przypiętą wersję Inspector:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Jeśli używasz narzędzia lub środowiska IDE, które umożliwia konfigurowanie poleceń i argumentów do uruchamiania skryptów, 
pamiętaj, aby ustawić `python` w polu `Command` oraz `server.py` jako `Arguments`. Dzięki temu skrypt zostanie uruchomiony prawidłowo.

#### .NET

W katalogu projektu:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Upewnij się, że serwer kalkulatora jest uruchomiony, a następnie uruchom Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

W interfejsie webowym inspectora:

1. Wybierz „Streamable HTTP” jako typ transportu
2. Ustaw adres URL na: `http://127.0.0.1:8080/mcp`
3. Kliknij „Connect”

Poniższy zrzut ekranu starszej wersji Inspector 0.10.2 przedstawia wynik działania narzędzia. Pokazuje on
przestarzały transport HTTP+SSE, a nie bieżącą konfigurację Java przedstawioną powyżej.

![Inspector 0.10.2 pokazujący wynik dzielenia za pośrednictwem starszego transportu HTTP+SSE.](../../../../translated_images/pl/tool.163d33e3ee307e20.webp)

Następnie wejdź w interakcję z serwerem.

Dwa kolejne zrzuty ekranu przedstawiają Inspector 0.8.0 z innym serwerem stdio.
Pokazują one wyłącznie stan połączenia, a nie konfigurację Java ani
bieżący układ Inspector.

![Inspector 0.8.0 pokazujący rozłączony serwer stdio i przycisk Connect.](../../../../translated_images/pl/connect.141db0b2bd05f096.webp)

1. Połącz się z serwerem. Poniższy starszy zrzut ekranu pokazuje zielony wskaźnik
   **Połączono** .

   ![Inspector 0.8.0 pokazujący połączony serwer stdio i zielony wskaźnik Connected.](../../../../translated_images/pl/connected.73d1e042c24075d3.webp)

1. Wybierz **Narzędzia**, , aby wyświetlić listę narzędzi, wybierz `add`, a następnie wypełnij wartości parametrów.

   Poniższy starszy zrzut ekranu przedstawiający stdio pokazuje wynik `add` :

   ![Inspector 0.8.0 pokazujący dane wejściowe dodawania 7 i 9 oraz wynik 16.](../../../../translated_images/pl/ran-tool.a5a6ee878c1369ec.webp)

Gratulacje, udało Ci się utworzyć i uruchomić pierwszy serwer!

#### Rust

Aby uruchomić serwer Rust za pomocą interfejsu wiersza poleceń MCP Inspector, użyj następującego polecenia:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### Oficjalne SDK

MCP udostępnia oficjalne SDK dla wielu języków:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) — rozwijane we współpracy z Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) — rozwijane we współpracy ze Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) — oficjalna implementacja w TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) — oficjalna implementacja w Pythonie
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) — oficjalna implementacja w Kotlinie
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) — rozwijane we współpracy z Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) — oficjalna implementacja w Rust

## Najważniejsze wnioski

- Konfiguracja środowiska programistycznego MCP jest prosta dzięki SDK dostosowanym do poszczególnych języków
- Tworzenie serwerów MCP obejmuje tworzenie i rejestrowanie narzędzi z przejrzystymi schematami
- Testowanie i debugowanie są niezbędne do tworzenia niezawodnych implementacji MCP

## Sprawdź swoją wiedzę

Co się dzieje, gdy klient wywołuje narzędzie serwera? Serwer uruchamia procedurę obsługi
narzędzia i zwraca jego wynik klientowi. Bezpieczna procedura obsługi musi sprawdzać
dane wejściowe.

## Przykłady

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Zadanie

Utwórz prosty serwer MCP z wybranym narzędziem:

1. Zaimplementuj narzędzie w wybranym języku (.NET, Java, Python, TypeScript lub Rust).
2. Zdefiniuj parametry wejściowe i wartości zwracane.
3. Uruchom narzędzie Inspector, aby upewnić się, że serwer działa zgodnie z oczekiwaniami.
4. Przetestuj implementację przy użyciu różnych danych wejściowych.

## Rozwiązanie

[Rozwiązanie](./solution/README.md)

## Dodatkowe materiały

- [Tworzenie agentów za pomocą Model Context Protocol na platformie Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Co dalej

Dalej: [Wprowadzenie do klientów MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->