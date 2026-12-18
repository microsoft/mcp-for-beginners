# TypeScript의 상태 비저장 코어

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

최신 협상, 호출별 메타데이터, 명시적 핸들, 라운드 로빈
라우팅을 다룹니다. 실행하기 전에 [강의와 로컬 전용 ID 경고를 읽으세요](../../README.md)
HTTP 모드를 실행하기 전에 확인하세요.

## 사전 요구 사항 및 설정

표준 라이브러리 테스트 실행기에는 Node.js 26.14.0과 Python 3.13.17을 사용하세요.
이 디렉터리에서:

```powershell
npm ci
npm run build
```

모듈식 클라이언트/서버/코어 패키지는 2.4.0으로 고정되어 있고, Node 어댑터는
2.1.2, Zod는 4.6.7, TypeScript는 6.0.3으로 고정되어 있습니다. 모듈식 SDK의 지원 최소 버전은
2.0.0이며, 이 예제는 저장소의 최신 대상 버전을 사용합니다.

해당 `cross-spawn` 재정의 설정은 업스트림 7.1.1 릴리스 커밋으로 고정합니다
`f408280b07671b1c24d22c7282259016da80403a`, 저장소의 관례에 따라
패치된 Windows 프로세스 생성 종속성을 지정합니다. npm은
잠금 파일의 아카이브 무결성을 검증하므로 TLS 우회가 필요하지 않습니다.

## 실행

```powershell
npm run client
```

클라이언트는 최신 기능만 지원하는 자동 협상을 사용해 실제 STDIO 서버를 탐색합니다.
탐색 결과와 두 도구의 이름, 그리고 다음을 포함한 결과가 표시되어야 합니다 `guide`.

HTTP의 경우 이 서버를 실행 상태로 유지하세요:

```powershell
npm start -- --http
```

다른 터미널에서:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

다음이 표시되어야 합니다 `guide` 결과에 포함됩니다. 테스트는 반환된 복제본이 생성 시 복제본과 다른지 확인합니다
Ctrl+C를 눌러 서버를 중지하세요.

## 검증

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

에서 테스트 5개가 모두 통과하고 `test_protocol.py`에서 테스트 1개가 통과하며
공유 `test_transcript.py`에서 테스트 2개가 나열되어야 합니다. 테스트는
각자의 서버를 시작하고 중지합니다. API 출처와 증거의 한계는 다음에 설명되어 있습니다 [강의](../../README.md#inspector-and-source-provenance).

## 서버가 STDIO 전송 계층을 래핑하는 이유

사양에 따르면 서버는 <strong>반드시</strong> 자신이 지원하지 않는 프로토콜 버전의 요청에 대해
다음과 같이 응답해야 하며 `UnsupportedProtocolVersionError` (`-32022`), 또한
각 요청을 독립적으로 수락하거나 거부한다고 명시합니다
([프로토콜 버전 협상](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0의 `serveStdio` 은 연결이 열릴 때만 버전을 확인합니다.
최초의 최신 요청 이후에는 후속 요청을 확인 없이 전달합니다.

`server.ts` 따라서 작은 `VersionCheckedStdio` 전송 계층을
`serveStdio`에 전달합니다. 다음을 반환합니다 `-32022` 지원되지 않는 버전을 명시한 모든 요청에 대해
버전과 그 밖의 모든 요청을 전달합니다. 공유 트랜스크립트의
`unsupported-version` 단계는 이것 없이는 실패합니다. HTTP 핸들러는 모든
요청을 이미 확인하므로 래퍼가 필요하지 않습니다. 자세한 내용은
[TypeScript 마이그레이션 카드](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
에서 확인할 수 있습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->