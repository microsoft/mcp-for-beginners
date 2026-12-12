# AGENTS.md

## 프로젝트 개요

**MCP for Beginners** 은 Model Context Protocol을 학습하기 위한 오픈 소스 교육 과정입니다 (MCP) 는 AI 모델과 클라이언트 애플리케이션 간 상호작용을 위한 표준화된 프레임워크입니다. 이 저장소는 여러 프로그래밍 언어로 작성된 실습 코드 예제와 함께 종합적인 학습 자료를 제공합니다.

### 주요 기술

- **프로그래밍 언어**: C#, Java, JavaScript, TypeScript, Python, Rust
- **프레임워크 및 SDK**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`, 이전 명칭 FastMCP) 용 Python
  - LangChain4j (Java)
- <strong>데이터베이스</strong>: pgvector 확장 기능이 포함된 PostgreSQL
- **클라우드 플랫폼**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **빌드 도구**: npm, Maven, pip, Cargo
- <strong>문서</strong>: 다국어 자동 번역이 적용된 Markdown (48개 이상의 언어)

### 아키텍처

- **13개 커리큘럼 모듈 (00-12)**: 기초부터 고급 주제까지 순차적으로 학습하는 경로
- **실습 랩**: 여러 언어로 된 완전한 솔루션 코드가 포함된 실습
- **샘플 프로젝트**: 작동하는 MCP 서버 및 클라이언트 구현
- **번역 시스템**: 다국어 지원을 위한 자동화된 GitHub Actions 워크플로
- **이미지 에셋**: 번역된 버전이 포함된 중앙 집중식 이미지 디렉터리

## 현재 MCP 버전

확인 날짜 **2026-12-04 (UTC)** 아래 공식 출처를 기준으로 합니다. 이는
마이그레이션 목표이며, 모든 샘플이 이미 마이그레이션되었다는 의미는 아닙니다.
사양 랜딩 페이지와 공개된 전체 릴리스 기록 모두
다음을 최신 안정 버전으로 표시합니다 **2026-07-28** 를 대상으로 삼지 마세요
초안 또는 릴리스 후보 버전.

| 구성 요소 | 목표 버전 | 프로토콜 지원 또는 런타임 정책 | 공식 출처 |
|---|---|---|---|
| MCP 사양 | `2026-07-28` | 현재 안정 버전 | [사양](https://modelcontextprotocol.io/specification/2026-07-28), [릴리스](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | 현재 `MCPServer` API를 사용하고 목표 프로토콜을 확인하세요 | [릴리스](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | 모듈식 클라이언트, 서버 및 코어 패키지를 사용하세요. 새 샘플에는 레거시 어댑터를 사용하지 마세요 | [릴리스](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node 어댑터 | `2.1.2` | 어댑터 릴리스는 자체 버전 체계를 사용합니다 | [SDK 패키지 버전](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | 패키지 버전만이 아니라 최신 검색 기능과 요청별 협상을 확인하세요. 2.4.1은 주석이 포함된 콘텐츠 직렬화, 사용자 정의 속성에 null 쓰기, 샘플링에서의 이중 base64 문제를 수정합니다. Tasks 확장은 별도의 (2026-12-04) 2.4.1 패키지입니다 `ModelContextProtocol.Extensions.Tasks` 정확한 버전의 종속성 (릴리스) | [Java SDK](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| 사용 | `2.2.0` | ; 레거시 API는 목표가 아닙니다 `io.modelcontextprotocol.modern`릴리스 | [Spring AI](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| 선택 | `2.1.0` | 을 명시적으로 지정하세요. 레거시 기본값만으로는 적합성이 입증되지 않습니다 `MODERN` 릴리스 | [Rust SDK](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| API를 마이그레이션한 후 목표 프로토콜 동작을 확인하세요 (`rmcp`) | `3.12.1` | 릴리스 | [Go SDK(대체 구현에 Go가 필요한 경우)](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| 목표 버전을 지원합니다. 강의별로 명확한 이유가 없다면 다른 언어를 추가하지 마세요 | `1.9.0` | 릴리스 | [MCP Inspector](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| 이 안정 릴리스를 사용하세요. 오래된 패키지 미러의 기본값은 사용하지 마세요 | `2.18.0` | 릴리스 | [업스트림 적합성 테스트 모음](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| 커밋 | `0.2.0-alpha.12` (고정 버전은 `c37eec888e1c6ff140af79987a40008548b7cc5f`) | 에 지정되어 있으며, 예상된 실패는 [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)에 기준선으로 기록되어 있습니다. 사전 릴리스 고정 버전입니다. npm의 [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)태그는 `latest` 보다 오래되었고 해당 버전에 대한 요구 사항 세트가 없습니다. 이를 지원하는 안정 릴리스가 나오면 다시 고정하세요 (`0.1.16`) 적합성 저장소 `2026-07-28` Node.js `2026-07-28` | [확인된 최신 LTS 릴리스입니다. 샘플 안내와 CI에서 동일한 목표 버전을 사용하세요](https://github.com/modelcontextprotocol/conformance) |
| 릴리스 색인 | `26.14.0` | .NET SDK | [런타임](https://nodejs.org/dist/index.json) |
| 현재 활성화된 LTS 채널입니다. 다음을 대상으로 하세요 / 릴리스 메타데이터 | `10.0.404` / `10.0.15` | Java `net10.0` | [Temurin](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| 최신 LTS Java 계열은 25입니다 | `25.0.5.1+2` (LTS 계열) | 릴리스 | [Python](https://api.adoptium.net/v3/info/available_releases), [재현 가능한 샘플 검증을 위해 선택한 지원 대상 CPython 릴리스입니다. 3.13이 최신 마이너 릴리스라는 의미는 아닙니다](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Windows 릴리스 | `3.13.17` | 릴리스 | [Rust](https://www.python.org/downloads/windows/), [확인된 현재 안정 컴파일러](https://www.python.org/downloads/release/python-31317/) |
| 안정 채널 매니페스트 | `1.100.1` | 각 최신 강의와 샘플 README에는 다음을 명시해야 합니다: | [이 강의는 다음을 대상으로 합니다](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

MCP 사양 2026-07-28

> 다음을 사용하세요 [버전 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28).

를 마이그레이션 체크리스트로 삼으세요. SDK 업그레이드만으로는 충분하지 않습니다. 다음 항목을 테스트하세요 [, 요청 메타데이터,](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
, 버전 오류 및 샘플에서 제공하는 각
`server/discover`기능. 샘플을 업그레이드하거나 교체하고, 레거시 프로토콜 동작을 현재 동작으로 제시하지 마세요. 불가피한 차단 요인은 명확히 표시하고 실행하지 않은 검사는 `resultType`미확인
으로 표시하며 그 이유를 기재하세요.
MCP Inspector에서 호출이 성공하는 것, 패키지 복원이 성공하는 것, 업스트림 적합성 시나리오가 통과하는 것은 서로 다른 세 가지 질문에 답합니다. 즉, "이 피어가 이 호출에 응답하는가?", "이 패키지들이 해석되는가?", "이 구현이 이 시나리오의 검사 기준을 충족하는가?"입니다. 하나를 다른 것의 근거로 제시하지 마세요.
감사 기록 **이전 날짜의 감사 및 격차 분석 기록은 추적 가능성을 위해** 보존합니다. 최신 감사 또는 이 표의 내용이 이전 기록과 다르면, 날짜가 더 최근인 자료가 이전 자료보다 우선합니다. 이전 감사 기록을 인용하는 페이지를 업데이트할 때는 이전 기록을 삭제하지 말고 그 사실을 명시하세요.

설정 명령
이 저장소는 문서 중심 저장소입니다. 대부분의 설정은 개별 샘플 프로젝트와 실습 랩에서 수행합니다.
저장소 설정
샘플 프로젝트 작업
샘플 프로젝트 위치:

**언어별 예제:** 첫 번째 서버 구현
클라이언트 구현
종합적인 데이터베이스 통합 실습
각 샘플 프로젝트에는 자체 설정 안내가 포함되어 있습니다:

## TypeScript

JavaScript 프로젝트

### Python 프로젝트

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Java 프로젝트

개발 워크플로
- `03-GettingStarted/samples/` MCP 7-28 준비 상태
- `03-GettingStarted/01-first-server/solution/` 저장소 준비 상태 체크리스트
- `03-GettingStarted/02-client/solution/` 새 기여자를 위한 명확성
- `11-MCPServerHandsOnLabs/` 이 파일은 저장소의 목적,

구조, 기여 규칙 및 샘플 설정 경로를 정의합니다.

#### 정확한 플래그를 포함한 빌드/테스트
```bash
cd <project-directory>
npm install
npm start
```

#### 린트 명령
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### 저장소 문서 린트:
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## 저장소 문서 링크 패턴 감사:

### TypeScript 샘플 검증:

#### Python 샘플 검증:

- [x] **Java 샘플 검증:**: MCP 도구가 될 수 있는 현실적인 워크플로 하나
  입력
- [x] **출력이 명확하게 정의되어 있습니다/아래 사양 참조/권한과 실패 모드가 문서화되어 있습니다**:
  - 아래 사양 참조
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - CI 테스트 가능성이 명확합니다
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - 결정적 명령, 명시적
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - 종료 코드 및 기계 판독 가능한 출력
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - 후보 MCP 도구 워크플로:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] <strong>목표</strong>:
  `validate_curriculum_change`
- [x] **커리큘럼 문서 변경 사항과 대표 샘플 코드의/상태를 병합 전에 검증합니다.** (입력).
- [x] <strong>필수</strong> (- PR에서 변경된 상대 경로.).
- [x] <strong>기본값</strong> (기본값
  전체 항목이 기본값).

#### 출력 `validate_curriculum_change`

##### 권한

작업 공간 파일을 읽고 도구가 생성한 아티팩트를 쓰기
예: 린트

##### 보고서, 테스트 로그

- `changed_paths: string[]` (만 해당하며, 다음에는 쓰지 않음) 또는
- `run_docs_lint: boolean` (로컬 셸 명령을 실행합니다. `true`)
- `run_links_audit: boolean` (패키지 복원을 위한 네트워크 액세스는 선택 사항 `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (종속성 확인 `false`)

##### 푸시, 병합 또는 수정 권한은 없음

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### 또는

- 실패 모드 (비어 있음.
  : 입력 경로가 저장소 루트 밖으로 벗어남.) : Markdown 린트가 0이 아닌 종료 코드를 반환함. `translations/` : 링크 감사 명령이 0이 아닌 종료 코드를 반환함.
  `translated_images/`.
- : 샘플 테스트
- 빌드가 0이 아닌 종료 코드를 반환함. (`npm ci`,
  `python -m pip install`, `mvn` : 명령이 설정된 시간 초과를 초과함.).
- 권장 CI 계약 `translations/` 검증을 자동화하려면 다음 작업을 수행하는 CI 작업을 설정하세요:
  `translated_images/`.

##### PR에서 다음 항목이 변경되면 실행합니다

- `E_NO_INPUT_PATHS`: `changed_paths` , 샘플 코드 또는 이 파일.
- `E_INVALID_PATH`위에 나열된 정확한 명령을 실행합니다.
- `E_LINT_FAILED`로그를 아티팩트로 보존합니다.
- `E_LINK_AUDIT_FAILED`종료 코드가 0이 아니면 작업을 실패 처리합니다.
- `E_SAMPLE_TEST_FAILED`이 저장소에서 MCP 서버를 배포하는 경우/최종 MCP를 확인하세요
- `E_TIMEOUT`변경 로그:

##### 선택한 SDK 릴리스가 MCP를 지원하는지 확인하세요

세션 및 핸드셰이크 가정을 제거하고 각 요청을

- 독립적으로 처리하세요: `*.md`원시 HTTP 요청에는 다음 헤더를 전송하세요
- 및
- :
- 리소스가 없으면 Invalid Params를 반환하세요

#### 더 이상 사용되지 않는 Roots, Sampling, Logging 및 Dynamic Client를 마이그레이션하세요

- [ ] 등록: `2026-07-28` 이전의 실험적 코어 API 대신 Tasks 확장을 사용하세요:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] OAuth 및 OpenID Connect 보안 강화를 위해 권한 부여를 검토하세요: `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] 문서 구조
  모듈 00-12
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] 순서대로 구성된 핵심 커리큘럼 콘텐츠 `Mcp-Method` 모듈 12는 `Mcp-Name` 번역본입니다
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] 언어별 버전 (`-32602`) 자동 생성되며 직접 편집하지 마세요
- [ ] 현지화된 이미지 버전
  자동 생성됨
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] 이미지
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] 원본 이미지 및 다이어그램
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### 문서 변경

- **루트 모듈 디렉터리의 영어 Markdown 파일만 편집하세요**: 필요한 경우 (디렉터리의 이미지를 업데이트하세요 `12-tooling`)
- **co-op-translator GitHub Action이 번역을 자동으로 생성합니다/**: main 브랜치에 푸시하면 번역이 다시 생성됩니다 (번역 작업)
- **translated_images/**: 자동 번역 (GitHub Actions 워크플로가 모든 번역을 처리합니다)
- **직접 편집하지 마세요/**: 디렉터리의 파일

### 번역 메타데이터는 각 번역 파일에 포함되어 있습니다

1. 지원 언어: 아랍어, 중국어, 프랑스어, 독일어, 힌디어, 일본어, 한국어, 포르투갈어, 러시아어, 스페인어 등을 포함한 48개 이상의 언어 (00-12)
2. 테스트 지침 `images/` 문서 검증
3. 이 저장소는 주로 문서 저장소이므로 테스트는 다음에 중점을 둡니다:
4. 링크 패턴 감사

### 검토를 위해 Markdown 링크를 나열합니다

- **코드 샘플 검증**: 코드 예제가 컴파일되는지 테스트합니다
- <strong>실행</strong> Markdown 린트 `translations/` 서식의 일관성을 확인합니다
- 샘플 프로젝트 테스트
- 각 언어별 샘플에는 자체 테스트 방식이 포함되어 있습니다:

## 테스트 지침

### 문서 검증

이 저장소는 주로 문서 저장소이므로 테스트는 다음에 중점을 둡니다:

1. **링크 패턴 감사**: 검토를 위해 Markdown 링크를 나열합니다

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **코드 샘플 검증**: 코드 예제가 컴파일되는지 테스트합니다/실행

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown 린트**: 서식의 일관성을 확인합니다

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### 샘플 프로젝트 테스트

각 언어별 샘플에는 자체 테스트 방식이 포함되어 있습니다:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## 코드 스타일 가이드

### 문서 작성 스타일

- 초보자도 이해하기 쉬운 명확한 언어를 사용하세요
- 해당하는 경우 여러 언어로 코드 예제를 포함하세요
- 마크다운 모범 사례를 따르세요:
  - ATX 스타일의 헤더를 사용하세요 (`#` 구문)
  - 언어 식별자를 포함한 펜스 코드 블록을 사용하세요
  - 이미지에 설명이 포함된 대체 텍스트를 추가하세요
  - 줄 길이를 적절하게 유지하세요 (엄격한 제한은 없지만, 적절한 수준을 유지하세요)

### 코드 샘플 스타일

#### TypeScript/JavaScript
- ES 모듈을 사용하세요 (`import`/`export`)
- TypeScript 엄격 모드 규칙을 따르세요
- 타입 주석을 포함하세요
- ES2022를 대상으로 하세요

#### Python
- PEP 8 스타일 가이드를 따르세요
- 적절한 경우 타입 힌트를 사용하세요
- 함수와 클래스에 독스트링을 포함하세요
- 최신 Python 기능을 사용하세요 (SDK에서 지원하는 최소 버전인 3.10 이상 `mcp` SDK)

#### Java
- Spring Boot 규칙을 따르세요
- Java 21 기능을 사용하세요
- 표준 Maven 프로젝트 구조를 따르세요
- Javadoc 주석을 포함하세요

### 파일 구성

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## 빌드 및 배포

### 문서 배포

저장소는 문서 호스팅에 GitHub Pages 또는 유사한 서비스를 사용합니다 (해당하는 경우). main 브랜치에 변경 사항을 적용하면 다음 작업이 시작됩니다:

1. 번역 워크플로 (`.github/workflows/co-op-translator.yml`)
2. 모든 영어 마크다운 파일 자동 번역
3. 필요에 따라 이미지 현지화

### 빌드 프로세스 불필요

이 저장소에는 주로 마크다운 문서가 포함되어 있습니다. 핵심 커리큘럼 콘텐츠에는 컴파일이나 빌드 단계가 필요하지 않습니다.

### 샘플 프로젝트 배포

개별 샘플 프로젝트에는 배포 지침이 포함될 수 있습니다:
- 다음을 참조하세요 `03-GettingStarted/09-deployment/` MCP 서버 배포 지침은 다음을 참조하세요
- 의 Azure Container Apps 배포 예시 `11-MCPServerHandsOnLabs/`

## 기여 지침

### 풀 리퀘스트 절차

1. **포크 및 복제**: 저장소를 포크하고 포크한 저장소를 로컬에 복제하세요
2. **브랜치 만들기**: 설명적인 브랜치 이름을 사용하세요 (예: `fix/typo-module-3`, `add/python-example`)
3. **변경 사항 적용**: 영어 마크다운 파일만 편집하세요 (번역본은 편집하지 마세요)
4. **로컬에서 테스트**: 마크다운이 올바르게 렌더링되는지 확인하세요
5. **PR 제출**: 명확한 PR 제목과 설명을 작성하세요
6. **CLA**: 요청을 받으면 Microsoft 기여자 사용권 계약에 서명하세요

### PR 제목 형식

명확하고 설명적인 제목을 사용하세요:
- `[Module XX] Brief description` 모듈별 변경 사항의 경우
- `[Samples] Description` 샘플 코드 변경 사항의 경우
- `[Docs] Description` 일반 문서 업데이트의 경우

### 기여할 내용

- 문서 또는 코드 샘플의 버그 수정
- 추가 언어로 된 새 코드 예제
- 기존 콘텐츠의 명확성 및 개선 사항
- 새 사례 연구 또는 실제 예제
- 불명확하거나 잘못된 콘텐츠에 대한 이슈 보고

### 하지 말아야 할 일

- 다음 위치에 있는 파일을 직접 편집하지 마세요 `translations/` 디렉터리
- 다음을 편집하지 마세요 `translated_images/` 디렉터리
- 논의 없이 큰 바이너리 파일을 추가하지 마세요
- 조율 없이 번역 워크플로 파일을 변경하지 마세요

## 추가 참고 사항

### 저장소 유지 관리

- **변경 로그**: 모든 주요 변경 사항은 다음에 기록됩니다 `changelog.md`
- **학습 가이드**: 다음을 사용하세요 `study_guide.md` 커리큘럼 탐색 개요
- **이슈 템플릿**: 버그 보고 및 기능 요청에는 GitHub 이슈 템플릿을 사용하세요
- **행동 강령**: 모든 기여자는 Microsoft 오픈 소스 행동 강령을 준수해야 합니다

### 학습 경로

최적의 학습을 위해 모듈을 순서대로 진행하세요 (00-12) 최적의 학습을 위해:
1. **00-02**: 기본 사항 (소개, 핵심 개념, 보안)
2. **03**: 실습 구현을 시작하기
3. **04-05**: 실용적인 구현 및 고급 주제
4. **06-10**: 커뮤니티, 모범 사례 및 실제 적용
5. **11**: 포괄적인 데이터베이스 통합 실습 (순차적으로 진행하는 실습 13개)
6. **12**: MCP 개발 도구

### 지원 리소스

- <strong>문서</strong>: https://modelcontextprotocol.io/
- <strong>사양</strong>: https://modelcontextprotocol.io/specification/2026-07-28/
- **커뮤니티 및 토론**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **관련 강좌**: 다른 Microsoft 학습 경로는 README.md를 참조하세요

### 일반적인 문제 해결

**질문: PR의 번역 검사가 실패합니다**
답변: 번역본이 아닌 루트 모듈 디렉터리에 있는 영어 마크다운 파일만 편집했는지 확인하세요.

**질문: 새 언어를 추가하려면 어떻게 해야 하나요??**
답변: 언어 지원은 co-op-translator 워크플로를 통해 관리됩니다. 새 언어 추가를 논의하려면 이슈를 여세요.

**질문: 코드 샘플이 작동하지 않습니다**
답변: 해당 샘플의 README에 있는 설정 지침을 따랐는지 확인하세요. 올바른 버전의 종속 항목이 설치되어 있는지도 확인하세요.

**질문: 이미지가 표시되지 않습니다**
답변: 이미지 경로가 상대 경로이고 슬래시(/)를 사용하는지 확인하세요. 이미지는 다음 디렉터리에 있어야 합니다 `images/` 디렉터리 `translated_images/` 현지화된 버전의 경우

### 성능 고려 사항

- 번역 워크플로가 완료되는 데 몇 분이 걸릴 수 있습니다
- 큰 이미지는 커밋하기 전에 최적화해야 합니다
- 개별 마크다운 파일의 주제를 명확히 하고 적절한 크기로 유지하세요
- 이식성을 높이려면 상대 링크를 사용하세요

### 프로젝트 거버넌스

이 프로젝트는 Microsoft 오픈 소스 관행을 따릅니다:
- 코드 및 문서에 MIT 라이선스 적용
- Microsoft 오픈 소스 행동 강령
- 기여하려면 CLA가 필요합니다
- 보안 문제: SECURITY.md 지침을 따르세요
- 지원: 도움말 리소스는 SUPPORT.md를 참조하세요

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->