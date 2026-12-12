# 콘텐츠 안전성 계산기

이 강의는 다음 사양을 대상으로 합니다: [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS를 사용하세요 (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 및
LangChain4j 1.24.1. MCP 클라이언트는 명시적으로 `2026-07-28`를 사용하며
레거시 대체 방식은 사용하지 않습니다.

이 내용은
[실습 구현 강의](../../../README.md)의 고급 선택 분기로, 예상 소요 시간은 60~120
분입니다(설정, 다운로드 및 클라우드 프로비저닝 시간 제외). Java, HTTP MCP 서버 실행 및 환경 변수를
다룰 수 있어야 합니다.
오프라인 테스트에는 Azure 리소스가 필요하지 않습니다. 웹 실습에는 Microsoft
Foundry 모델 배포, Azure Content Safety 리소스 및 실행 중인
계산기 서버가 필요합니다. 클라우드 서비스 사용 시 요금이 발생할 수 있습니다.

프롬프트가 필터링, 모델 및 계산기 도구를 거치는 과정을 추적하고,
어떤 검사가 인증이나 권한 부여를 대신하지 못하는지 확인합니다.
LangChain4j는 모델을 MCP 클라이언트에 연결하는 Java 라이브러리입니다.
엔드포인트는 애플리케이션이 서비스에 연결할 때 사용하는 주소입니다. 모델
배포는 서비스 엔드포인트에서 사용할 수 있도록 제공되는 모델입니다.

## 시스템 아키텍처

이 프로젝트는 Model Context Protocol (MCP).

![프롬프트 필터링, 계산기 호출 및 응답 필터링을 보여 주는 시퀀스 다이어그램.](../../../../../../translated_images/ko/plant.b079fed84e945b7c.webp)

다이어그램의 "경고 표시" 단계는 안전하지 않은 응답을 처리하는 방식이 완전하지 않습니다:
표시되는 안전성 분석에는 플래그가 지정된 응답 텍스트도 포함됩니다.

### 작동 방식

1. **사용자 입력**: 사용자가 웹 인터페이스에 계산 프롬프트를 입력합니다
2. **콘텐츠 안전성 필터링 (입력)**: 프롬프트를 Azure Content Safety API로 분석합니다
3. **안전성 판단 (입력)**:
   - 콘텐츠가 안전하고 (심각도 수준이 < 모든 범주에서 2 미만이면), 계산기로 전달됩니다
   - 콘텐츠가 유해할 가능성이 있는 것으로 표시되면 처리를 중단하고 경고를 반환합니다
4. **계산기 통합**: 안전한 콘텐츠는 LangChain4j에서 처리되며, LangChain4j는 MCP 계산기 서버와 통신합니다
5. **콘텐츠 안전성 필터링 (출력)**: 봇의 응답을 Azure Content Safety API로 분석합니다
6. **안전성 판단 (출력)**:
   - 봇 응답이 안전하면 사용자에게 표시합니다
   - 봇 응답이 유해할 가능성이 있는 것으로 표시되면 응답 필드에
     경고가 표시되지만, 표시되는 안전성 분석에는 여전히
     플래그가 지정된 응답 텍스트가 포함됩니다
7. <strong>응답</strong>: 결과 (안전한 경우) 두 안전성 분석과 함께 사용자에게 표시됩니다

## Model Context Protocol로 계산기 서비스 사용하기

이 프로젝트는 Model Context Protocol (MCP) 을 사용하여 LangChain4j에서 계산기 MCP 서비스를 호출하는 방법을 보여 줍니다. 구현에서는 포트 8080에서 실행되는 로컬 MCP 서버를 통해 계산기 작업을 제공합니다.

### Azure Content Safety 설정

콘텐츠 안전성 기능을 사용하기 전에 Azure Content Safety 서비스 리소스를 만들어야 합니다:

1. 다음에 로그인합니다: [Azure Portal](https://portal.azure.com)
2. "리소스 만들기"를 클릭하고 "Content Safety"를 검색합니다
3. "Content Safety"를 선택하고 "만들기"를 클릭합니다
4. 리소스의 고유한 이름을 입력합니다
5. 구독 및 리소스 그룹을 선택합니다 (또는 새로 만듭니다)
6. 지원되는 지역을 선택합니다 (자세한 내용은 [지역 가용성](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) 을 확인하세요)
7. 적절한 가격 책정 계층을 선택합니다
8. 리소스를 배포하려면 "만들기"를 클릭합니다
9. 배포가 완료되면 "리소스로 이동"을 클릭합니다
10. 왼쪽 창의 "리소스 관리"에서 "키 및 엔드포인트"를 선택합니다
11. 다음 단계에서 사용할 키 중 하나와 엔드포인트 URL을 복사합니다

### 환경 변수 구성

앱을 시작할 터미널에서 Microsoft Foundry 모델 엔드포인트와 API 키, 기존
배포 이름을 설정합니다. 다음 예시는 PowerShell용입니다. 자리 표시자를 로컬에서 바꾸고 키를 커밋하지 마세요:
POSIX 셸에서는 다음을 사용합니다:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

대신 `export` 을 사용합니다:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

콘텐츠 안전성 기능을 사용하려면 다음을 설정합니다:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

애플리케이션에는 유효한 자격 증명이 필요합니다. Content Safety 설정이 누락되면
인증에 사용할 수 없는 자리 표시자 값이 사용됩니다. 모델 엔드포인트가 누락된 경우에도
시작할 수 없습니다. 프롬프트에 비밀 정보를 붙여 넣거나 비밀 정보가 포함된 터미널 출력을
공유하지 마세요.

### 계산기 MCP 서버 시작

별도의 터미널에서 다음 지침을 따릅니다:
[Java 계산기 서버 지침](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
서버를 빌드하고 localhost:8080에서 실행합니다. 앱을 사용하는 동안 서버를 계속 실행해 두세요.
클라이언트는 다음 주소에 연결합니다: `http://127.0.0.1:8080/mcp` Streamable
HTTP를 통해.

## 프로젝트 설명

이 프로젝트는 Model Context Protocol (MCP) 과 LangChain4j를 통합하여 계산기 서비스를 호출하는 방법을 보여 줍니다. 주요 기능은 다음과 같습니다:

- 기본 산술 연산을 위해 MCP를 사용하여 계산기 서비스에 연결
- 사용자 프롬프트와 봇 응답 모두에 대해 2단계 콘텐츠 안전성 검사 수행
- LangChain4j를 통해 배포된 Microsoft Foundry 모델과 통합
- MCP에 Streamable HTTP 전송 사용 (LangChain4j `StreamableHttpMcpTransport`)
- Java 25 LTS, Spring Boot 4.1.2 및 LangChain4j 1.24.1로 구축

## 빌드 및 테스트

```powershell
mvn clean verify
```

다음 위치에서 실행합니다: `04-PracticalImplementation/samples/java/containerapp` 그리고
Maven에서 다음이 출력되는지 확인합니다: `BUILD SUCCESS`. Maven 또는 Java를 찾을 수 없는 경우 설치된
버전과 터미널 `PATH`을 확인합니다. 종속성 다운로드에 실패하면
레지스트리 연결을 확인하고 오류 원인을 진단한 후 다시 시도하세요.

오프라인 테스트는 로컬 테스트 서버를 시작하고 MCP 클라이언트가 필수 버전과 HTTP 헤더를 사용하여
도구를 검색하고, 나열하고, 호출할 수 있는지 확인합니다.
다른 테스트에서는 모델 및 Content Safety 서비스를 테스트 대역으로 대체하여
Azure 없이 입력과 출력의 필터링을 확인합니다. 계산기
도구 목록은 고정되어 있으며 클라이언트는 도구 목록 변경 사항을 구독하지 않습니다.

Microsoft Entra ID는 Microsoft의 ID 및 액세스 관리 서비스입니다.
실제 Content Safety 사용, Microsoft Foundry 모델 호출, Entra ID 및 Azure
배포에는 별도의 자격 증명이 필요하며 각각 별도로 확인해야 합니다.
웹 애플리케이션은 기본적으로 다음에 바인딩됩니다: `127.0.0.1` 외부에 공개하기 전에 인증 및
HTTP 보호 기능을 검토하세요.

## Content Safety 통합

프로젝트는 사용자 입력과 시스템 응답을 모두 필터링합니다:

1. **입력 필터링**: 처리 전에 모든 사용자 프롬프트를 혐오 발언, 폭력, 자해 및 성적 콘텐츠와 같은 유해 콘텐츠 범주에 대해 분석합니다.

2. **출력 필터링**: 시스템은 생성된 응답을 다음을 통해 검사합니다:
   동일한 콘텐츠 안전성 필터를 사용합니다. 분석에는 검사한 텍스트가 표시되며,
   플래그가 지정된 응답도 포함됩니다.

필터링은 위험을 줄이지만 모든 유해 콘텐츠가 감지된다는 보장은 없습니다.
사용 사례에 맞게 서비스의 범주와 임계값을 검토하세요.

## 웹 클라이언트

애플리케이션에는 사용자가 Content Safety Calculator 시스템과 상호 작용할 수 있는 사용하기 쉬운 웹 인터페이스가 포함되어 있습니다:

### 웹 인터페이스 기능

- 계산 프롬프트를 입력할 수 있는 간단하고 직관적인 양식
- 2단계 콘텐츠 안전성 검증 (입력 및 출력)
- 프롬프트와 응답의 안전성에 대한 실시간 피드백
- 쉽게 이해할 수 있도록 색상으로 구분된 안전성 표시기
- 다양한 기기에서 작동하는 깔끔하고 반응형인 디자인
- 사용자 안내를 위한 안전한 프롬프트 예시

### 웹 클라이언트 사용

1. 애플리케이션을 시작합니다:
   ```sh
   mvn spring-boot:run
   ```

2. 브라우저를 열고 다음 주소로 이동합니다: `http://localhost:8087`

3. 제공된 텍스트 영역에 계산 프롬프트를 입력합니다 (예: "24.5와 17.3의 합을 계산해 주세요")

4. 요청을 처리하려면 "제출"을 클릭합니다

5. 다음 항목이 포함된 결과를 확인합니다:
   - 프롬프트의 콘텐츠 안전성 분석
   - 계산 결과 (프롬프트가 안전한 경우)
   - 봇 응답의 콘텐츠 안전성 분석
   - 입력이나 출력이 플래그 지정된 경우 표시되는 안전성 경고

위 예시에서 성공적으로 응답하면 다음 결과가 표시되어야 합니다: `41.8`
그리고 두 안전성 분석이 표시됩니다. 모델의 표현은 달라질 수 있습니다. 시작에 실패하면
환경 변수를 확인하고 계산기 서버가 포트 8080에서 수신 대기 중인지 확인하세요.
필터링이나 모델 호출에 실패하면 관련 엔드포인트, 배포, 자격 증명 및 서비스 액세스를 확인하세요.
오류를 공유할 때 자격 증명을 공개하지 마세요.
각 터미널에서 Ctrl+C를 눌러 두 로컬 프로세스를 모두 중지합니다.
이 실습만을 위해 만든 클라우드 리소스는 완료 후 삭제하세요.

## 확인 및 계속

**확인:** 입력 필터링을 통과하면 생성된 응답이 안전하다는 뜻인가요?
또는 사용자가 도구를 호출할 권한이 있다는 뜻인가요? 그렇지 않습니다. 앱은 응답도
별도로 필터링하며, 필터링은 권한을 부여하거나 안전성을 보장하지 않습니다.
합니다.

앱은 프롬프트를 필터링하고 허용된 입력에 대해 모델과 계산기를 호출한 다음
응답을 필터링합니다. 이 샘플은 로컬 데모이며
프로덕션 보안 경계가 아닙니다.
다음으로 돌아가기: [강의 실습](../../../README.md#exercise) 또는 계속하기:
[모범 사례](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->