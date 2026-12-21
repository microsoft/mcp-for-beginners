# 상태 비저장 요청과 명시적 핸들

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

서버 A에서 장바구니를 만든 다음 서버 B에서 문서를 추가합니다. 단순한
라운드 로빈 게이트웨이는 고정 라우팅 없이 요청을 번갈아 전달합니다. 장바구니는
프로토콜 세션이 아니라 애플리케이션 데이터입니다.

## 학습 목표

- STDIO를 통해 서버를 검색하고 지원되는 프로토콜 개정 버전을 선택합니다.
- 독립적인 요청 메타데이터와 이에 대응하는 HTTP 라우팅 헤더를 전송합니다.
- 서버가 발급한 핸들을 호출 간에 전달하고 사용할 때마다 권한을 확인합니다.
- Roots를 허용 목록에 있는 문서 인수로 대체합니다.
- 전송 과정에서 `resultType`, 비공개 캐시 힌트, 버전 오류를 확인합니다.

## 필수 조건

다음을 완료하세요: [첫 번째 서버](../01-first-server/README.md) 및
[첫 번째 클라이언트](../02-client/README.md). 로컬 구현 하나를 선택하세요:

| 언어 | 런타임 | 고정된 SDK 버전 | 안내 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 솔루션](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 모듈형 패키지 2.4.0; Node 어댑터 2.1.2 | [TypeScript 솔루션](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` 및 ASP.NET Core 통합 2.4.1 | [C# 솔루션](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (최신 API) | [Java 솔루션](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Rust 솔루션](solution/rust/README.md) |

클라우드 리소스, 모델 API 또는 비공개 자격 증명은 필요하지 않습니다. 지원되는 첫 번째 안정 SDK 릴리스는
다음에 문서화되어 있습니다:
[지원 기준 버전 표](../../working/mcp-2026-07-28-migration.md#sdk-support).
이 샘플은 해당 기준 버전으로 낮추는 대신 저장소의 최신 대상 버전을 고정합니다.
다섯 서버 모두 동일한 `test_protocol.py` 및
`test_transcript.py` 와이어 검사를 통과합니다. Java 및 Rust 포트는 핵심
교환만 다룹니다. 검색, 요청별 `_meta`, `-32022`, 순서가 있는 `tools/list`,
교환, 그리고 장바구니 핸들이 여기에 해당합니다. 다루지 않는 내용은 각 README에 나와 있습니다.

## 실습 실행

선택한 솔루션 폴더에서 설정 명령을 따르세요. 먼저 클라이언트를 실행합니다.
클라이언트가 실제 STDIO 서버를 시작하고 검색을 확인하므로 패키지 버전 고정만으로 호환성이 입증된다고 가정하지 않습니다. HTTP 모드에서는 한 터미널에서 서버를 시작하고
다른 터미널에서 클라이언트를 실행하세요.
다른 터미널에서 다음을 사용해 클라이언트를 실행합니다: `--url http://127.0.0.1:8017/mcp` 에서

HTTP 프로그램은 하나의 프로세스에서 독립적인 MCP 리스너 두 개와 게이트웨이를 시작합니다.
두 리스너는 크기가 제한된 애플리케이션 저장소를 공유합니다. 다음과 같이 출력됩니다:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

클라이언트는 장바구니를 만들고 예측 불가능한 `basket_id` 을 전달합니다
`add_document` 에 `document: "guide"`를 포함하는 출력이 나옵니다 `guide`; Python은 또한
을 출력합니다 `Created on A; continued on B` (순서를 뒤바꿔도 됩니다).
프로토콜 테스트는 모든 언어에서 생성과 후속 요청이 서로 다른 복제본에 도달하는지 확인합니다.
이 동작을 확인합니다.

각 HTTP 요청에는 `Mcp-Method`, `MCP-Protocol-Version`이 포함되고,
`tools/call`, `Mcp-Name`의 경우에도 포함됩니다. 게이트웨이는 이 헤더를 보존하고 SDK는
헤더와 JSON-RPC 엔벨로프의 값이 일치하는지 확인합니다. 메타데이터에는 프로토콜 버전, 클라이언트 기능, 클라이언트 정보가 포함됩니다. 각
요청에는 <strong>모두</strong> 이 정보가 포함됩니다.

## 중요한 경계

> [!WARNING]
> 공개 문자열 `Bearer local-alice` 및 `Bearer local-bob` 은 교육용
> 식별자이지 실제 서비스용 인증 수단이 아닙니다. 이를 아는 로컬 사용자는 누구나 어느 쪽이든 사칭할 수 있습니다. 모든 리스너는 루프백 주소에 바인딩되고 Host를 제한하며,
> Origin 헤더만 허용합니다.
> 에 해당하는 `http` 또는 `localhost` 에 대한 Origin 헤더입니다. `127.0.0.1`.
> 비어 있거나 형식이 잘못된 Origin 및 그 밖의 Origin은 거부됩니다. 이 엔드포인트를 외부에 노출하거나 터널링하지 마세요.
> 이 엔드포인트를 외부에 노출하지 마세요.

STDIO 프로세스 경계는 고정된 ID를 제공합니다: `local-process`.
도구 인수도 `clientInfo` 도 ID를 설정하지 않습니다. 알 수 없는
HTTP 교육용 자격 증명은 SDK 핸들러에 도달하기 전에 거부됩니다.

장바구니는 생성자에게 속하고 5분 후 만료되며, 허용 목록에 있는 문서 키만 포함합니다. 다른 ID는 이를 사용할 수 없습니다. 다음을
다른 사람의 장바구니를 여는 열쇠가 아니라 수령 확인표라고 생각하세요. 이는
`basket_id` 서버에 어떤 장바구니를 말하는지 알려 줄 뿐, 사용할 권한이 있음을 증명하지는 않습니다. 서버는 모든 호출에서 호출자의 ID가 장바구니 소유자의 ID와 일치하는지 확인합니다.
열 수 있는 경로가 아닙니다. 알 수 없는 키일 뿐입니다. 항목을 반복해서 추가해도
중복 항목은 생기지 않습니다. 저장소에는 활성 장바구니를 최대 100개까지 보관하며 재시작하면 사라집니다.
`../private.txt`
은 추가할 경로가 아니라 알 수 없는 키입니다. 항목을 반복해 추가해도 중복 항목이 생기지 않습니다. 저장소에는 활성 장바구니를 최대 100개까지 보관하며 재시작하면 사라집니다.
저장소에는 활성 장바구니를 최대 100개까지 보관하며 재시작하면 사라집니다.

이 예제는 **분산형 영속성** 을 보여 주는 예제가 아닙니다. 별도의 프로세스를 사용하려면 원자적인 권한 확인과 업데이트를 지원하는 공유 데이터베이스가 필요합니다. 핸들 생성은 멱등적이지 않으므로 응답이 불확실할 때 무작정 재시도하지 마세요.
핸들 생성은 멱등적이지 않습니다. 응답이 불확실할 때 이를 무작정 재시도하지 마세요.
응답이 불확실할 때 핸들 생성을 무작정 재시도하지 마세요.

## 호환성, 캐싱 및 오류 확인

일반 결과에는 `resultType: "complete"`가 포함됩니다. 검색/목록 결과는
SDK 캐시 힌트를 보여 줍니다. 이 실습에서는 도구 목록을 `ttlMs: 0`,
`cacheScope: "private"`로 유지합니다. 캐시를 구현하거나 캐시 적중
격리를 보장하지는 않습니다. 메서드 이름이 같다는 이유만으로 호출자별 캐시 데이터를 공유하지 마세요.
호출자별 캐시 데이터는 공유하지 마세요.

테스트는 새 STDIO 프로세스에서 지원되지 않는 개정 버전을 보내고
`-32022`을 예상한 다음, 버전 거부 후 유효한 HTTP 요청을 보냅니다.
또한 Python 클라이언트는 이 읽기 전용 복구를 직접 보여 줍니다.
TypeScript 자동 협상은 다음만 허용합니다: `2026-07-28`; C는# 해당 개정 버전을 고정합니다.
어느 쪽도 이전 핸드셰이크로 조용히 대체하지 않습니다.

동일한 테스트는 도구 순서의 안정성, 메타데이터 누락 (`-32602`),
및 이름이 지정된 헤더 불일치 (`-32020`)도 확인합니다. 또한 비공개 소유권, 허용되지 않은 문서
키, 반복 추가, 실제 SDK 클라이언트의 HTTP 메타데이터도 검사합니다. 투명한 테스트 기록기는 실제 SDK 서버로 전달하므로
모의 MCP 서버로 대체하지 않습니다. 별도의 청크 전송 요청은 기록기 없이 게이트웨이를 직접 통과합니다. 요청을 버퍼링할 때 TypeScript
게이트웨이는 수신한 프레이밍 헤더를 제거하여
다음 홉의 프레임을 구성합니다.
다음 홉의 프레임을 구성합니다. `fetch` 다음 홉의 프레임을 구성합니다.

## Inspector 및 출처 근거

언어별 README의 Inspector 2.18.0 명령을 사용하세요. 최신 모드를 명시적으로 선택하세요.
Inspector의 기본값은 레거시 모드입니다. `tools/list` 에는 다음이 표시되어야 합니다:
`create_basket` 및 `add_document`; `tools/call create_basket` 핸들을 반환합니다.
Inspector 명령은 새 STDIO 프로세스를 시작하므로 별도의 CLI 호출 사이에는 핸들이 유지되지 않습니다.
이 흐름에는 SDK 클라이언트나 테스트를 사용하세요.

근거로 삼은 API 출처:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` 및
  `src/mcp/server/mcpserver/server.py`
  ([릴리스](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([소스](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([소스](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

다음 항목도 참조하세요: [버전 관리 규칙](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
및 [지원 중단 기능 레지스트리](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
기록된 실행 및 제한 사항은 다음에 있습니다: [마이그레이션 보고서](../../working/mcp-2026-07-28-migration.md).

## 다음 단계

다음 내용으로 이어가세요: [여러 차례 왕복하는 사용자 입력](../18-multi-round-trip/README.md),
또는 다음으로 [모듈 학습 경로](../README.md#your-learning-path)돌아가거나
[공급자 직접 클라이언트](../03-llm-client/README.md) 를 살펴보고 모델과 통합하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->