# MCP 2026-07-28 마이그레이션 인벤토리

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**인벤토리 날짜:** 2026-12-04.
**기준선:** `752147d06c4577ba597d187625e29159ffa7b783`.
**상태:** 레이어 1 마이그레이션, 레이어 2 제거, 레이어 3 샘플 결과를 포함한 인벤토리입니다;
저장소 전체의 완료를 증명하는 문서는 아닙니다.
레이어 1 (마이그레이션) 결과는 다음에 기록되어 있습니다
[레이어 1 결과](#layer-1-outcomes-migration-pr). 실제 삭제 내용은 다음에 기록되어 있습니다
에 있는 [제거 원장](#removal-ledger) 및
[레이어 2 결과](#layer-2-outcomes-removal-pr). 새로 실행 가능한 예제와
남은 격차는 다음에 기록되어 있습니다 [레이어 3 결과](#layer-3-outcomes-feature-pr).

## 범위 및 방법

저장소 파일을 수정하기 전에 추적 중인 경로 13,887개를 모두 열거했습니다.
추적 중인 모든 번역을 포함한 텍스트 파일에서 요청된 다음 항목을 검색했습니다
버전, 수명 주기, Roots, Sampling, Logging, 전송, Tasks 및 진행률
패턴. 종속성 매니페스트는 키워드 검색 결과와 별도로 조사했습니다.
조사 결과 매니페스트 77개, 영어 강의 샘플/README 또는 모듈
Markdown 항목 160개, 이전 또는 새 프로토콜 용어와 일치하는 영어 파일 156개, 그리고
55개 언어 디렉터리의 일치하는 번역 파일 2,896개가 확인되었습니다.
이는 파일 수이지, 손상된 샘플의 수가 아닙니다.

검색에는 다음이 포함되었습니다 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, 세션 저장소,
고정 라우팅, `roots/list`, `list_roots`, `listRoots`, Roots 콜백/변경
알림, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, 리소스 구독, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, 클라이언트에서 서버로의 진행률.
확장 파일 집합에는 노트북, 스크립트, 매니페스트 및 잠금 파일도 포함되었습니다.

대부분의 샘플은 이전 변경 사항에서 이미 포팅되었습니다. 단어가 일치한다고 해서
레거시 와이어 동작을 의미하는 것은 아닙니다. 예를 들어 부정 테스트는 제거된
헤더가 없음을 확인합니다. Apps 강의에는 일반 도구인 `ping`가 있으며 Java
에서는 키 생성기에 `initialize` 를 사용합니다. 어느 것도 프로토콜 킵얼라이브가 아닙니다.

## 기준이 되는 출처 및 요청과의 차이

샘플을 분류하기 전에 다음을 읽으세요:

- [최종 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [지원 중단 기능 레지스트리](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [릴리스 후보 블로그](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 지원 중단 항목](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [기존 마이그레이션 강의](../01-CoreConcepts/mcp-2026-07-28.md)
- [최종 버전 관리 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [최종 MRTR 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 확장](https://modelcontextprotocol.io/extensions/tasks)

| 요청된 기능 그룹 | 검증된 상태 및 구현상 결과 |
| --- | --- |
| 핸드셰이크, 프로토콜 세션 헤더, 프로토콜 킵얼라이브 | 최신 코어에서 제거되었습니다. 부정 테스트와 의도적인 호환성 문서는 유지하되, 권장되는 활성 사용법으로 다루지 마세요. |
| Roots, Sampling, Logging 기능 | 지원 중단되었지만 제거되지는 않았습니다. 가장 이른 제거 가능 시점은 2027-07-28 이후의 개정판입니다. 새 예제에 도입하지 마세요. |
| Sampling 대체 방식 | 규범적 레지스트리는 공급자 API를 직접 사용할 것을 권장합니다. MRTR은 여전히 지원 중단된 Sampling 페이로드의 전달 방식을 변경할 뿐이며, Sampling을 활성 상태의 비지원 중단 기능으로 만들지는 않습니다. 기존의 공급자 직접 사용 예제를 우선하세요. |
| Elicitation | MRTR을 사용하세요. 최종 `inputRequests` 값에는 `method` 및 `params`가 포함됩니다. RC 블로그의 더 이상 유효하지 않은 `type`/`schema` 형태를 복사하지 마세요. |
| Roots 대체 방식 | 명시적 도구 인수, 리소스 URI 또는 서버 구성을 사용하세요. 내장된 Roots 요청은 호환성 지원이지, 새 설계에서 선호되는 방식이 아닙니다. |
| 요청 메타데이터 | 프로토콜 버전과 클라이언트 기능은 필수이며, 클라이언트 식별 정보는 MUST가 아닌 SHOULD입니다. 이 예제에서는 식별 정보를 전송합니다. 이는 인증이 아닙니다. |
| 검색 및 HTTP 라우팅 | 검색을 구현하고, 메서드와 프로토콜 버전을 HTTP 헤더에 일치시킵니다. `Mcp-Name` 모든 RPC에 무차별적으로 적용되는 것이 아니라 명명된 작업에 적용됩니다. |
| 결과 및 캐시 힌트 | 일반 코어 결과에는 `complete`를 사용하고, MRTR에는 `input_required`를 사용합니다. 캐시 가능한 검색 완료/목록/읽기 결과에는 `ttlMs` 및 `cacheScope`가 필요합니다. 모든 결과를 캐시할 수 있는 것은 아닙니다. |
| Tasks | 확장에서는 `resultType: "task"`를 도입합니다. 이를 유지하고 모든 응답에 `complete`를 강제하지 마세요. get/update/cancel을 사용하세요. 제거된 list/결과 작업은 대체 기능이 아닙니다. |
| 알림 및 스트리밍 | 변경 사항에는 구독을 선택한 POST 응답을 사용하세요. 진행률은 서버에서 클라이언트 방향이며 요청 범위로 한정됩니다. 독립형 GET이나 이벤트 재생/재개는 없습니다. |
| 로그 | 언어별 로깅을 stderr 및 OpenTelemetry와 함께 사용하는 것을 우선하세요. 요청별 프로토콜 로깅은 지원 중단된 호환성 동작으로 남아 있으며, 새로운 관측성 예제로 사용할 수 없습니다. |
| 권한 부여 및 스키마 | 코드 교환 전에 발급자가 있으면 이를 검증하고, 자격 증명을 발급자에 연결하세요. DCR보다 CIMD/사전 등록을 우선하세요. 로컬 참조 및 제한된 검증을 포함해 실제 JSON Schema 2020-12 지원을 사용하세요. |
| 일치 항목이 문자 그대로 0개인지 감사 | 유지 중인 번역, 필수 과거 마이그레이션 보고서/설명, 부정 테스트 및 유효한 내장 호환성 페이로드와 양립할 수 없습니다. 원시 검색 일치 항목을 보고하고 각 예외를 분류하세요. 유용한 테스트를 삭제하거나 0건으로 만들기 위해 기록을 다시 쓰지 마세요. |

지원 중단 기능 레지스트리의 ‘제거된 기능이 없다’는 문구는 *아래의
수명 주기 정책* 을 근거로 변경 로그의 호환성을 깨는 제거를 부정하지 않습니다.
과거 릴리스 후보 블로그가 아니라 최종 사양을 기준으로 삼아야 합니다.

## SDK 지원

프로토콜 지원을 메이저
버전만으로 추론하지 않고 릴리스 노트를 확인했습니다. 지원 최저 버전과 저장소에서 테스트한/고정 대상 버전은 서로 다릅니다.
에서 요구하는 현재 대상을 유지하고 [AGENTS.md](../AGENTS.md)를 따르세요. 이미 마이그레이션한 샘플을
최초 지원 릴리스로 다운그레이드하지 마세요.
로컬 컴파일러나 패키지 미러가 없다는 이유만으로 샘플을 LEGACY로 분류하지 않습니다.

| SDK | 릴리스 증거로 확인된 최초의 안정 지원 버전 | 기존 저장소 대상 | 주의 사항 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 다음을 사용하고 `MCPServer` 최신 `Client`을 사용하세요. 실제 검색 트래픽을 확인하세요. |
| TypeScript/JavaScript 모듈형 SDK | [코어 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 및 이에 대응하는 모듈형 패키지 | 2.4.0, Node 어댑터 2.1.2 | 이전의 모놀리식/레거시 어댑터는 대상이 아닙니다. 패키지마다 어댑터 버전이 다릅니다. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | 검색을 확인하세요/패키지 참조뿐 아니라 요청별 협상도 확인하세요. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 다음을 사용하세요 `io.modelcontextprotocol.modern`. 릴리스 노트에는 최신 클라이언트 확장이 아직 지원되지 않는다고 명시되어 있습니다. |
| Spring AI | [지원이 확인된 릴리스 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 서버 구성에는 명시적인 `MODERN` 이 포함되어 있습니다. 최초 지원 릴리스는 독립적으로 확인되지 않았습니다. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 만으로는 여전히 레거시 수명 주기가 선택됩니다. 검색 수명 주기를 명시적으로 사용하세요. |
| Inspector | [현재 안정 버전 2.17.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 이 릴리스에는 보안 수정 사항이 포함되어 있습니다. 미러의 더 오래된 기본 버전으로 대체하지 마세요. |

## 샘플 인벤토리 및 결정

중괄호가 포함된 경로는 추가로 검토하지 않은 프로젝트가 아니라 같은 수준의 폴더들을 나열합니다.
`ok` 정적 인벤토리에서 금지된 사용이 활성 상태로 확인되지 않았다는 뜻입니다. 실행 검증은
아래에 기록될 때까지 **검증되지 않음** 상태로 남습니다. 지원 SDK 버전이 모든 선택적 확장을 구현한다는
뜻은 아닙니다. 공유 테스트 매니페스트는 해당 샘플의 SDK를 상속하며,
클라우드 SDK만 사용하는 예제는 MCP 서버 SDK가 아닙니다.

| 파일/폴더 | 강의 | 언어/SDK | 사용된 기능 | 상태 (제거됨/지원 중단/정상) | SDK가 2026-07-28을 지원하나요? (예/아니요 + 버전) | 결정 (마이그레이션 / 제거 / 레거시 / 유지) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 보안 | TypeScript 모듈형 SDK | 최신 HTTP, CIMD, 발급자 확인, 명시적 DCR 호환성 | 정상 | 예, 2.4.0 | 유지 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 첫 번째 서버 | C#, Spring AI, Python, Rust, TypeScript | 검색, 도구, stdio/HTTP, 메타데이터 | 정상 | 예, 2.4.0 / Java 2.2.0과 함께 2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | 유지 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 클라이언트 | C#, Java, Python, Rust, TypeScript | 최신 검색 및 계산기 호출 | 정상 | 예, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 유지 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 클라이언트 목록 | C#, Java, Python, TypeScript | 테스트 스위트에서 다루는 최신 클라이언트 예제 | 정상 | 예, 소유 테스트 스위트에서 고정한 버전 | 유지 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 고립된 클라이언트 목록 | Rust | 레거시 `serve()` 및 존재하지 않는 동급 계산기 경로 | 제거됨 | 예, rmcp 3.12.1에서 대체 기능 지원 | 제거: 레이어 2에서 완료. 실행 가능한 Rust 솔루션과 중복됨 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 모델 클라이언트 | C#, Java, Python, Rust, TypeScript | 공급자 직접 통합 및 도구 디스패치 | 정상 | 예, 소유 매니페스트에서 현재 대상을 사용 | 유지 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 호스트 구성 | 로컬 계산기 실행 | 정상 | 예, 참조된 최신 서버. 호스트 지원은 별도 | 유지 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | 최신 로컬 전송 | 정상 | 예, 2.4.0 / 2.3.0 | 유지 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 최신 모듈형 서버이지만 패키지 설명은 오래됨 | 정상 | 예, 2.4.0 | 마이그레이션: 사양 레이블을 수정하고 실행 파일을 확인하세요. **레이어 1에서 완료:** `package.json` 설명에 이제 2026-07-28이라고 표시됩니다. 빌드, 원시 stdio 와이어 및 Inspector 2.17.0을 확인했습니다 (결과 참조) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | 요청별 진행률 및 상태 비저장 호출 | 정상 | 예, 2.4.0 / 2.3.0 | 유지 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 최신 클라이언트, MODERN 서버, 진행률 | 정상 | 예, 2.2.0 / Spring AI 2.1.0 | 유지 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 명시적 검색, 상태 비저장 HTTP | 정상 | 예, 3.12.1 | 유지 |
| `03-GettingStarted/07-aitk/solution` | 도구 키트 과제 | Python 목록 | 계산기의 제곱근 도구 | 정상 | 예, 참조된 Python 2.3.0 솔루션 | 유지 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 고급 서버 | Python/TypeScript | 스키마 및 저수준 도구 핸들러 | 정상 | 예, 2.3.0 / 2.4.0 | 유지 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 로컬 베어러 인증 | Python/TypeScript | 보호된 최신 엔드포인트 | 정상 | 예, 2.3.0 / 2.4.0 | 유지 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 실습 | MCP SDK가 아닌 JWT 라이브러리 | 토큰 검증 연습 | 정상 | 예, 함께 제공된 최신 인증 샘플을 통해 지원. 독립적인 MCP 종속성은 없음 | 유지 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 범위 지정 인증 | Python/TypeScript | JWT 액세스 토큰 및 최신 도구 | 정상 | 예, 2.3.0 / 2.4.0 | 유지 |
| `03-GettingStarted/14-sampling/code/python` | 클라이언트 소유 모델 요청 | Python | 지원 중단된 Sampling을 내장한 MRTR, 공급자 콜백, 직접 LLM 비교 | 지원 중단됨 | 예, 2.3.0. SDK 미지원 예외에 해당하지 않음 | 제거: 레이어 2에서 완료. 공급자 직접 사용 및 elicitation 대체 항목으로 연결 |
| `03-GettingStarted/14-sampling/solution/python` | 제품 설명 과제 | Python | MRTR을 통한 동일한 지원 중단된 Sampling 페이로드 | 지원 중단됨 | Y, 2.3.0 | 제거: 레이어 2에서 처리됨; 유용한 학습 내용은 대체 안내에 유지 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | UI 리소스, 샌드박스 호스트, 앱 도구 호출 | 확인 | Y, core 2.4.0; ext-apps 2.0.4 | 유지; 애플리케이션 도구 이름과 제거된 core RPC를 구분 |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 실행기 | npm 래퍼 | 하위 프로젝트 시작 | 확인 | 하위 매니페스트를 통해 Y | 유지 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/공급자 SDK | 외부 서비스에 대한 Toolbox 검색 | 확인 | Y, MCP 2.3.0; 라이브 서비스는 검증되지 않음 | 유지 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 계산기 | 주요 여섯 언어 모두 | 도구, 검색, 최신 전송 방식 | 확인 | Y, 현재 대상 버전 고정 | 유지 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 공유 검사 | C#, Node, Python | 최신 동작에 대한 긍정 검사 및 제거된 메서드에 대한 부정 검사 | 확인 | Y, 샘플의 버전 고정 사용 | 변경된 테스트만 마이그레이션/제거된 샘플; 부정 검사는 유지 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 실용적인 배포 | C#/Aspire | 최신 HTTP 및 서비스 기본값 | 확인 | Y, MCP 2.4.0; 인프라 프로젝트에는 MCP 종속성이 없음 | 유지 |
| `04-PracticalImplementation/samples/java/containerapp` | 콘텐츠 안전 | Java/LangChain4j | 최신 도구 호출 및 외부 안전성 공급자 | 확인 | Y, 최신 클라이언트 구성됨; 공급자 사용에 자격 증명 필요 | 유지 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 실용적인 서버 | JavaScript, TypeScript, Python | 최신 도구/리소스/프롬프트 | 확인 | Y, 2.4.0 / 2.3.0 | 유지 |
| `04-PracticalImplementation/pagination` | 페이지 매김 | Python | 제한된 목록 조회 및 커서 | 확인 | Y, 공유 Python 2.3.0 테스트 모음 | 유지 |
| `05-AdvancedTopics/samples` 및 루트 requirements | 공유 고급 테스트 모음 | Python | 명시적 핸들, MRTR elicitation, 진행 상황, 직접 공급자, 큐 전송 | 확인 | Y, 2.3.0 | 유지; 언어 지원은 별도로 확장 |
| `05-AdvancedTopics/mcp-root-contexts` | 명시적 컨텍스트 | Python 공유 테스트 모음 | 명시적 인수/리소스와 승인된 핸들(Roots 기능은 아님) | 확인 | Y, 2.3.0 | 유지: 이미 유용한 대체 항목 |
| `05-AdvancedTopics/mcp-sampling` | 직접 공급자 생성 | Python 공유 테스트 모음 | 프로토콜 Sampling이 아닌 공급자 Responses API | 확인 | Y, 2.3.0 | 유지: 레지스트리에서 권장하는 대체 항목 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 최신 보호 서버 | 확인 | Y, 2.2.0 / 2.1.0 | 유지 |
| `05-AdvancedTopics/web-search-mcp` | 웹 검색 | Python 공유 테스트 모음 | 검색 도구 및 직접 공급자 호출 | 확인 | Y, 2.3.0 | 유지 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 에이전트 통합 | Python/노트북 | 로컬 MCP 브리지와 클라우드 경계 | 확인 | Y, 공유 2.3.0 버전 고정; 라이브 서비스는 검증되지 않음 | 유지 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 호스팅 에이전트 | 공급자/에이전트 SDK | 외부 Toolbox 승인 및 도구 검색 | 확인 | 직접 MCP 서버 SDK 없음; 외부 프로토콜은 검증되지 않음 | 유지; 서비스 버전 관련 주의 사항을 명시적으로 보존 |
| `06-CommunityContributions/samples/python` | CSV 기여 | Python | 최신 도구 및 크기가 제한된 CSV 입력 | 확인 | Y, 2.3.0 | 유지 |
| `07-LessonsfromEarlyAdoption/samples/python` | 초기 도입 시나리오 | Python | 최신 도구 및 공급자 격리 테스트 | 확인 | Y, 2.3.0 | 유지 |
| `08-BestPractices/samples/python` | 모범 사례 | Python | 도구 검증, 제한된 동작, 최신 메타데이터 | 확인 | Y, 2.3.0 | 유지 |
| `08-BestPractices/reliability-sidecars/python` | 신뢰성 사이드카 | Python, MCP 종속성 없음 | 애플리케이션 수준 재시도 및 멱등성 | 확인 | 와이어 SDK 없음; 최신 서버와 함께 사용 가능 | 유지 |
| `09-CaseStudy/docs-mcp/solution/python` | 문서 검색 | Python | 최신 문서 도구 및 학습 계획 | 확인 | Y, 2.3.0 | 유지 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 편집기 문서 | 호스트 구성 | VS Code의 외부 서버 | 확인 | 외부 호스트/서버 동작은 검증되지 않음 | 유지 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 및 루트 pyproject | 워크플로 실습 | Python | 브라우저/날씨/GitHub 도구, 검색, 명시적 승인 | 확인 | Y, 2.3.0 | 유지 |
| `11-MCPServerHandsOnLabs/solution` 및 requirements-test | 데이터베이스/RAG 실습 | Python | 최신 도구, MRTR, 지원 중단된 프로토콜 로깅 호출 | 지원 중단됨 | Y, 2.3.0 | 로그 출력을 stderr로 마이그레이션하고 종속 검사 업데이트/문서. **레이어 1에서 처리됨:** `sales_summary` 다음을 통해 stderr로 로그 출력 `logging`; 와이어 테스트, 실습 README 5개 및 `VALIDATION.md` 업데이트됨 (결과 참조) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 영어 학습 자료 본문 | 교육 과정 | 문서 및 인라인 스니펫 | 최신 설명과 과거의/지원 중단 참조 | 확인 | 스니펫에 해당 SDK 표 적용 | 남은 권장 사항 마이그레이션/탐색 항목만; 정확한 경고는 보존 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 변경 사항 | 과거 비교 | 의도된 이전/이후 와이어 예시 | 확인 | 실행 가능한 레거시 샘플이 아님 | 유지; 절대 삭제하지 않음 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 과거 근거 | 문서 | 이전 개정판 및 기록된 제한 사항 | 확인 | 실행할 수 없는 샘플 | 기록은 유지하고 현재 결과를 덧붙임 |
| `translations/**`, `translated_images/**` | 생성된 교육 자료 | 생성된 사본 | 이미 제거된 영어 학습 자료를 포함한 이전 프로토콜 참조 | 지원 중단됨/제거된 참조 | 번역된 본문만으로 SDK 지원 여부를 추론하지 말 것 | 변경하지 않고 유지; 영향을 받는 영어 원본에서 다시 생성 |

이 초기 인벤토리에는 지원되지 않는 SDK의 LEGACY 샘플이 확인되지 않았습니다.
실행이 실패한다고 해서 최신 기능을 지원하는 SDK에 잘못된 레거시 배너를 추가하지 마세요
이 컴퓨터에서. 기능 지원 누락은 격차 표에 기록해야 합니다.

## 제거 기록

레이어 2에서는 레이어 1 기반에서 다음 파일을 삭제합니다. 아래 경로는
더 이상 존재하지 않는 파일을 가리키는 링크가 아니라 과거 기록입니다. 보호 대상인
변경 사항 학습 자료와 생성된 번역은 변경하지 않습니다.

| 실제 제거 또는 유지 영역 | 이유 | 대체 항목 |
| --- | --- | --- |
| 삭제 `03-GettingStarted/02-client/client_example_rust.rs` | 레거시 수명 주기; 실행 가능한 최신 Rust 클라이언트와 중복되며 독립 매니페스트가 없음/테스트 항목; 존재하지 않는 형제 서버를 참조함 | [최신 Rust 솔루션](../03-GettingStarted/02-client/solution/rust/README.md); 클라이언트 학습 자료에는 해당 링크가 유지되고 대체 안내가 추가됨 |
| 삭제 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 전송은 최신이지만 Sampling은 여전히 지원 중단 상태임; 직접 공급자 비교는 기존 생성 교육 내용과 중복됨 | [직접 공급자 모델 클라이언트](../03-GettingStarted/03-llm-client/README.md), [직접 생성](../05-AdvancedTopics/mcp-sampling/README.md), 그리고 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 삭제 `03-GettingStarted/14-sampling/solution/README.md` 및 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 제품 과제는 동일한 지원 중단 기능을 반복하며 삭제된 공급자 도우미에 의존함 | [학습 자료의 대체 안내](../03-GettingStarted/14-sampling/README.md); 중복 과제나 향후 샘플의 끊어진 링크가 없음 |
| 에서 튜토리얼 섹션과 스니펫 제거 `03-GettingStarted/14-sampling/README.md` | 기존 텍스트는 MRTR이 Sampling을 최신 기능으로 만든다고 잘못 설명함 | 기존 경로에 짧은 대체 안내 추가, 직접 공급자/최신 elicitation 및 규범적 지원 중단/변경 로그 링크 |
| 삭제 `03-GettingStarted/tests/python/test_sampling.py`; 기능과 무관한 보호 검사는 대체 | 샘플별 카탈로그/공급자 검사는 더 이상 해당 샘플을 소유하지 않음; 관련 없는 이어지는 보호 검사를 삭제하면 커버리지가 퇴행함 | [테스트 전용 elicitation 픽스처](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 회귀 테스트](../../../03-GettingStarted/tests/python/test_mrtr.py), 그리고 기존 [직접 공급자 테스트](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 인증된 주체에 대한 바인딩을 유지함 |
| 독립 Roots/모듈 05의 Sampling 학습 자료 폴더 이름 | 제거 대상 아님: 이미 명시적 컨텍스트를 다루는 콘텐츠/직접 API | 최신 대체 항목은 유지하고 지원 중단 안내를 명확히 함 |
| 이름이 지정된 Apps 애플리케이션 도구 `ping` | 제거된 core RPC가 아님; 일반적인 `tools/call` 이름은 애플리케이션에서 정의함 | Apps 기능은 유지하고 혼동을 피하기 위해 필요한 경우에만 명확히 하거나 이름 변경 |

총 15개 파일 제거: Rust 목록 파일, 13개의 lesson-14 코드/문서 파일
및 Sampling 테스트 파일. 학습 경로는 짧은 안내로 남습니다.
SDK 버전은 변경되지 않음; 오래된 매니페스트 두 개를 제거해도 버전 업그레이드가 아님.

인바운드 탐색 링크 수정은 루트 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, 클라이언트 및 고급 서버 학습 자료, Apps
탐색, 공유 Python 테스트 문서, 현재 `changelog.md`
항목을 포함함. 과거 변경 로그/감사 경로의 언급은 활성
링크나 지침이 아니라 기록으로 남음. `.github/samples.json` 더 이상 어느 쪽도 등록하지 않음
삭제된 샘플, 문서 스니펫 검사는 대체 안내에 Python 코드 블록이 있다고 더 이상 기대하지 않음
그리고 CI 선택 회귀 테스트는 폐기된 루트를 거부함.

이어짐 무결성, 만료, 요청/호출자 바인딩 및 동일 재생
은 실제 SDK elicitation을 통해 계속 검증됩니다. 테스트 전용 픽스처는
새로운 격차 샘플이나 프로덕션 승인 시스템이 아니며 레이어 3의 대체 항목도 아닙니다.

## 교육 과정 지도

언어는 번역본이 아니라 실행 가능한 소스 또는 시연된 스니펫을 나타냅니다.
모듈 03은 일반적으로 Python, TypeScript, C#, Java 및 Rust를 지원하며 JavaScript
계산기도 핵심 예제입니다. 모듈 05는 대부분 Python과 Java
OAuth 및 Python/C# 호스팅 에이전트로 구성됩니다. 아래의 언어 누락은 SDK 실패를 뜻하지 않습니다.

| 모듈/학습 자료 | 개념 | 언어 또는 형식 |
| --- | --- | --- |
| 00 소개; 용어집 | 호스트, 클라이언트, 서버, 용어 | 개념 |
| 01 핵심 개념; 변경 사항 | 도구/리소스/프롬프트, 메타데이터, 검색, 과거 차이점 | Python, JavaScript, C#, Java 스니펫; 마이그레이션 다이어그램 |
| 02 보안; 보안 제어; 모범 사례 및 빠른 참조 페이지 | 권한 부여 경계, 프롬프트 인젝션, 신뢰, 범위 | 개념, TypeScript CIMD 샘플 |
| 02 Azure Content Safety 및 구현 가이드 | 공급자 안전 경계 | 실용적인 샘플로 연결되는 개념 |
| 03.01 첫 서버 | 도구 및 전송 방식 | Python, TypeScript, C#, Java, Rust |
| 03.02 클라이언트 | 검색, 도구 목록 조회/호출 | Python, TypeScript, C#, Java, Rust |
| 03.03 LLM 클라이언트 | 클라이언트가 소유하는 직접 공급자 통합 | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | 호스트 구성 | JSON 및 실행 가능한 서버 링크 |
| 03.05 Stdio | 로컬 프로세스 전송, stderr 규칙 | Python, TypeScript, C# |
| 03.06 HTTP 스트리밍 | 상태 비저장 HTTP, 요청 범위 진행 상황 | Python, C#, Java, Rust |
| 03.07 툴킷 | 호스트/모델 실험 | Python 과제 및 호스트 안내 |
| 03.08 테스트 | 와이어 어설션 및 공급자 모의 객체 | 공유 Python, Node, C#, Java, Rust 테스트 모음 |
| 03.09 배포 | 상태 비저장 배포 및 권한 부여 | 개념 |
| 03.10 고급 | 저수준 도구 및 검증 | Python, TypeScript |
| 03.11 간단한 인증 | Bearer/JWT 액세스 토큰, 범위 | Python, TypeScript |
| 03.12 호스트 | 호스트별 구성 | JSON 및 안내 |
| 03.13 Inspector | 도구 검색, 실행, 디버깅 | Inspector 명령 |
| 03.14 Sampling 대체 안내 | 직접 공급자 및 elicitation 참조; 레이어 2에서 지원 중단된 튜토리얼 제거 | 참조 전용; 실행 가능한 Sampling 데모 없음 |
| 03.15 Apps | UI 리소스, 도구, 샌드박스 호스트 | TypeScript만 |
| 03.16 Foundry Toolbox | 외부 Toolbox 도구 | Python; 클라우드 필요 |
| 03.17 상태 비저장 핵심 기능 | 검색, 메타데이터, 명시적 핸들, 라운드 로빈 리스너, 비공개 캐시 힌트 | Python, TypeScript, C# |
| 03.18 다중 왕복 입력 | Elicitation, 사용자 결정, 보호된 상태, 재시도 ID, 재생 제한 | Python, TypeScript, C# |
| 03 계산기 | 도구 구현, 오류, 최신 와이어 검사 | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 실용적 구현; 페이지 매김 | 도구/리소스/프롬프트, 콘텐츠 안전, 배포, 페이지 처리 | Python, TypeScript, JavaScript, C#, Java; Python의 페이지 처리 |
| 05.01 통합 | 공급자 경계 | 공유 Python |
| 05.02 멀티모달 | 형식이 지정된 이미지/오디오/텍스트 콘텐츠 | 공유 Python |
| 05.03 OAuth | OAuth로 보호되는 최신 MCP | Java/Spring AI |
| 05.04 명시적 컨텍스트 | 허용 목록 인수, 리소스 URI, 만료되는 핸들 | 공유 Python |
| 05.05 라우팅 | 애플리케이션 라우팅; 헤더 안내 | 공유 Python; 실행 가능한 헤더 게이트웨이 없음 |
| 05.06 직접 생성 | 직접 공급자 API, 예산, 실패 처리 | 공유 Python |
| 05.07 확장 | 복제본과 애플리케이션 상태 | 개념 설명; 실행 가능한 라운드 로빈 예제 없음 |
| 05.08 보안 | 작업별 권한 부여 | Python 링크 및 안내 |
| 05.09 웹 검색 | 공급자 기반 도구 | Python |
| 05.10 실시간 스트리밍 | 제한된 진행 상황/취소 | 공유 Python; 실행 가능한 구독 예제 없음 |
| 05.11 실시간 검색 | 컨텍스트 인식 쿼리 | 공유 Python |
| 05.12 Entra | ID 및 권한 부여 | 안내; 클라우드 경계 |
| 05.13 Foundry 에이전트 통합 | MCP 브리지 및 공급자 격리 | Python/노트북 |
| 05.14 컨텍스트 엔지니어링 | 컨텍스트 예산 및 검색 | 공유 Python |
| 05.15 사용자 지정 전송 | 실제 MCP 메시지를 전달하는 인프로세스 큐 | Python |
| 05.16 프로토콜 기능 | 검색, MRTR 유도, 진행 상황, 캐시 힌트 | 공유 Python |
| 05.17 적대적 에이전트 | 공유 도구, 상반된 추론 역할 | 공유 Python |
| 05.18 호스팅 에이전트 | 도구 상자 검색, 승인, 도구 검색 | Python, C#; 클라우드 필요 |
| 06 커뮤니티 | 기여 설계 및 범위가 제한된 CSV 도구 | Python |
| 07 초기 도입; Microsoft 서버 | 시나리오별 장단점 및 호스트/서비스 경계 | Python 시나리오 및 개념 안내 |
| 08 모범 사례; 안정성 사이드카 | 검증, 재시도, 멱등성, 취소 | Python |
| 09 사례 연구 색인 | 프로덕션 패턴 및 주의 사항 | 개념 |
| 09 Azure DevOps/YouTube | 외부 자동화 및 쓰기 승인 | 개념/외부 |
| 09 API Management | API-도구 게이트웨이 | 외부/클라우드 안내 |
| 09 Docs MCP, 시나리오 1~3 | 검색, 학습 계획, 편집기 통합 | Python 및 호스트 구성 |
| 09 Publora | 원격 게시 및 권한 부여 | 외부 서비스 안내 |
| 09 여행 에이전트 | 에이전트 오케스트레이션 | 외부 샘플 안내 |
| 10 실습 1 | 모델 및 호스트 | 툴킷 구성 |
| 10 실습 2 | 브라우저 도구 및 모델 클라이언트 | Python |
| 10 실습 3 | 날씨 서버 및 Inspector | Python |
| 10 실습 4 | 권한이 부여된 GitHub/VS Code 자동화 | Python |
| 11.00 소개 | 데이터베이스 통합 | Python 공유 소매 솔루션 |
| 11.01 아키텍처 | 저장소/공급자 경계 | Python 공유 소매 솔루션 |
| 11.02 보안 | 매장 권한 부여 및 테넌시 | Python 공유 소매 솔루션 |
| 11.03 설정 | 종속성 및 로컬 서비스 | Python, SQL, 컨테이너 |
| 11.04 데이터베이스 | 스키마, 행 보안, 벡터 | SQL |
| 11.05 MCP 서버 | 최신 수명 주기 및 MRTR | Python |
| 11.06 도구 | 범위가 제한된 소매 쿼리 | Python |
| 11.07 의미 검색 | 임베딩 경계 및 검색 | Python, PostgreSQL/pgvector |
| 11.08 테스트 | 프로토콜 및 데이터베이스 통합 | Python |
| 11.09 VS Code | 로컬 호스트 구성 | JSON |
| 11.10 배포 | 보호된 원격 경계 | 안내; 로컬 샘플은 stdio |
| 11.11 모니터링 | 애플리케이션 로그 및 메트릭 | Python; 프로토콜 로깅에는 마이그레이션 필요 |
| 11.12 모범 사례 | 권한 부여, 오류 처리, 운영 | Python 공유 솔루션 |
| 12 도구; 12.01 Copilot 앱 | 호스트 설정 및 도구 승인 | 구성 및 안내 |

## 차이 분석

P1은 핵심 서버/클라이언트 정확성 및 제거된 교육 내용의 대체입니다.
P2는 선택적 확장, 운영 심화, 추가 언어 지원의 동등성입니다.
P3는 보충 교육 자료입니다. 제안된 경로는 실제로 생기기 전까지 링크가 아닙니다.
저장소 전체 소스 검색에서 명시적으로 실행 가능한 항목을 찾지 못했습니다 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`또는 JSON Schema `2020-12` 연습.
SDK가 암묵적으로 지원한다고 해서 해당 기능을 다루는 강의가 있는 것은 아닙니다.

| 개념 | 현재 다루고 있나요? (위치) | 격차 | 제안 샘플 | 대상 모듈 | 언어 | 우선순위 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 상태 비저장 요청 및 명시적 핸들 | [03.17](../03-GettingStarted/17-stateless-core/README.md), 3계층에 추가 | 세 언어에서 해결됨; 분산 지속성은 범위 밖 | 공유 애플리케이션 저장소, 명시적 장바구니 핸들, 두 개의 리스너, 선호도 고정 없음 | 03 | Python, TypeScript, C# | P1 |
| 검색 및 버전 선택 | [03.17](../03-GettingStarted/17-stateless-core/README.md), 3계층에 추가 | 세 언어에서 해결됨; 정확한 Python 버전 고정은 CI에서 검증 | 실제 STDIO 검색, 지원되지 않는 시작 버전 오류, HTTP 복구, 최신 SDK 클라이언트만 사용 | 03 | Python, TypeScript, C# | P1 |
| MRTR 유도 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), 3계층에 추가 | 세 언어에서 해결됨; 정확한 Python 버전 고정은 CI에서 검증 | 민감하지 않은 사용자 입력, 수락/거절/취소, 보호된 상태, 정확한 에코 및 새 ID | 03 | Python, TypeScript, C# | P1 |
| Roots 대체 | [03.17](../03-GettingStarted/17-stateless-core/README.md), 3계층에 추가 | 세 언어에서 해결됨 | 일반 인수로 전달되는 허용 목록 문서 키; 임의 경로 또는 Roots 기능 없음 | 03 | Python, TypeScript, C# | P1 |
| Sampling 대체 | 03.03의 직접 공급자 클라이언트; 05.06의 생성; [대체 안내](../03-GettingStarted/14-sampling/README.md) | 재사용 및 새로운 교차 언어 사용자 입력으로 해결됨/컨텍스트 링크 | 중복 Sampling 페이로드 샘플 없음; MRTR은 Sampling의 사용 중단을 되돌리지 않음 | 03 및 05 | 기존 Python, TypeScript, C#, Java, Rust 클라이언트 | P1 |
| 변경 구독 | 프로토콜 스트리밍 강의의 설명/스트리밍 강의 | 실행 가능한 선택적 스트림, 승인, 알림 태그 지정, 연결 해제 정리 없음 | `mcp-subscriptions` | 05 | Python, TypeScript, C# 소스 검증 후 | P2 |
| Tasks 확장 | 핵심 개념 및 마이그레이션 강의의 설명 | 실행 가능한 영속 태스크/가져오기/업데이트/취소 수명 주기 없음 | `mcp-tasks` 명시적 확장 협상 및 종료 오류 포함 | 05 | Python, TypeScript, C# 소스 검증 후; Java 2.2 최신 클라이언트 확장 격차 확인 | P2 |
| MCP Apps | 실행 가능한 TypeScript 서버/03.15의 호스트 | Python/C# 동등성 및 호스트 매트릭스 | 다른 TypeScript 복사본이 아니라 기존 강의를 확장 | 03.15 | Python, C# 확장 SDK API가 검증된 경우에만 | P2 |
| 캐시 범위 및 라우팅 헤더 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 게이트웨이 및 와이어 검사 | 헤더 일관성/비공개 zero-TTL 힌트는 다룸; 캐시 적중 격리는 아직 보류 | 캐시 구현 또는 테스트된 캐시 재사용 주장은 없음 | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry 및 stderr | stderr 로거 및 모니터링 설명 | 추적 컨텍스트 전파 실습 없음; 소매 샘플은 여전히 사용 중단된 프로토콜 로그를 출력 | `mcp-observability`, 명시적 `_meta` 컨텍스트 및 stderr 캡처 | 05 | Python, TypeScript, C# 소스 검증 후 | P2 |
| 권한 부여 강화 | TypeScript CIMD 샘플 및 발급자 테스트 | 추가 언어 지원의 동등성; 외부 인증 서비스가 테스트되었다고 가정할 수 없음 | 인증 강의를 복제하지 말고 기존 강의를 확장 | 02 | Python, C# 인증 SDK 지원 검증 후 | P2 |
| 전체 JSON Schema 2020-12 | 일반 생성 스키마 | 집중적인 `$defs`/`$ref`/합성 및 비객체 출력 시연 없음 | `mcp-json-schema` 로컬 전용 참조 확인 및 검증 한도 포함 | 05 | Python, TypeScript, C# 소스 검증 후 | P2 |
| 마이그레이션 전/마이그레이션 후 | 보호된 01 변경 사항 강의 | 실행 가능한 나란히 비교하는 마이그레이션 diff 없음 | 대체 예제가 검증된 후 기존 강의에 주석이 달린 diff 추가 | 01 | Python 우선; 기존 권장 사항을 되살리지 말 것 | P3 |

## 검증 계획 및 증거

**인벤토리 완료:** 추적 대상 파일 전체 검색, SDK 매니페스트, 영어 주제 맵,
공식 사양 비교 및 릴리스 노트 지원 확인.
**1계층 실행 증거:** 기록 위치:
[1계층 결과](#layer-1-outcomes-migration-pr)1계층에서 변경하지 않은 샘플은
다시 실행하지 않았으며, 이전 저장소 테스트 주장은 최신
증거가 아닙니다.

초기 환경 조사에서 Windows Store Python 실행기만 발견했으며, PATH에는
Node/npm/Java/Maven/Rust 명령이 없었고, .NET 실행기에는 설치된
SDK가 없다고 보고되었습니다. Python 인벤토리 시도는 Python 프로세스를 시작하지 못해
중단했습니다. 완료된 인벤토리에는 PowerShell/.NET을 사용했습니다.
구체적으로 누락된 도구 오류가 발생한 뒤 격리된 도구 프로비저닝을 시도하되,
공유 시스템 설정은 변경하지 마세요. 사용할 수 없는 런타임을
샌드박스 탓으로 돌리거나 샘플을 LEGACY로 잘못 표시하지 마세요.

변경하거나 새로 추가한 각/샘플에 대해 정확한 SDK/런타임, 빌드/테스트 명령,
종료 코드, 프로토콜/버전 오류, 요청 메타데이터, `resultType`, 캐시 힌트,
노출된 기능 및 Inspector 2.17.0 결과를 기록하세요. 사용 중단 경고가 있으면 실패로 처리하세요.
원시 HTTP의 경우 필수 헤더와 프로토콜 세션 상태가 없음을 검증하세요.
테스트에서만 공급자 경계를 모의 처리하고, 실제 공급자 검사는 별도로 보고하세요.
검증을 위해 시작한 모든 프로세스를 정리하세요.

영어 및 번역본 전체에서 로컬 링크 대상과 프래그먼트를 검증하고,
기존 번역 오류와 회귀를 구분하세요. 번역 파일은
수동으로 수정할 수 없습니다. 외부 링크 사용 가능 여부는 별도의 네트워크
검사입니다. 구문만 확인하는 Markdown grep은 링크 검사기가 아닙니다.
어떤 범주라도 확인되지 않았거나 실패한 상태라면 링크 손상이 전혀 없다고 주장하지 마세요.

## 1계층 결과 (마이그레이션 PR)

날짜: 2026-12-04. 브랜치 `leestott-migrate-samples-mcp-2026-07-28`.

### 변경 사항

| 경로 | 변경 | 이유 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 로그 `sales_summary row_count=<n>` Python을 통해 `logging` (stderr로) 대신 `ctx.session.send_log_message` | 프로토콜 Logging 기능은 2026-07-28에 사용 중단되었으며, SDK 도우미는 기준 실행에서 `MCPDeprecationWarning` (경고 4개를 발생시켰습니다) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 호출은 `logging.basicConfig(level=logging.INFO)` 테스트 서버 진입점에서 | stderr 행을 와이어 테스트에서 관찰 가능하게 만듭니다 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 픽스처가 stderr를 캡처하고; `test_wire_mrtr_and_stderr_logging` 없음을 확인하며 `notifications/message` 이 있더라도 `io.modelcontextprotocol/logLevel: info`stderr 행을 확인하고 재시도 시 로그 알림을 보내지 않음을 확인합니다 | 프로토콜 로그 알림이 도착한다는 주장을 확인하던 테스트를 대체합니다 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 강의 내용은 이제 운영자 로그는 stderr로 출력되고 프로토콜 로그 알림은 전송되지 않는다고 설명하며; `08-Testing` 다음을 보여줍니다 `-W error` pytest 명령 | 영어 강의와 코드를 일치시킵니다 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 업데이트된 행 및 "2026-12-04 재검증" 하위 섹션 | 차이 및 증거를 기록합니다 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 2026-07-28이라고 되어 있음 (실제 값은 2025-11-25) | 오래된 레이블; 코드는 이미 사용했습니다 `serveStdio` 포함 `legacy: "reject"` |
| `changelog.md` | 새로운 "December 4, 2026" 항목 | 주요 변경 사항에 대한 저장소 규칙 |

### SDK 버전 업그레이드

없음. 모든 매니페스트가 이미 AGENTS.md 대상 버전 고정과 일치합니다 (Python `mcp`
2.3.0, Node 어댑터 2.1.2가 포함된 TypeScript 2.4.0, C# net10.0의 2.4.0, Java SDK
Spring AI 2.1.0이 포함된 2.2.0, `rmcp` 3.12.1, Inspector 2.17.0). 위 SDK 표의 지원 하한은 별도로 보고하며 아무것도 다운그레이드하지 않았습니다.
위 SDK 표의 지원 하한은 별도로 보고하며 아무것도 다운그레이드하지 않았습니다.

### 확인된 진입점 (정적 검토 결과 변경 불필요)

| 영역 | 증거 | 결과 |
| --- | --- | --- |
| TypeScript/JavaScript 클라이언트 | `versionNegotiation` 2026-07-28로 버전 고정 | 최신; 변경 없음 |
| TypeScript/JavaScript stdio 서버 | `serveStdio(..., { legacy: "reject" })` | 최신; 변경 없음 |
| TypeScript/JavaScript HTTP 서버 | `createMcpHandler` 요청별 전송 | 최신; 변경 없음 |
| C# | 모든 클라이언트가 설정 `McpClientOptions { ProtocolVersion = "2026-07-28" }`; HTTP 서버는 사용 `WithHttpTransport(o => o.Stateless = true)` | 최신; 변경 없음 |
| Java | 모든 import는 `io.modelcontextprotocol.modern.*`; Spring AI 서버는 선택 `MODERN` | 최신; 변경 없음 |
| Rust stdio 서버 (`01-first-server/solution/rust`, `samples/rust`) | 다음을 호출합니다 `.serve(stdio())` 하지만 재정의하여 `supported_protocol_versions()` 만 설정합니다. rmcp 3.12.1에서는 `[V_2026_07_28]` 응답이 `serve_server_with_ct_inner` 로 처리되고 `server/discover`완전한 인라인 요청을 첫 요청으로 수락하며 `_meta`을 거부합니다 `initialize` 핸드셰이크가 포함된 버전을 찾지 못하기 때문입니다. 인벤토리의 주의 사항은 `negotiate_protocol_version` 클라이언트 측에 적용됩니다. `serve()` 클라이언트 측에 적용됩니다. | 소스 검토상 최신; 실행은 **검증되지 않음** (Rust 도구 체인이 프로비저닝되지 않았으며 Rust 파일은 변경되지 않음) |
| Python `docs_client.py` | 기본값은 `PROTOCOL_VERSION` 실제 `send_discover`; `--legacy-server` 명시적인 외부 엔드포인트를 지정할 때만 선택적으로 사용할 수 있으며, stderr에 알림을 출력하고 번들 데모에서는 거부됩니다 | 의도된 호환성 옵션이며 변경 사항 없음 |
| Python `ClientSession(*streams)` 에서 `05-AdvancedTopics/samples/queue_transport.py` | 실행 결과 `python -W error`: 검색 결과에 2026-07-28이 표시되고, `tools/list` 및 `tools/call` 성공, 종료 코드 0 | 최신 버전이며 변경 사항 없음 |
| 고아 항목 `client_example_rust.rs`, lesson-14 샘플링 폴더 | 수정하지 않음 | 제거 계층에 속함 |

### 검증 증거

호스트 런타임은 격리된 세션 폴더에 설치했으며, 공유
환경은 변경하지 않았습니다. Python 3.13.17 (공식 NuGet 패키지), Node 26.14.0
(공식 패키지와 대조해 SHA-256을 검증했고 `SHASUMS256.txt`) npm 11.21.3입니다.

| 검사 | 명령 (지정된 디렉터리에서) | 결과 |
| --- | --- | --- |
| 수정 전 Labs 기준선 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 에서 `11-MCPServerHandsOnLabs/solution` | 39개 통과, 1개 건너뜀, 4개 `MCPDeprecationWarning` 출처 `server.py:99` |
| 필터가 이전 코드를 포착함 | 이전 코드로 동일한 명령을 실행하고 `server.py` 복원됨 | 4개 실패 |
| 수정 후 Labs | 동일한 명령 | 39개 통과, 1개 건너뜀, 경고 없음 (최종 실행 2026-12-04 16:42 UTC) |
| Labs 설치 및 컴파일 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 요구사항 오류 없음, 종료 코드 0 |
| TypeScript stdio 빌드 | `npm ci` 그다음 `npm run build` 에서 `03-GettingStarted/05-stdio-server/solution/typescript` | 종료 코드 0 |
| TypeScript stdio 와이어 | stdio를 통한 원시 JSON-RPC | `server/discover` 반환 `resultType: "complete"` 함께 `supportedVersions: ["2026-07-28"]`; `tools/list` 및 `tools/call` 성공; `ping` 및 `initialize` -32601 반환; stdout에는 JSON-RPC만 출력됨 |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` 및 `tools/call` | 성공 |
| Queue 전송 샘플 | `python -W error queue_transport.py` 에서 `05-AdvancedTopics/samples` | 종료 코드 0 |
| Markdown 린트 | `markdownlint-cli2` 변경된 Markdown 파일 7개에서 기준 브랜치와 비교 | 수정 전후 모두 351건; 새로운 문제 없음 (모두 기존 항목이며, 주로 MD013/MD022/이전 `changelog.md` 항목의 MD032) |
| 로컬 링크 및 앵커 | 변경된 Markdown 파일 7개에 대한 스크립트 | 로컬 링크 80개를 확인했고, 누락 0개, 잘못된 앵커 0개 |

### 미검증 항목 및 차단 요소

- **Labs 데이터베이스 테스트.** 테스트 하나를 건너뜁니다. 이유는 `TEST_DATABASE_URL` 가 설정되지 않았기 때문입니다. 실제 PostgreSQL/pgvector를 사용할 수 없었습니다.
- **로컬 `httpx2` 고정 버전.** `requirements-test.txt` 은 2.17.0으로 고정하지만, 접근 가능한 유일한 인덱스는 (오래된 Microsoft 패키지 프록시로) 최대 버전이 2.16.2이며 `files.pythonhosted.org` 이 호스트에서 TLS 핸드셰이크에 실패합니다. 로컬 Labs 테스트는 2.16.2로 실행했습니다. TLS 우회 플래그나 전역 설치는 사용하지 않았습니다. **코디네이터가 보고한 업스트림 CI 업데이트:** [계층 1 Linux Labs 작업](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 정확한 버전을 설치했고 `mcp==2.3.0` 및 `httpx2==2.17.0`; `python -m pytest -q` 결과를 반환했습니다 `39 passed, 1 skipped in 3.00s` 에서 `2026-12-04T16:51:34.6614726Z`. 이에 따라 CI에서 정확한 고정 버전으로 오프라인 Labs 실행은 해결되었지만, 로컬 미러의 제약은 해결되지 않았습니다.
- **Labs 서버용 Inspector.** 이번 변경에서는 다시 실행하지 않았습니다. 앞서 기록된 실행 결과는 `VALIDATION.md`에 있습니다. stdio 와이어 테스트에서 동일한 동작을 검사합니다.
- **Inspector 웹 모드.** Inspector 2.17.0은 기본적으로 레거시 프로토콜 시대를 사용하므로, 최신 프로토콜만 지원하는 서버에 대한 임시 CLI 실행은 다음을 전달하지 않으면 거부됩니다 `--protocol-era modern` 을 전달해야 합니다. 기존 `npm run inspector` 스크립트와 README는 변경하지 않았으며, 사용자는 UI에서 최신 프로토콜 시대를 선택합니다. 관찰 사항으로만 기록했습니다.
- **TypeScript stdio 버전 고정.** `serveStdio` 첫 요청의 버전으로 연결을 고정합니다. 첫 요청으로 잘못된 `protocolVersion` 을 보내면 -32022를 반환하지만, 첫 요청이 유효한 뒤 다른 버전을 보내도 거부되지 않습니다. 이는 TypeScript SDK 2.4.0 마이그레이션 안내와 일치하며 샘플의 결함은 아닙니다.
- **계층 1에서 실행하지 않음:** Java, C# 및 Rust 샘플 (JDK/Maven, .NET SDK 또는 Rust 툴체인을 설치하지 않았으며, 해당 코드는 변경하지 않음), 그리고 계층 1에서 다루지 않은 샘플 테스트 모음. 이를 지원 공백이나 LEGACY 상태로 해석하지 마세요.
- **저장소 링크 기준선 (코디네이터가 보고함).** 추적 대상 Markdown 파일 8,375개와 로컬 대상 후보 36,470개를 검사했고, 인라인 코드로 인한 오탐 56개를 걸러냈습니다. 누락된 로컬 대상: 영어 0개, 생성된 번역 2,413개 (예를 들면 `translations/ar/01-CoreConcepts/README.md:71` 대상 `./mcp-2026-07-28-release-candidate.md`, 그리고 `translations/ar/02-Security/README.md:492` 대상 `./mcp-security-best-practices-2025.md`)입니다. 이는 이번 작업 이전부터 존재하며 수작업으로 편집할 수 없습니다. 외부 HTTP 링크 (54,630건) 과 앵커가 포함된 링크 973개는 확인하지 않았으므로, 저장소 전체에 "끊어진 링크가 전혀 없다"고 주장하지 않습니다.

### 분류된 grep 예외

일치 항목이 정확히 0개인 grep 결과는 의도적으로 제시하지 않습니다. 보호 대상 마이그레이션 강의 외부의 나머지 항목은 다음과 같습니다.
다음과 같습니다.

- 다음이 없음을 확인하는 부정 어설션: `Mcp-Session-Id` 이 존재하지 않음: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, 그리고 Java 및 Rust 테스트.
- `05-AdvancedTopics/tests/test_advanced.py:195`, 다음을 확인하는 항목 `ping` 및 `logging/setLevel` 이 거부됨.
- 과거 기록 또는 설명용 `2025-11-25` 의 텍스트 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 및 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 및 `03-GettingStarted/tests/python/test_sampling.py` 은 계층 1에 있었으며, 둘 다 계층 2에서 제거됩니다.
- 모든 `translations/` 콘텐츠는 편집하는 대신 다시 생성됩니다.

### 번역 재생성이 필요한 영어 파일

Markdown만 번역합니다. `translations/` 은 수정하지 않았습니다.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Markdown 이외의 변경 사항 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 과 이 작업 보고서는 재생성할 필요가 없습니다.

## 계층 2 결과 (제거 PR)

날짜: 2026-12-04. 브랜치 `leestott-mcp-invalid-sample-removals`.
기준: `leestott-migrate-samples-mcp-2026-07-28` 에서
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

의 [제거 원장](#removal-ledger) 에는 실제 삭제 항목과 해당 항목의 대체 내용이 각각 기록되어 있습니다
. SDK 업데이트, 새 커리큘럼 샘플 또는 수작업 번역 수정은 없습니다.

### 제거 검증 증거

로컬 런타임: 격리된 CPython 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, 및 httpx2 **2.16.2**.
제공업체 버전은 진단용 대체 버전이며 저장소의 버전이 아닙니다
OpenAI 3.61.0 고정 버전은 아래 제한 사항을 참조하세요. 매니페스트를 하향 조정하지 않았습니다.
Node 26.14.0은 캐시된 Inspector 2.17.0 실행기를 직접 실행하며,
`MCP_CATALOG_PATH` 을 사용해 사용자 홈이 아닌 세션 아티팩트만 대상으로 지정했습니다.
아래 명령은 별도 언급이 없는 한 저장소 루트에서 실행했습니다.

| 검사 | 명령 또는 증거 | 결과 |
| --- | --- | --- |
| 대상 범위의 후속 작업/인증 회귀 테스트 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20초에 11개 통과; 경고 없음 |
| 유지된 Module 03 Python 테스트 모음 | 동일한 경고 플래그와 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72초에 47개 통과; 실제 SDK stdio/HTTP, 직접 제공업체 경계 모의 처리, 경고 없음 |
| 수집, 종속성, 구문 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47개 수집; 요구사항 오류 없음; 종료 코드 0 |
| 테스트 모음 선택 및 레지스트리 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51개 통과; 실행 가능한 테스트 모음 루트 30개 선택; 폐기된 샘플 루트 없음 |
| 기존의 현재 MRTR 대체 항목 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 종료 코드 0; `Protocol: 2026-07-28 complete`, 도구 7개, 리소스/프롬프트 결과, `beginner brief about weather`, 관찰 사항 3개 |
| Inspector, 테스트 전용 픽스처 | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; 다음을 사용해 반복 `--method tools/call --tool-name list_records` | 목록 표시 `record` 및 `list_records`; 빈 목록 반환, `isError: false`; 종료 코드 0 |
| Inspector, 유지된 MRTR 서버 | 동일한 `tools/list` 명령을 사용해 `05-AdvancedTopics/samples/advanced_server.py` | 현재 도구 7개; 종료 코드 0. 대화형 요청 기능은 SDK 클라이언트/테스트에서 실행했으며, 이 CLI 호출에서는 실행하지 않았습니다 |
| 영어 로컬 링크 및 앵커 전체 | 읽기 전용 `md_link_audit.py --english` 계층 1 세션에서 가져온 결과이며, 이 세션에 JSON 보고서가 있음 | 영어 Markdown 파일 177개, 로컬 링크 1,696개, 대상 누락 0개, 잘못된 앵커 0개; 외부 링크 1,061개는 가져오지 않음 |
| 저장소 전체의 로컬 대상 | 코디네이터의 인라인/참조 PowerShell 감사 결과, 삭제 항목 스테이징 후 | Markdown 파일 8,372개, 로컬 대상 후보 36,370개, 영어 누락 0개; 생성된 번역에서 2,468개 누락 |
| 보호 대상 파일 및 삭제 항목 | `git diff --cached --exit-code` 번역, 번역된 이미지, what's-changed 강의 및 두 개의 Module 05 대체 강의에 대한 확인; 삭제된 모든 경로의 파일 시스템 존재 여부 확인 | 보호 대상 콘텐츠는 변경되지 않았고, 삭제 대상은 존재하지 않음 |

유지된 적용 범위: 중간 `input_required` 및 완료된 결과, 검색,
캐시 힌트, 지원되지 않는 버전 오류, 요청 기능 누락,
변조된/만료된 상태, 변경된 인수, 잘못된 도구 재사용, 인증된
주체 바인딩, 승인된/거부된/취소된 입력 및 동일한 재생 요청.
이제 원시 인증 재시도에는 새로운 JSON-RPC ID를 사용합니다. 기존의 부정
제거된 헤더에 대한 와이어 어설션/메서드는 그대로 유지됩니다.

### 제거 작업의 남은 제한 사항

- **Markdown 린트는 깨끗하지 않음.** 기본 `markdownlint-cli2` 변경된 Markdown 파일 10개에서
  계층 1 기준선의 747건에 비해 757건의 문제를 보고합니다.
  추가된 줄에는 MD013 (80자 줄 길이) 만 나타나며, 주로
  필수 목록/증거 표에 해당합니다. 줄 길이 외의 새로운 규칙 위반은 없습니다.
  저장소는 적절한 길이를 권장할 뿐, 엄격한 제한을 두지는 않습니다. 기존
  형식은 제거 계층 작업의 일환으로 다시 작성하지 않았습니다.
- **정확한 로컬 종속성 집합: 미검증.** 구성된 패키지 프록시에서는 OpenAI를
  3.60.0까지만 제공하므로, 변경하지 않은
  `openai==3.61.0` 요구사항을 설치하면 실패합니다. PyPI에 직접 연결해도 TLS 핸드셰이크가 실패합니다
  `files.pythonhosted.org`. 47개 테스트 실행에서는 진단용 OpenAI 3.60.0을 사용했습니다.
  정확한 제공업체 고정 버전임을 입증하지는 않습니다. 안전하지 않은 TLS 재정의,
  공유 시스템 설정 변경 또는 저장소 버전 고정 변경은 사용하지 않았습니다.
- **생성된 번역은 재생성이 필요함.** 누락된 로컬 대상 2,468개는
  기준선의 대상 2,413개와 **새로 발생한 오래된 링크 55개로 구성됩니다**:
  `translations/<language>/03-GettingStarted/02-client/README.md` 여전히 링크합니다
  대상 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  영어 클라이언트 소스는 이제 실행 가능한 솔루션을 가리킵니다. 다음을 재생성하세요
  55개의 대응 항목을 모두 재생성하고, 수작업으로 편집하거나 잘못된 코드 대체 항목을 남겨 두지 마세요.
- **링크 범위.** 저장소 전체의 정규식 감사는 외부 링크 후보 54,491개를 가져오지 않으며
  앵커가 포함된 후보 981개도 검증하지 않습니다.
  별도의 영어 감사는 로컬 Markdown 앵커를 검증하지만, 모든
  번역 앵커나 완전히 렌더링된 사이트를 검증하지는 않습니다. 후보 수는
  인라인 코드의 오탐을 더 이른 단계에서 걸러내므로 초기 감사와 다릅니다.
  이는 영어 로컬 참조의 끊어진 링크가 0개라는 뜻이지, 저장소 전체에서 0개라는 뜻은 아닙니다.
- **변경되지 않은 샘플 런타임.** Rust, Java 및 C# 는 로컬에서 실행하지 않았습니다.
  해당 SDK가 설치되어 있지 않으며 소스 코드도 변경하지 않았습니다.
  실제 제공업체 호출 및 클라우드 인증은 <strong>미검증</strong> 자격 증명이
  없으면 확인할 수 없습니다. 새 픽스처는 테스트 전용이며 배포 가능한 새 강의가 아닙니다.
- **문자 그대로의 zero-grep은 의도적으로 주장하지 않습니다.** 삭제된 기능을 가리키는 단어는
  부정 테스트, 과거 기록, 지원 중단 설명,
  보호된 변경 사항 안내 강의, 변경 불가 번역문, Apps
  도구 이름에 남아 있습니다. 활성 lesson-14 Sampling 구현은 삭제했습니다. 이름을
  0건이라는 수치를 만들기 위해 감추지는 않았습니다.

### 레이어 2 재생성을 위한 영어 소스

아래에 나열된 생성 언어로 변경된 영어 소스를 다시 생성하세요
번역 파일을 직접 수정하지 마세요:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

삭제된 소스의 오래된 생성 대응 파일을 번역 워크플로를 통해
조정하거나 제거하세요:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

이 작업 보고서와 Markdown이 아닌 픽스처/구성/테스트 파일은
번역 재생성을 할 필요가 없습니다. 기존 생성 링크는 해당 워크플로가 실행될 때까지 오래된 상태로 남아도 됩니다.
이 PR에서는 이를 수정된 것처럼 위장하지 않습니다.

### 번역 정리 요청: 차단됨

후속 요청에서 오래된 번역을 삭제해 달라고 했습니다. 추적 경로를 확인한 결과
발견했습니다 **실제로 고아 상태인 번역 파일 165개를**: 위의 삭제된 영어 README 경로 세 개는 각각
55개 생성 언어 모두에 대응 파일이 있습니다.
번역된 lesson-14 루트 README 55개에는 여전히 영어 소스가 있으며 (현재
대체 안내문을 가리킵니다)또한 오래된 Rust 링크가 들어 있는 클라이언트 강의 55개도 마찬가지입니다. 이 110개 파일은 파일 전체를 삭제하는 대신 다시 생성해야 합니다.
110개 파일은 파일 전체를 삭제하는 대신 다시 생성해야 합니다.

문서화된 Co-op Translator 워크플로는 이 브랜치에 없습니다:
`.github/workflows/` 에는 다음만 포함되어 있습니다 `samples-ci.yml`. 저장소의 현재
워크플로 목록에도 번역/정리 워크플로가 없습니다. 따라서
자동 정리를 실행할 수 없었습니다. 생성 파일을 수동으로 수정하거나
삭제 스크립트로 우회하지 않았습니다. 저장소 유지관리자는
고아 파일 165개를 조정하고 영향을 받은 소스를 다시 생성할 수 있도록 승인된 번역 프로세스를 복원해야 합니다.
이 PR은 해당 작업이 이루어졌다고 주장하지 않습니다.

## 레이어 3 결과 (기능 PR)

날짜: 2026-12-04. 새 샘플은 첫 지원 버전 하한으로 다운그레이드하는 대신 기존 저장소 대상 버전을 사용합니다.
생성된 번역은 수정하지 않습니다.

### 상태 비저장 코어 샘플

추가했습니다 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python을 사용하는
TypeScript 및 C# 서버와 SDK 클라이언트입니다. 독립적인 HTTP 리스너 두 개가 제한된 인프로세스 저장소를 공유하고, 세 번째 리스너는 라운드 로빈 방식으로 전달합니다.
이를 통해 리스너 간 핸들을 입증하지만, 별도 프로세스의 영속 저장소를 입증하지는 않습니다.
모든 리스너는 루프백 전용입니다. 교육용 공개 자격 증명은 실제 인증 정보가 아니며,
인증도 아니고,
는 소유자를 제공하지 않습니다. `clientInfo` 구현

| 새 버전 고정 | 빌드 | 실행 근거/Inspector 2.17.0, 최신 STDIO | Python |
| --- | --- | --- | --- |
| mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Python 3.13.17에서 테스트 5개가 통과했습니다. | ; 로컬 httpx2는 2.16.2였으므로 정확한 버전 고정 HTTP 검증은 `-W error`검증되지 않음 <strong>이며</strong> | `tools/list` 동일한 진단 환경에서 통과했습니다 `tools/call create_basket` TypeScript |
| 모듈식 클라이언트 | 서버/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3/; Node 26.14.0에서 테스트 5개가 통과했습니다 | `npm run build`그리고 | `tools/list` 통과했습니다 `tools/call create_basket` C |
| ModelContextProtocol# | AspNetCore 2.4.0; net10.0 / SDK 10.0.404 빌드: 경고 0개 | 오류 0개; 테스트 5개 통과/그리고 | `tools/list` 통과했습니다 `tools/call create_basket` 명령은 각 언어 README에 있습니다. 공통 표준 라이브러리 테스트 드라이버는 |

실제 SDK 구현을 실행하고 실제 SDK 클라이언트 HTTP
트래픽을 기록합니다. 검색, 모든 요청의 메타데이터, 일치하는 라우팅
헤더,
, 비공개 `complete`TTL이 0인 도구 목록 힌트, 안정적인 도구 순서,/지원되지 않는 버전
, 메타데이터 누락 (`-32022`), 이름이 지정된 헤더 (`-32602`)불일치
, 복제본 간 연속 요청, 잘못된 소유자 거부, 허용되지 않은 (`-32020`)문서 키, 멱등 추가, 로컬 HTTP 경계 거부를 검증합니다.
새 STDIO 프로세스를 사용해 시작 버전 거부를 별도로 테스트합니다.
검토 결과, 테스트 레코더의

헤더 정규화로 가려진 TypeScript 게이트웨이 버그가 발견되었습니다. 직접 청크 요청을 보내 수정 전 HTTP 500을 재현했습니다.
게이트웨이는 이제 전달 전에 수신한
헤더를 `Transfer-Encoding` 함께 제거하고, 버퍼링한 본문을
으로 전달합니다. `Content-Length` 공유된 복제본 간 테스트는 레코더를 거치지 않고 세 게이트웨이에 직접 실제 청크 생성 및 연속 요청을 보냅니다. `fetch`.
Python의 정확한 버전 고정 복원은 설정된 프록시가 httpx2 2.16.2까지만 제공해 실패했습니다. PyPI에 보안 연결로 재시도해 2.17.0을 찾았지만 files.pythonhosted.org와의 TLS 핸드셰이크에 실패했습니다.
버전 고정을 낮추지 않았고 TLS 검증도 비활성화하지 않았습니다. 아래에 기록된 대로 이후 정확한 버전 고정 CI가 통과했습니다. Inspector의 C

종료 로그에는
자동 구독 취소가 포함됩니다. 명령은 종료 코드 0으로 끝납니다.
이는 지원 중단 경고도 아니고 구독 강의 테스트도 아닙니다.
다중 왕복 샘플# 추가했습니다
동일한 세
언어에서 동일한 SDK

### 및 런타임 버전 고정을 사용합니다. 읽기 전용

도구는 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 민감하지 않은 스타일 선택을 요청합니다. Python
과 TypeScript는 명시적으로 재시도하고,/C `preview_note` 는 SDK 입력 핸들러를 사용합니다. 모든 클라이언트는 결정을 기다립니다.
구현/상태 보호 및 기능 처리
빌드# 실행 근거

| Inspector 2.17.0 | Python | SDK/, 임의 키, 호출자 | 요청 바인딩, 10분 TTL; 명시적 양식 기능 게이트 |
| --- | --- | --- | --- |
| 테스트 5개가 통과했습니다. | ; 로컬 httpx2 2.16.2로 인해 정확한 2.17.0 검증은 `RequestStateSecurity`검증되지 않음/최신 STDIO 검색 및 | 통과 `-W error`TypeScript **SDK 서명 코덱, 임의 키, 호출자** | 메서드 바인딩, 검사된 도구 `tools/list` 주제, TTL; SDK가 각각의 새 입력 요청을 게이트합니다 |
| 빌드 통과; 테스트 5개 통과 | 최신 STDIO 검색 및/통과/C | 임시 시간 제한 데이터 보호, 호출자 | 메서드 `tools/list` 도구 |
| 주제 바인딩; 명시적 기능 예외# | 빌드: 경고 0개/오류 0개; 테스트 5개 통과/최신 STDIO 검색 및/통과 | 커버리지에는 원시/및 | 결과, 누락된 `tools/list` URL 전용 |

양식 기능, 재요청 기능 검사, 수락 `input_required` 거부 `complete` 취소, 잘못된/스타일, 답변 누락, 수정된 상태, 만료, 다른 호출자
주제, 그리고/읽기 전용 미리 보기의 안전한 재실행이 포함됩니다. 실제 SDK 클라이언트를 STDIO와 HTTP를 통해 테스트하며, 거부/취소
인식되지 않은 입력도 포함합니다. 기록된 HTTP/트래픽은 새 재시도 ID, 정확한 상태 에코, 변경되지 않은 인수,
, 양식 기능, 메타데이터 및 라우팅 헤더를 입증합니다.
Inspector 실행은 대화형 완료가 아니라 검색만/입증합니다/합니다.
Python과 C
`inputResponses`는 모든 도구 호출에서 양식 기능 누락을 거부합니다. TypeScript
는 새 입력 요청을 게이트합니다. 기존 답변 뒤에 오는 완전한 결과에는 **추가 입력 기능 검사가 필요하지 않습니다. 어떤 언어도 상태 무결성을** 일회성 사용 강제로 취급하지 않습니다. TypeScript 토큰은 서명되며 암호화되지는 않습니다. 모든 키는

프로세스 내에만 존재합니다. 프로덕션 ID, 영속 논스 저장소, 분산# 키 서비스 또는 외부 제공자를 테스트했다고 주장하지 않습니다.
남은 격차와 검증 범위
P1 구현과 주요 언어 간 동등성이 갖춰져 있습니다. Python의 정확한
의존성 실행은 SDK 격차가 아니라 로컬 환경의 차단 요인이었습니다.
이후 두 새 Python 샘플의 정확한 버전 고정 Linux CI가 통과했습니다.
레이어 2의 Linux CI에서는 별도로 mcp 2.3.0을 설치하고 공유 테스트 47개를 통과했습니다

### run 47383895934

- 이는 새 샘플이나 httpx2 2.17.0의 근거가 아닙니다.
  P2 구독, Tasks, OpenTelemetry 전파, 고급 JSON Schema
  연습, 캐시 적중 격리 및 추가 Apps
  인증 언어 간 동등성은
  ([추후로 미뤘습니다. 기존 TypeScript Apps](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  및 CIMD 예제는 중복해서 만들지 않았습니다.
- Java 2.2의 최신 클라이언트 확장 제한은 별도로
  확인된 릴리스 노트 격차로 남아 있습니다. 지원되지 않는 SDK에 관한 새로운 주장은 추론하지 않았습니다./두 샘플군은 기존 샘플 CI 메커니즘에 등록되어 있습니다. 공유
  드라이버 변경으로 여섯 샘플 전체를 선택하고, 강의별 테스트는/해당하는 세 언어 변형을 선택합니다. 선택기 테스트 모음은 53개 테스트를 통과합니다.
  새 README 8개 모두 MD013을 비활성화한 상태에서 markdownlint-cli2 0.24.2 검사를 통과합니다.
  이 저장소는 엄격한 줄 길이 제한을 적용하지 않습니다. 의존성
- 문서는 검사 대상에서 제외됩니다.
  영어 로컬 대상과 제목 조각은 외부 URL 및 생성 번역과 별도로 검사합니다. 스테이징된 소스 감사에서는
  영어 파일 185개와 로컬 링크 1,748개를 검사했습니다. 대상 누락 0개, 잘못된
- 조각 0개였습니다. 외부 링크 1,087개는 가져오지 않았습니다. 외부 HTTP 이용 가능성과
  생성 번역 수정은 여기서
  `node_modules` 검증되지 않았습니다
- . 레이어 2 정리
  차단 요인은 여전히 적용됩니다. 저장소 전체에 깨진 링크가 0개라고 주장하지 않습니다.
  반복되는 추적 파일 패턴 검사에서는 여전히 과거 설명,
  부정 테스트, 기존 호환성 콘텐츠 및 생성 번역이 발견됩니다.
  새 서버는 삭제된 작업을 구현하지 않으며 공유 드라이버의 **부재 확인은 의도된 것입니다. 과거 목록을 지워** 문자 그대로 검색 결과가 0건이 되도록 꾸미지는 않았습니다.
  보안 후속 조치
- 열린 이슈를 분류한 결과, 보안 결함을 보고한 일반 공개 이슈는 없었습니다.
  Dependabot 경고 1599
  1601은
  Python의
  모델 클라이언트 및 범위 지정 인증 솔루션에서 취약점을 식별합니다. 별도 커밋에서 두 솔루션을 모두 1.2.2로 고정했습니다.

### 이는 다음 취약점이 수정된 첫 릴리스입니다

GHSA-mf9w-mj56-hr94
CVE-2026-28684/모델 클라이언트 및 인증에 대한 집중 테스트 6개는 경고를 오류로 처리한 상태에서 통과했습니다. `python-dotenv==1.2.1` 이 샘플은 dotenv 파일을 불러옵니다. 권고 대상의 영향을 받는 재작성 API를 사용하는 것은 확인되지 않았으므로
샘플 악용 가능성을 주장하지 않습니다.
실시간 GitHub 확인 결과 1599
[1601은 이 수정 사항이 기본 / 브랜치에 적용되고 재검사될 때까지 여전히 열려 있습니다. 경고 1602](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
1603은 lesson-14/삭제가 main에 반영된 뒤 해결되었습니다. 1310은 이미 해결되었습니다. 경고를 수동으로 해제하지 않았습니다.
최종 npm 복원 과정에서 두 새 TypeScript 잠금 파일에 있는 두 개의 전이적
권고도 드러났습니다.

심각 등급/GHSA-ghv9-86vm-4v8m
및 높음 등급/GHSA-m6qr-m48x-3xhh
두 권고 모두 확인된 7.0.6에 영향을 주며 7.1.0에서 수정되었습니다. 샘플 클라이언트는 임의 명령을 허용하는 대신 고정된 실행 파일을

실행합니다. 이 의존성 발견은 샘플에서 악용이 입증되었다는 주장이 아닙니다. `cross-spawn` 설정된 npm 미러에는 7.1.0이 없고 npm 레지스트리 직접 연결의 TLS도 실패했습니다.
기존 lesson-3.05 규칙에 따라 두 새 매니페스트는 이제
[변경 불가능한 커밋의 업스트림 7.1.0 릴리스 아카이브를 오버라이드로 사용합니다](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
. 주석이 달린 릴리스 태그는 [GitHub를 통해 확인했지만 해당 태그는 GPG 검증되지 않았습니다. npm이 잠금 항목과](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
SHA-512 무결성 값을 생성했고,
아카이브를 검증했습니다.
각 샘플에서 7.1.0만 보고합니다. 두 빌드와 TypeScript 테스트 10개 모두

다시 통과했습니다. MCP SDK 버전 고정은 변경되지 않았습니다.
이후
`cross-spawn` 설정된 감사
`515dc55a97592a3d96745b8ed47d084baff00f1f`프록시에서 HTTP 429를 반환하며 실패했습니다. 속도 제한이 발생한 뒤 두 번째 샘플의 중복 감사는 시도하지 않았습니다.
따라서 새 전체 npm 감사 결과는
검증되지 않았으며 `npm ci` 취약점이 0개라는 주장이 아닙니다. 두 가지 특정 권고 범위와 수정된 업스트림 버전은 `npm ls cross-spawn`
GitHub를 통해 독립적으로 검증했습니다.
기능 PR을 연 뒤의 CI 근거

Run 47389520063 `npm audit --json` 별도의 cross-spawn 후속 조치 전에 리비전에서 성공적으로 완료되었습니다
. 새 샘플 작업 6개가 모두 통과했습니다.
Python 상태 비저장 작업은 <strong>설치하고</strong>, 통과했습니다
5개 테스트를 5.978초에 실행했습니다. MRTR 작업은
동일한 정확한 버전을 설치하고

### 5개 테스트를 9.536초에 통과했습니다. 이를 통해 로컬 미러의 제한을 감추지 않으면서 변경되지 않은 Python 소스의 정확한 버전 고정 실행을

[확인했습니다.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
공유 Python 작업은 `271314b463f09e460101b68ab10130c1373491f5`,
dotenv 1.2.2를 설치하고 테스트 47개를 통과했습니다.
이후의 의존성 전용 TypeScript 변경 사항은 로컬에서 다시 빌드하고 테스트했습니다. `145239511138` 이전 CI 실행은 최종 잠금 파일에 대한 근거가 아닙니다. `httpx2==2.17.0` 레이어 3 재생성을 위한 영어 소스
각 샘플의 실행 명령은 README에 있습니다. `145239511018` 테스트 드라이버는 실제 SDK 구현을 실행합니다.
생성된 번역은 수정하지 않았습니다.
샘플 테스트 결과는 해당 환경에서 통과했습니다.
외부 링크는 가져오지 않았습니다. `145239515462` 문서화된 번역 워크플로를 복원해야 합니다.
이전 번역 파일을 수동으로 수정하지 않았습니다.
정확한 버전 고정 검증은 CI에서 수행했습니다.

### 레이어 3 재생성을 위한 영어 소스

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

작업 보고서와 코드/구성/테스트 파일은 번역할 필요가 없습니다.
제거 계층은 PR 1353을 통해 이미 병합되었습니다. 기능 PR은 main을 대상으로 합니다
리베이스하거나 해당 삭제 내용을 다시 포함하지 않습니다.

## PR 분리 및 번역 재생성

1. `chore(samples): migrate to MCP spec 2026-07-28`: 이 인벤토리, 잔여
   마이그레이션, 종속 테스트/문서 및 실제 검증 증거입니다.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: 승인된 범위의
   제거, 대체 관련 참고 사항, 링크 및 테스트 스위트 등록 항목; 이유를 나열하세요.
3. `feat(samples): add MCP 2026-07-28 samples`: P1 샘플을 먼저 처리하고,
   새 샘플마다 커밋 하나씩 추가하며, 실행 가능한 언어별 동등성을 확인한 다음, 지원 및 검증된 경우에만 P2를 처리합니다.

각 PR에는 해당 표, 실제 버전 변경 사항 ((해당하는 경우)
고정 버전이 이미 일치하면 "없음"), 실행 증거, 미해결 격차 및
번역 재생성이 필요한 정확한 영어 파일 목록을 포함해야 합니다.
이후 PR은 앞선 계층에 의존합니다. 앞선
제거 계층이 검토되기 전에 새 콘텐츠를 병합하지 마세요. 어떤 PR도 자동으로 병합하지 마세요.

1계층의 실제 영어 원본 목록은 다음에 있습니다:
[1계층 결과](#english-files-needing-translation-regeneration); 2계층의
목록은 다음에 있습니다: [2계층 결과](#english-sources-for-layer-2-regeneration).
3계층에는 자체 `git diff --name-only` 목록을 추가해야 합니다. 이에 대응하는 생성 대상
언어는 다음과 같습니다: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

이 스냅샷보다 앞선 영어 마이그레이션도 재생성이 필요할 수 있습니다:
일치하는 번역 2,896개에 여전히 프로토콜 용어가 포함되어 있습니다. 이 수치는
인벤토리상의 확인 표시일 뿐, 해당 번역이 모두 잘못되었다는 증거는 아닙니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->