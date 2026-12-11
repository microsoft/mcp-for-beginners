# 계산기 LLM 클라이언트

> [!NOTE]
> 이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> LangChain4j 1.24.1 및 Spring Boot 4.1.2를 사용합니다. 클라이언트는 명시적으로
> `2026-07-28`를 선택하므로 이전 핸드셰이크 방식으로 조용히 대체되지 않습니다.
> Spring AI 2.1.0의 `MODERN` 전송 방식을 사용해 1장의 서버를 시작하세요.

LangChain4j를 사용해 MCP (모델 컨텍스트 프로토콜) 계산기 서비스를 MiniMax OpenAI 호환 API를 통해 사용하는 방법을 보여 주는 Java 애플리케이션입니다.
LLM은 대규모 언어 모델입니다. 도구 정의는 모델이 사용할 수 있는
작업과 해당 작업이 허용하는 인수를 알려 줍니다.

## 배우게 될 내용

모델을 계산기 서버에 연결하고 응답을 살펴봅니다.

## 사전 요구 사항

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (또는 포함된 Maven 래퍼 사용)
- MiniMax API 키
- 다음 [계산기 서버](../../../01-first-server/solution/java/README.md)
  가 실행 중이어야 합니다: `http://127.0.0.1:8080/mcp`

이 디렉터리에서 명령을 실행하세요. 공급자 요청에 요금이 부과될 수 있습니다.
예제 프롬프트와 도구 정의가 MiniMax로 전송됩니다. 내용을 변경할 경우
민감하지 않은 예제를 사용하세요.

모델이 제안한 각 도구 호출의 이름과 인수를 확인하세요.
를 입력하면 `y` 승인됩니다. 다른 답변을 입력하거나 대화형
콘솔 없이 실행하면 호출이 거부됩니다. 승인했다고 해서 도구가 안전하다는 뜻은 아닙니다.

## API 키 가져오기

이 애플리케이션은 MiniMax OpenAI 호환 API를 사용합니다. 키와 엔드포인트를 가져오려면 다음 단계를 따르세요:

### 1. 엔드포인트 선택
1. 전역 엔드포인트에는 `https://api.minimax.io/v1` 를 사용하세요
2. 중국 엔드포인트에는 `https://api.minimaxi.com/v1` 를 사용하세요

### 2. API 키 만들기
1. MiniMax 계정에서 MiniMax API 키를 만드세요
2. 키를 안전한 곳에 보관하세요

### 3. 환경 변수 설정

#### Windows에서 (명령 프롬프트):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windows에서 (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS에서/Linux에서:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## 설정 및 설치

1. **프로젝트 디렉터리를 복제하거나 해당 디렉터리로 이동**

2. **종속성 설치**:
   ```cmd
   mvnw clean install
   ```
   macOS에서/Linux에서:
   ```bash
   ./mvnw clean install
   ```
   또는 Maven을 전역으로 설치한 경우:
   ```cmd
   mvn clean install
   ```

3. **환경 변수 설정** (위의 "API 키 가져오기" 섹션을 참조하세요)

4. **MCP 계산기 서비스 시작**:
   클라이언트보다 먼저 연결된 계산기 서버를 시작하세요. Streamable HTTP
   엔드포인트는 `http://127.0.0.1:8080/mcp`.

## 애플리케이션 실행

Windows에서:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS에서/Linux에서:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## 애플리케이션의 동작

이 애플리케이션은 계산기 서비스와의 세 가지 주요 상호작용을 보여 줍니다:

1. <strong>덧셈</strong>: 24.5와 17.3의 합을 계산합니다
2. <strong>제곱근</strong>: 144의 제곱근을 계산합니다
3. <strong>도움말</strong>: 사용 가능한 계산기 함수를 표시합니다

## 예상 출력

정상적으로 실행되면 다음과 비슷한 출력이 표시됩니다:
모델의 표현과 도구 선택은 달라질 수 있습니다.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## 문제 해결

### 일반적인 문제

1. **"OPENAI_API_KEY 환경 변수가 설정되지 않음"**
   - 애플리케이션을 실행하는 터미널에서 `OPENAI_API_KEY` 를 설정하세요.
   - 새 터미널을 열었다면 애플리케이션을 실행하기 전에 다시 설정하세요.

2. **에 대한 연결이 거부됨 `127.0.0.1:8080`**
   - MCP 계산기 서비스가 8080 포트에서 실행 중인지 확인하세요
   - 다른 서비스가 8080 포트를 사용 중인지 확인하세요

3. **"인증 실패"**
   - API 키가 유효한지 확인하세요
   - 가 `OPENAI_BASE_URL` 사용하려는 엔드포인트와 일치하는지 확인하세요

4. **Maven 빌드 오류**
   - Java 25 LTS를 사용 중인지 확인하세요: `java -version`
   - 빌드를 정리해 보세요: `mvnw clean`

### 디버깅

디버그 로깅을 사용하려면 실행 시 다음 JVM 인수를 추가하세요:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

로그에 요청 데이터가 포함될 수 있으므로 민감하지 않은 예제를 사용하고, 공유하기 전에
로그를 검토하세요.

## 구성

애플리케이션은 다음과 같이 구성됩니다:

- 기본적으로 `MiniMax-M3.1-Flash` 를 사용합니다. 다른 값을 지정하려면 `MINIMAX_MODEL_ID=MiniMax-M3` 를 설정하세요. 이는
  기타 현재 모델에 해당합니다
- 명시적으로 구성한 기존 또는 사용자 지정 `MINIMAX_MODEL_ID` 값을 유지합니다.
  사용 가능 여부는 엔드포인트에 따라 다릅니다
- 다음에 연결합니다: `OPENAI_BASE_URL` 설정되어 있으면 `https://api.minimaxi.com/v1` 를 사용하고, 설정되지 않았으면 `MINIMAX_REGION=cn_zh`일 때 `https://api.minimax.io/v1` 또는 기본값을 사용합니다
- 다음 위치의 MCP 서비스에 연결합니다: `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- 요청 시간 제한으로 60초를 사용합니다

## 종속성

이 프로젝트에서 사용하는 주요 종속성:
- **LangChain4j**: AI 통합 및 도구 관리용
- **LangChain4j MCP**: Model Context Protocol 지원용
- **LangChain4j OpenAI official**: MiniMax OpenAI 호환 API 통합용
- **Spring Boot**: 애플리케이션 프레임워크 및 의존성 주입용

## 클라우드 인증 정보 없이 테스트하기

로컬 모의 객체를 대상으로 모델 요청 테스트를 실행하려면 `mvn clean verify` 를 실행하세요.
또한 프로덕션 클라이언트 팩토리를 테스트하는 최신 프로토콜 MCP 픽스처 테스트도 실행합니다.
MiniMax 또는 Azure 요청은 전송되지 않습니다. 실제 모델 호출에는 직접 준비한
인증 정보가 필요하며, 오프라인 테스트 모음으로는 검증되지 않습니다.

## 라이선스

자세한 내용은 저장소의 [라이선스](../../../../../../LICENSE) 를 참조하세요.

## 이해도 확인

오프라인 테스트로 공급자 인증 정보가 작동하는지 확인할 수 있나요? 아니요. 실제 호출에는
직접 준비한 인증 정보와 사용 가능한 배포 환경이 필요합니다.

## 요약

클라이언트는 모델을 MCP 서버가 제공하는 계산기 도구에 연결합니다.

## 다음 단계

다음 내용을 계속 진행하세요: [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->