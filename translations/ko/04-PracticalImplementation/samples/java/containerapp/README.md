# 콘텐츠 안전성 계산기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Java 25 LTS 사용 (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 및
LangChain4j 1.24.1. MCP 클라이언트는 명시적으로 다음을 선택합니다 `2026-07-28`, 구형 폴백 없이
.

이 내용은
[실습 구현 강의](../../../README.md)의 고급 선택 분기로, 설정, 다운로드 및 클라우드 프로비저닝 시간을 제외하고 60~120분이 소요됩니다. Java와 HTTP MCP 서버 실행, 환경 변수 사용에
익숙해야 합니다.
오프라인 테스트에는 Azure 리소스가 필요하지 않지만, 웹 실습에는 Microsoft
Foundry 모델 배포, Azure Content Safety 리소스 및 실행 중인
계산기 서버가 필요합니다. 클라우드 서비스를 사용하면 요금이 발생할 수 있습니다.
프롬프트가 검사, 모델, 계산기 도구를 거치는 과정을 추적하고, 어떤 검사가 인증이나 권한 부여를 대체하지 않는지

확인합니다.
LangChain4j는 모델과 MCP 클라이언트를 연결하는 Java 라이브러리입니다. 엔드포인트는 애플리케이션이 서비스에 연결하는 데 사용하는 주소입니다. 모델
배포는 서비스 엔드포인트에서 사용할 수 있도록 제공되는 모델입니다.
시스템 아키텍처
이 프로젝트는 Model Context Protocol

## MCP

을 통해 사용자 프롬프트를 계산기 서비스에 전달하기 전에 콘텐츠 안전성을 검사하는 웹 애플리케이션을 보여 줍니다. (프롬프트 검사, 계산기 호출 및 응답 검사를 보여 주는 시퀀스 다이어그램.).

![다이어그램의 "경고 표시" 단계는 안전하지 않은 응답의 경우 불완전합니다.](../../../../../../translated_images/ko/plant.b079fed84e945b7c.webp)

표시되는 안전성 분석에도 플래그가 지정된 응답 텍스트가 포함됩니다.
작동 방식

### 사용자 입력

1. **사용자가 웹 인터페이스에 계산 프롬프트를 입력합니다**: 콘텐츠 안전성 검사
2. **입력 (프롬프트를 Azure Content Safety API로 분석합니다)**: 안전성 판단
3. **입력 (콘텐츠가 안전한 경우)**:
   - 모든 범주의 심각도가 (2 미만이면 < 계산기로 전달됩니다)콘텐츠가 잠재적으로 유해한 것으로 표시되면 처리가 중단되고 경고가 반환됩니다
   - 계산기 통합
4. **안전한 콘텐츠는 LangChain4j에서 처리되며, LangChain4j는 MCP 계산기 서버와 통신합니다**: 콘텐츠 안전성 검사
5. **출력 (봇의 응답을 Azure Content Safety API로 분석합니다)**: 안전성 판단
6. **출력 (봇 응답이 안전하면 사용자에게 표시됩니다)**:
   - 봇 응답이 잠재적으로 유해한 것으로 표시되면 응답 필드에
   - 경고가 표시되지만, 표시되는 안전성 분석에는 여전히
     플래그가 지정된 응답 텍스트가 포함됩니다
     응답
7. <strong>결과</strong>: 안전한 경우 (두 가지 안전성 분석과 함께 사용자에게 표시됩니다) 계산기 서비스에 Model Context Protocol 사용

## 이 프로젝트는 Model Context Protocol

MCP (을 사용해 LangChain4j에서 계산기 MCP 서비스를 호출하는 방법을 보여 줍니다. 구현에서는 포트 8080에서 실행되는 로컬 MCP 서버를 사용해 계산기 작업을 제공합니다.) Azure Content Safety 설정

### 콘텐츠 안전성 기능을 사용하기 전에 Azure Content Safety 서비스 리소스를 만들어야 합니다.

에 로그인합니다

1. Azure Portal ["리소스 만들기"를 클릭하고 "Content Safety"를 검색합니다](https://portal.azure.com)
2. "Content Safety"를 선택하고 "만들기"를 클릭합니다
3. 리소스에 사용할 고유한 이름을 입력합니다
4. 구독과 리소스 그룹을 선택합니다
5. 또는 새로 만듭니다 (지원되는 지역을 선택합니다)
6. 자세한 내용은 (지역 가용성 [을 확인하세요](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) 적절한 가격 책정 계층을 선택합니다)
7. 리소스를 배포하려면 "만들기"를 클릭합니다
8. 배포가 완료되면 "리소스로 이동"을 클릭합니다
9. 왼쪽 창의 "리소스 관리"에서 "키 및 엔드포인트"를 선택합니다
10. 다음 단계에서 사용할 키 중 하나와 엔드포인트 URL을 복사합니다
11. 환경 변수 구성

### 앱을 시작할 터미널에서 Microsoft Foundry 모델 엔드포인트, API 키 및 기존

배포 이름을 설정합니다. 다음은 PowerShell 예시입니다. 로컬에서 자리 표시자를 바꾸고 키를 커밋하지 마세요.
POSIX 셸에서는 다음을 사용합니다
대신:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

콘텐츠 안전성 기능을 사용하려면 다음을 설정합니다. `export` 애플리케이션에 유효한 자격 증명이 필요합니다. Content Safety 설정이 누락되면

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

인증되지 않는 자리 표시자 값이 사용되며, 모델 엔드포인트가 누락되면 시작도 불가능합니다. 프롬프트에 비밀 정보를 붙여 넣거나
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

비밀 정보가 포함된 터미널 출력을 공유하지 마세요.
계산기 MCP 서버 시작
별도의 터미널에서
Java 계산기 서버 지침

### 에 따라 서버를 빌드하고 localhost:8080에서 실행합니다. 앱을 사용하는 동안 서버를 계속 실행해 두세요. 클라이언트는

Streamable
[HTTP를 통해 연결합니다.](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
프로젝트 설명
이 프로젝트는 Model Context Protocol `http://127.0.0.1:8080/mcp` MCP
과 LangChain4j를 통합해 계산기 서비스를 호출하는 방법을 보여 줍니다. 주요 기능은 다음과 같습니다.

## MCP를 사용해 기본적인 수학 연산을 수행하는 계산기 서비스에 연결

사용자 프롬프트와 봇 응답 모두에 대한 이중 계층 콘텐츠 안전성 검사 (LangChain4j를 통해 배포된 Microsoft Foundry 모델과 통합) MCP에 Streamable HTTP 전송 사용

- LangChain4j
- Java 25 LTS, Spring Boot 4.1.2 및 LangChain4j 1.24.1로 빌드
- 빌드 및 테스트
- 다음 디렉터리에서 실행합니다 (및 Maven의 `StreamableHttpMcpTransport`)
- 을 예상합니다. Maven 또는 Java를 찾을 수 없으면 설치된

## 버전과 터미널을 확인하세요

```powershell
mvn clean verify
```

종속성 다운로드에 실패하면 오류를 진단한 후 레지스트리 연결을 확인하고 다시 시도하세요. `04-PracticalImplementation/samples/java/containerapp` 오프라인 테스트는 로컬 테스트 서버를 시작하고, MCP 클라이언트가 필수 버전과 HTTP 헤더를 사용해 도구를 검색하고 나열하며 호출할 수 있는지 확인합니다.
다른 테스트에서는 모델과 Content Safety 서비스를 테스트 대역으로 대체하므로 Azure 없이 입력 및 출력 검사를 확인할 수 있습니다. 계산기 `BUILD SUCCESS`도구 목록은 고정되어 있으며 클라이언트는 도구 목록 변경을 구독하지 않습니다.
Microsoft Entra ID는 Microsoft의 ID 및 액세스 관리 서비스입니다. `PATH`실제 Content Safety 및 Microsoft Foundry 모델 호출, Entra ID, Azure
배포에는 각각 별도의 자격 증명이 필요하며 별도로 확인해야 합니다.

웹 애플리케이션은 기본적으로 다음 주소에 바인딩됩니다
앱을 컴퓨터 외부에 노출하기 전에 인증 및
HTTP 보호 기능을 검토하세요.
Content Safety 통합
이 프로젝트는 사용자 입력과 시스템 응답을 모두 검사합니다.

입력 검사
처리하기 전에 모든 사용자 프롬프트를 증오 발언, 폭력, 자해, 성적 콘텐츠 등의 유해 콘텐츠 범주에 대해 분석합니다.
출력 검사
시스템은 생성된 응답을 `127.0.0.1` 동일한 콘텐츠 안전성 필터를 통해 확인합니다. 분석에는 확인한 텍스트가 표시되며, 플래그가 지정된 응답도 포함됩니다.
검사를 통해 위험을 줄일 수 있지만 모든 유해 콘텐츠가 감지된다고 보장할 수는 없습니다. 사용 사례에 맞게 서비스의 범주와 임계값을 검토하세요.

## 웹 클라이언트

이 애플리케이션에는 사용자가 Content Safety Calculator 시스템과 상호 작용할 수 있는 사용하기 쉬운 웹 인터페이스가 포함되어 있습니다.

1. **웹 인터페이스 기능**: 계산 프롬프트를 입력하는 간단하고 직관적인 양식

2. **이중 계층 콘텐츠 안전성 검사**: 입력 및 출력
   프롬프트와 응답의 안전성에 대한 실시간 피드백
   쉽게 이해할 수 있도록 색상으로 구분된 안전성 표시기

다양한 기기에서 작동하는 깔끔하고 반응형인 디자인
사용자를 안내하는 안전한 프롬프트 예시

## 웹 클라이언트 사용

애플리케이션을 시작합니다.

### 브라우저를 열고 다음 주소로 이동합니다

- 제공된 텍스트 영역에 계산 프롬프트를 입력합니다
- 예: "24.5와 17.3의 합을 계산해 주세요" (요청을 처리하려면 "제출"을 클릭합니다)
- 다음 항목이 포함된 결과를 확인합니다.
- 프롬프트의 콘텐츠 안전성 분석
- 계산 결과
- 프롬프트가 안전한 경우

### 봇 응답의 콘텐츠 안전성 분석

1. 입력 또는 출력이 플래그 지정된 경우 표시되는 안전성 경고
   ```sh
   mvn spring-boot:run
   ```

2. 위 예시에서 정상적으로 응답하면 결과가 다음과 같이 표시되어야 합니다 `http://localhost:8087`

3. 두 가지 안전성 분석도 표시됩니다. 모델의 표현은 달라질 수 있습니다. 시작에 실패하면 환경 변수를 확인하고 계산기가 (포트 8080에서 수신 대기 중인지 확인하세요. 검사 또는 모델 호출에 실패하면 관련 엔드포인트, 배포, 자격 증명 및 서비스 액세스를 확인하세요. 오류를 공유할 때 자격 증명을 공개하지 마세요. 각 터미널에서 Ctrl+C를 눌러 두 로컬 프로세스를 모두 중지합니다.)

4. 실습 전용으로 만든 클라우드 리소스는 완료 후 삭제하세요.

5. 확인 및 계속
   - 확인
   - 입력 검사를 통과하면 생성된 응답도 안전하다는 뜻인가요 (또는 사용자가 도구를 호출할 권한이 있다는 뜻인가요? 아닙니다. 앱은 응답도 별도로 검사하며, 검사를 통과했다고 해서 권한이 부여되거나 안전성이 보장되는 것은 아닙니다.)
   - 앱은 프롬프트를 검사하고, 허용된 입력에 대해 모델과 계산기를 호출한 다음
   - 응답을 검사합니다. 이 예제는 로컬 시연용이며 프로덕션 보안 경계가 아닙니다.

로 돌아가기: `41.8`
강의 실습
또는 다음으로 계속하기:
모범 사례
x
x
x

## x

**x:** x
x
x
x

x
x
x
x [x](../../../README.md#exercise) x
[x](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->