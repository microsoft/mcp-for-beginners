# MCP 시작하기

이 강의의 대상 사양은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 초급. **예상 소요 시간:** 설정 시간 제외 45~90분.
**선행 학습:** [핵심 개념](../../01-CoreConcepts/README.md) 및 기본
선택한 언어의 프로그래밍.

**학습 경로:** [이전: 핵심 개념](../../01-CoreConcepts/README.md) |
[다음: 클라이언트 만들기](../02-client/README.md).

Model Context Protocol의 첫 단계를 시작해 보세요 (MCP)! MCP를 처음 접하거나 이해를 더 깊게 하고 싶다면, 이 가이드에서 필수적인 설정 및 개발 과정을 안내합니다. MCP를 통해 AI 모델과 애플리케이션을 원활하게 통합하는 방법을 알아보고, MCP 기반 솔루션을 만들고 테스트할 환경을 빠르게 준비하는 방법을 배워 보세요.

> 요약: AI 앱을 만든다면 LLM에 도구와 기타 리소스를 추가할 수 있다는 점을 알고 있을 것입니다 (대규모 언어 모델)에 추가하면 LLM의 지식이 더 풍부해집니다. 하지만 이러한 도구와 리소스를 서버에 두면, LLM 없이도 모든 클라이언트가 앱과 서버의 기능을 사용할 수 있습니다/LLM 없이도.

## 개요

이 강의에서는 기본 MCP 서버를 만들고 테스트하는 방법을 안내합니다.
다음 강의에서는 이 서버에 연결하는 클라이언트를 소개합니다.

Model Context Protocol (MCP) 은 애플리케이션이 LLM에 컨텍스트를 제공하는 방식을 표준화하는 개방형 프로토콜입니다. MCP를 AI 애플리케이션을 위한 USB-C 포트라고 생각해 보세요. AI 모델을 다양한 데이터 원본 및 도구에 연결하는 표준 방식을 제공합니다.

## 학습 목표

이 강의를 마치면 다음을 할 수 있습니다.

- C#언어용 MCP 개발 환경 설정
- 언어별 도구와 리소스를 갖춘 로컬 MCP 서버 구축
- 서버 테스트 및 일반적인 설정 문제 해결

## MCP 환경 설정

MCP 작업을 시작하기 전에 개발 환경을 준비하고 기본적인 작업 흐름을 이해하는 것이 중요합니다. 이 섹션에서는 MCP를 원활하게 시작할 수 있도록 초기 설정 단계를 안내합니다.

### 선행 조건

MCP 개발을 시작하기 전에 다음을 준비하세요.

- **개발 환경**: 선택한 언어에 맞는 (C#, Java, Python, TypeScript 또는 Rust)
- **IDE/편집기**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm 또는 최신 코드 편집기
- **패키지 관리자**: NuGet, Maven/Gradle, pip, npm/yarn 또는 Cargo
- **API 키**: 로컬 서버에는 필요하지 않습니다. AI
  서비스를 호출하는 예제에는 키가 필요할 수 있습니다. 키를 소스 제어에 절대 커밋하지 마세요.

## 기본 MCP 서버 구조

일반적인 MCP 서버에는 다음이 포함됩니다.

- **서버 구성**: 포트, 인증 및 기타 설정 지정
- <strong>리소스</strong>: LLM에서 사용할 수 있는 데이터 및 컨텍스트
- <strong>도구</strong>: 모델이 호출할 수 있는 기능
- <strong>프롬프트</strong>: 텍스트 생성 또는 구조화를 위한 템플릿

연습에서는 서버를 만들고 도구를 등록한 다음 시작하여 요청을
처리합니다. TypeScript 예제에서는 인사말 리소스도 등록하고
코드 검토 프롬프트도 등록합니다.

### 요청과 응답의 예

SDK가 JSON-RPC 봉투를 구성해 주지만, 로그나 Inspector 추적을 살펴볼 때는 그 형식을 알아 두면 유용합니다. 다음은
앞으로 만들 `tools/call` 도구에 대한 요청과
`add` 그 결과입니다. 이 형식은 과정의
공유 [와이어 전송 기록](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| 필드 | 의미 |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 프레이밍입니다. 응답은 요청의 `id` 값을 그대로 포함하므로 클라이언트가 요청과 응답을 대응시킬 수 있습니다. 재시도할 때는 새 값을 사용합니다. `id`. |
| `method`, `params.name`, `params.arguments` | 동작: 다음 인수로 `add` 도구를 호출합니다. |
| `_meta` › `protocolVersion` | 모든 요청에 필수입니다. 서버는 지원하지 않는 버전이면 `-32022` 으로 응답합니다. |
| `_meta` › `clientCapabilities` | 비어 있더라도 모든 요청에 필수입니다. 서버는 이전 요청을 근거로 기능을 추론해서는 안 됩니다. |
| `_meta` › `clientInfo` | 선택 사항입니다. 클라이언트는 이를 보내는 것이 좋습니다. 자체 보고된 값이며 검증되지 않았으므로, 서버는 보안 결정에 이를 사용하지 않는 것이 좋습니다. 자격 증명은 여기에 넣지 말고 HTTP와 같은 전송 계층의 `Authorization` 헤더로 전달해야 합니다. |
| `result.resultType` | 2026-07-28 결과에서 필수입니다. `complete` 는 최종 답변임을 나타냅니다. |
| `result.content` | 도구 출력입니다. 도구 호출이 실패해도 결과는 반환되며, 여기에 `isError: true`. |
| `result._meta` › `serverInfo` | 선택 사항입니다. 서버에서 보내는 것이 좋습니다. 이는 와 같은 자체 보고 값입니다. `clientInfo`. |

이 요청 전에 `initialize` 핸드셰이크가 없고 세션 ID도 없습니다. 각
요청에는 자체 버전과 기능이 포함됩니다. HTTP에서는 동일한 값이
및 `Mcp-Method`, `Mcp-Name`헤더에도 반영되며, 이는 `MCP-Protocol-Version`
에서 살펴봅니다. [HTTP 스트리밍](../06-http-streaming/README.md).
요청별 필드의 전체 목록은 다음을 참조하세요.
[일반 필드: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## 테스트 및 디버깅

MCP 서버 테스트를 시작하기 전에 사용 가능한 도구와 디버깅 모범 사례를 이해하는 것이 중요합니다. 효과적인 테스트를 수행하면 서버가 예상대로 동작하는지 확인하고 문제를 빠르게 파악하고 해결할 수 있습니다. 다음 섹션에서는 MCP 구현을 검증하는 권장 방법을 설명합니다.

MCP는 서버 테스트와 디버깅을 위한 도구를 제공합니다.

- **Inspector 도구**, 이 그래픽 인터페이스를 사용하면 서버에 연결해 도구, 프롬프트 및 리소스를 테스트할 수 있습니다.
- **curl**, curl과 같은 명령줄 도구나 HTTP 명령을 만들고 실행할 수 있는 다른 클라이언트를 사용해 서버에 연결할 수도 있습니다.

### MCP Inspector 사용

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) 는 다음 작업을 지원하는 시각적 테스트 도구입니다.

1. **서버 기능 탐색**: 사용 가능한 리소스, 도구 및 프롬프트 자동 감지
2. **도구 실행 테스트**: 다양한 매개변수를 시도하고 응답을 실시간으로 확인
3. **서버 메타데이터 보기**: 서버 정보, 스키마 및 구성 확인

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

빌드된 [TypeScript 솔루션](./solution/typescript/README.md).
에서 실행하세요. Inspector에서 최신 프로토콜 시대를 선택한 다음 서버에 연결해 도구를 나열합니다. npm 레지스트리에서 버전 2.18.0을 사용할 수 없다면 다음을 참조하세요.
해당
Inspector 강의 [에서](../13-mcp-inspector/README.md#installation) 공식 릴리스 대안을 확인하세요.
이전 Inspector 0.8.0의 스크린샷은 연결된 stdio 서버를 보여 줍니다.

초록색
연결됨 **표시기가 보입니다. 레이아웃과 탭은** Inspector 2.18.0의 참고 자료로 사용할 수 없습니다.
연결된 stdio 서버와 초록색 연결됨 표시기를 보여 주는 Inspector 0.8.0.

![일반적인 설정 문제와 해결 방법](../../../../translated_images/ko/connected.73d1e042c24075d3.webp)

## 문제

| 가능한 해결 방법 | 연결 거부됨 |
|-------|-------------------|
| 서버가 실행 중인지, 포트가 올바른지 확인하세요. | 도구 실행 오류 |
| 매개변수 유효성 검사와 오류 처리를 검토하세요. | 인증 실패 |
| API 키와 권한을 확인하세요. | 스키마 유효성 검사 오류 |
| 매개변수가 정의된 스키마와 일치하는지 확인하세요. | 서버가 시작되지 않음 |
| 포트 충돌이나 누락된 종속성이 있는지 확인하세요. | CORS 오류 |
| 교차 출처 요청에 적절한 CORS 헤더를 구성하세요. | 인증 문제 |
| 토큰의 유효성과 권한을 확인하세요. | 로컬 개발 |

## 로컬 개발에서는 클라이언트가 서버를 하위 프로세스로 시작하고

표준 입력과 출력을 통해 메시지를 주고받을 수 있습니다
stdio (입니다.)TypeScript 솔루션
[에서는 빌드 방법을 설명하며](./solution/typescript/README.md) 실행 방법도 설명합니다. 서버는 stdin에서 MCP 메시지를 기다리며 HTTP 포트를 열지 않습니다.
브라우저 URL로 연결하려고 하지 마세요.
첫 MCP 서버 만들기

## 이전 강의에서

핵심 개념 [을 살펴봤으니, 이제 그 지식을 실제로 활용해 보겠습니다.](../../01-CoreConcepts/README.md) 서버가 할 수 있는 일

### 코드를 작성하기 전에 서버가 할 수 있는 일을 간단히 되짚어 보겠습니다.

예를 들어 MCP 서버는 다음을 할 수 있습니다.

로컬 파일 및 데이터베이스에 액세스

- 원격 API에 연결
- 계산 수행
- 다른 도구 및 서비스와 통합
- 상호 작용을 위한 사용자 인터페이스 제공
- 좋습니다. 이제 서버로 무엇을 할 수 있는지 알았으니 코딩을 시작해 보겠습니다.

연습: 서버 만들기

## 언어를 하나 선택하고 각 단계에서 해당 언어의 섹션을 따르세요. 서버를 만들려면 다음을 수행합니다.

MCP SDK를 설치합니다.

- 프로젝트를 만들고 프로젝트 구조를 설정합니다.
- 서버 코드를 작성합니다.
- 서버를 테스트합니다.
- -1- 프로젝트 만들기

### TypeScript

#### 저장소에 포함된

TypeScript 솔루션 [을 사용하거나 새 ES 모듈 프로젝트를 만드세요.](solution/typescript/README.md)Python

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### .NET

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### Java

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java의 경우 Spring Boot 프로젝트를 만드세요.

zip 파일의 압축을 풉니다.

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

다음 전체 구성을

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

pom.xml *파일에 추가합니다.* 저장소에 포함된 샘플은 Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK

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

2.2.0 및 Java 25를 사용합니다. 스냅샷이나 마일스톤 저장소는 필요하지 않습니다.
자체 포함된 최신 프로토콜을 선택하고 다음 주소에서 제공하세요.

, `/mcp`src
*main/resources/application.properties/전송 계층의*. 기본값에 의존하거나 기존 세션 기반 Streamable HTTP 모드로 대체하지 마세요.
로컬 HTTP 서버를 사용하려면 저장소에 포함된 파일을 복사하세요.

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

프로젝트의 동일한 패키지 경로에 넣습니다. 이 파일은 루프백 액세스를 위해 Host 및 Origin 헤더를 검증합니다.
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
서버는 로컬 예제이며 보안이 적용된 원격
배포용이 아닙니다.
Rust

#### -2- 종속성 추가

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### 프로젝트를 만들었으니 다음으로 종속성을 추가해 보겠습니다.

TypeScript

#### Node.js 26.14.0 LTS를 사용하세요. 레거시 단일 패키지가 아니라 분리된 SDK를 설치합니다.

Python

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### macOS 또는 Linux에서는 환경을 활성화할 때 다음을 사용하세요.

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

대신. `source venv/bin/activate`
Java

#### Rust

```bash
./mvnw clean install -DskipTests
```

#### -3- 프로젝트 파일 만들기

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### TypeScript

#### 이

솔루션 패키지 [에는 재현 가능한 잠금 파일과 빌드 스크립트가 포함되어 있습니다. 해당 패키지의](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) 를 사용하고, `tsconfig.json`를 만들고, `src/index.ts`로 빌드하세요. `npm run build`.

#### Python

편집기에서 *server.py* 라는 파일을 만드세요.

#### .NET

필요한 NuGet 패키지를 설치합니다 (이 강의에서는 .NET 10 SDK를 사용합니다):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Java Spring Boot 프로젝트에서는 프로젝트 구조가 자동으로 생성됩니다.

#### Rust

Rust에서는 *src/main.rs* 를 실행하면 기본적으로 파일이 생성됩니다. 파일을 열고 기본 코드를 삭제하세요. `cargo init`-4- 서버 코드 만들기

### TypeScript

#### 최신 서버 및 서비스 진입점을 가져옵니다. 팩토리에 등록 코드를 작성하세요. 서비스 진입점은 검색, 요청별 메타데이터 및 와이어 결과 필드를 추가합니다.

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

#### Java에서는 핵심 서버 구성 요소를 만듭니다. 먼저 메인 애플리케이션 클래스를 수정합니다.

src

*main/java/com/microsoft/mcp/sample/server/McpServerApplication.java/계산기 서비스를 만듭니다*:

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

src *main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java/선택 사항인 Java 진단 구성 요소*:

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
<summary>이러한 추가 구성은</summary>

프로덕션 환경에서 서버를 보호하지 않습니다.
원격 배포에는 추가 제어가 필요합니다.

시작 구성 만들기 *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

상태 확인 컨트롤러 만들기 *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

예외 처리기 만들기 *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

사용자 지정 배너 만들기 *src/main/resources/banner.txt*:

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

다음 코드를 *src/main.rs* 파일의 맨 위에 추가하세요. 이 코드는 MCP 서버에 필요한 라이브러리와 모듈을 가져옵니다.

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

계산기 서버는 두 숫자를 더하는 간단한 서버로 만들겠습니다. 계산기 요청을 나타내는 구조체를 만들어 보겠습니다.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

다음으로 계산기 서버를 나타내는 구조체를 만드세요. 이 구조체에는 도구를 등록하는 데 사용하는 도구 라우터가 포함됩니다.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

이제 `Calculator` 구조체를 구현하여 서버의 새 인스턴스를 만들고, 서버 정보를 제공하는 서버 핸들러를 구현할 수 있습니다.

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

마지막으로 서버를 시작할 main 함수를 구현해야 합니다. 이 함수는 `Calculator` 구조체의 인스턴스를 만들고 표준 입력/출력으로 서비스를 제공합니다.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

이제 서버가 자체에 대한 기본 정보를 제공하도록 설정되었습니다. 다음으로 덧셈을 수행하는 도구를 추가하겠습니다.

### -5- 도구와 리소스 추가

다음 코드를 추가하여 도구와 리소스를 만드세요:

#### TypeScript

팩토리 내부에서 전체 스키마를 갖춘 도구와 리소스 템플릿을 등록합니다:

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

도구 결과에는 `content`이 포함되고, 리소스 결과에는 `contents`이 포함됩니다. SDK는 전송 경계에서 `resultType: "complete"` 를 추가합니다.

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

앞서 작성한 코드에서 다음을 수행했습니다:

- 도구를 정의했습니다 `add` 매개변수를 받는 `a` 도구이며 `b`둘 다 정수입니다.
- 다음 이름의 리소스를 만들었습니다: `greeting` 매개변수를 받는 `name`.

#### .NET

이 코드를 Program.cs 파일에 추가하세요:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

이전 단계에서 도구를 이미 만들었습니다.

#### Rust

새 도구를 다음 블록 안에 추가하세요: `impl Calculator` 블록:

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- 최종 코드

서버를 시작하는 데 필요한 마지막 코드를 추가해 보겠습니다:

#### TypeScript

기존 연결을 직접 연결하는 대신 팩토리를 제공하세요. 전체 `src/index.ts`:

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

다음 내용으로 Program.cs 파일을 만드세요:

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

완성된 메인 애플리케이션 클래스는 다음과 같아야 합니다:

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

Rust 서버의 최종 코드는 다음과 같아야 합니다:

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

### -7- 서버 테스트

다음 명령으로 서버를 시작하세요:

#### TypeScript

클라이언트를 연결하기 전에 빌드하세요:

```sh
npm run build
```

`npm start` 는 stdin에서 JSON-RPC를 기다립니다. 일반적으로 클라이언트나 Inspector가 이 프로세스를 직접 실행합니다.

#### Python

```sh
mcp run server.py
```

서버는 stdio를 통해 클라이언트를 기다립니다. Ctrl+C를 눌러 서버를 중지한 후
자체 서버 프로세스를 실행하는 Inspector를 시작하세요.

#### .NET

프로젝트 디렉터리에서 실행하세요:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

다음 명령을 실행하여 서버 형식을 지정하고 실행하세요:

```sh
cargo fmt
cargo run
```

### -8- Inspector를 사용하여 실행

Inspector는 서버를 시작하고 상호 작용할 수 있게 해 주는 유용한 도구로, 서버가 제대로 작동하는지 테스트할 수 있습니다. 시작해 보겠습니다:

> [!NOTE]
> 특정 런타임으로 서버를 실행하는 명령이므로 "command" 필드의 내용은 다를 수 있습니다/

#### TypeScript

최신 검색 기능을 활성화한 상태로 Inspector 2.18.0을 실행하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

프로토콜 시대 선택 <strong>최신</strong> 도 Inspector UI에서 선택하세요. 클라이언트는 `2026-07-28`를 고정해야 합니다. SDK 클라이언트의 기본값은 레거시입니다.

#### Python

다음이 포함된 디렉터리에서 `server.py`고정된 Inspector를 시작하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

스크립트 실행을 위한 명령과 인수를 설정할 수 있는 도구나 IDE를 사용하는 경우, 
다음을 설정하세요 `python` 의 `Command` 필드에 넣고 `server.py` 다음을 `Arguments`로 지정하세요. 이렇게 하면 스크립트가 올바르게 실행됩니다.

#### .NET

프로젝트 디렉터리에서 실행하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

계산기 서버가 실행 중인지 확인한 다음 Inspector를 시작하세요:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Inspector 웹 인터페이스에서:

1. 전송 유형으로 "Streamable HTTP"를 선택합니다
2. URL을 다음과 같이 설정합니다: `http://127.0.0.1:8080/mcp`
3. "Connect"를 클릭합니다

다음은 이전 버전인 Inspector 0.10.2의 스크린샷으로, 도구 결과를 보여 줍니다. 이 스크린샷은
현재 Java 설정이 아니라 더 이상 사용되지 않는 HTTP+SSE 전송 방식을 보여 줍니다.

![레거시 HTTP+SSE를 통해 나누기 결과를 표시하는 Inspector 0.10.2.](../../../../translated_images/ko/tool.163d33e3ee307e20.webp)

다음으로 서버와 상호 작용해 보세요.

다음 두 스크린샷은 다른 stdio 서버를 사용하는 Inspector 0.8.0을 보여 줍니다.
이 스크린샷은 연결 상태만 보여 주며, Java 설정이나 현재 Inspector 레이아웃을
보여 주는 것은 아닙니다.

![연결이 끊긴 stdio 서버와 Connect 버튼을 표시하는 Inspector 0.8.0.](../../../../translated_images/ko/connect.141db0b2bd05f096.webp)

1. 서버에 연결하세요. 아래의 이전 스크린샷에는 초록색
   <strong>연결됨</strong> 표시기가 보입니다.

   ![연결된 stdio 서버와 초록색 Connected 표시기를 보여 주는 Inspector 0.8.0.](../../../../translated_images/ko/connected.73d1e042c24075d3.webp)

1. 선택하세요 <strong>도구</strong>, 목록에서 도구를 나열하고 `add`를 선택한 다음 매개변수 값을 입력하세요.

   아래의 이전 stdio 스크린샷은 `add` 결과를 보여 줍니다:

   ![입력값 7과 9, 결과 16을 표시하는 Inspector 0.8.0.](../../../../translated_images/ko/ran-tool.a5a6ee878c1369ec.webp)

첫 번째 서버를 만들고 실행하는 데 성공했습니다!

#### Rust

MCP Inspector CLI로 Rust 서버를 실행하려면 다음 명령을 사용하세요:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### 공식 SDK

MCP는 여러 언어를 위한 공식 SDK를 제공합니다:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Microsoft와 협력하여 유지 관리
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Spring AI와 협력하여 유지 관리
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 공식 TypeScript 구현
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 공식 Python 구현
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 공식 Kotlin 구현
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Loopwork AI와 협력하여 유지 관리
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 공식 Rust 구현

## 핵심 요점

- 언어별 SDK를 사용하면 MCP 개발 환경을 간편하게 설정할 수 있습니다
- MCP 서버를 만들려면 명확한 스키마를 갖춘 도구를 생성하고 등록해야 합니다
- 안정적인 MCP 구현을 위해서는 테스트와 디버깅이 필수적입니다

## 이해도 확인

클라이언트가 서버 도구를 호출하면 어떤 일이 발생할까요? 서버는 도구
핸들러를 실행하고 그 결과를 클라이언트에 반환합니다. 안전한 핸들러는
입력을 검증해야 합니다.

## 샘플

- [Java 계산기](../samples/java/calculator/README.md)
- [.NET 계산기](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 계산기](../samples/javascript/README.md)
- [TypeScript 계산기](../samples/typescript/README.md)
- [Python 계산기](../../../../03-GettingStarted/samples/python)
- [Rust 계산기](../../../../03-GettingStarted/samples/rust)

## 과제

원하는 도구를 사용하는 간단한 MCP 서버를 만드세요:

1. 원하는 언어로 도구를 구현합니다 (.NET, Java, Python, TypeScript 또는 Rust).
2. 입력 매개변수와 반환값을 정의합니다.
3. Inspector 도구를 실행하여 서버가 의도한 대로 작동하는지 확인합니다.
4. 다양한 입력값으로 구현을 테스트합니다.

## 해결 방법

[해결 방법](./solution/README.md)

## 추가 리소스

- [Azure에서 Model Context Protocol을 사용하여 에이전트 빌드](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 다음 단계

다음: [MCP 클라이언트 시작하기](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->