# TypeScript의 다중 왕복 입력

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

타입이 지정된 elicitation 헬퍼, 서명된 상태, 명시적 사용자 입력, 새 ID로 재시도하는 방법을 알아봅니다.
새 ID를 사용합니다. 다음 내용을 읽어 보세요: [ID 및 재생 경계](../../README.md#protect-continuation-state).

## 사전 요구 사항 및 설정

표준 라이브러리 테스트 실행기에는 Node.js 26.14.0과 Python 3.13.17을 사용합니다.
이 디렉터리에서는 다음과 같습니다:

```powershell
npm ci
npm run build
```

모듈식 클라이언트/서버/핵심 패키지는 2.4.0으로, Node 어댑터는
2.1.2로, Zod는 4.6.7로, TypeScript는 6.0.3으로 고정되어 있습니다. 모듈식 SDK의 최소 지원 버전은
2.0.0이며, 이 예제에서는 저장소의 더 최신 대상 버전을 사용합니다.

해당 `cross-spawn` 재정의는 업스트림 7.1.1 릴리스 커밋을 고정합니다
`f408280b07671b1c24d22c7282259016da80403a`, 저장소의 관례를 따릅니다
패치된 Windows 프로세스 생성 종속 항목에 적용됩니다. npm은
lockfile의 아카이브 무결성을 확인하므로 TLS 우회가 필요하지 않습니다.

## 실행

```powershell
npm run client
```

다음을 확인합니다 `input_required: original request has ended`. 다음을 입력합니다 `brief` 했을 때
메시지가 표시되면 입력합니다. `complete:` content 배열에는 다음이 포함됩니다 `brief note about MCP`.
다음 값으로 반복합니다 `decline` 또는 `cancel`; 메모가 없는 오류 결과가 예상됩니다.

HTTP의 경우 이 서버를 계속 실행해 둡니다:

```powershell
npm start -- --http
```

다른 터미널에서 다음을 실행합니다:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

상호작용은 동일합니다. Ctrl+C를 눌러 서버를 중지합니다.

## 확인

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

테스트 5개가 모두 통과하고 다음 도구가 표시되는지 확인합니다 `preview_note` 테스트는 자체 서버를 시작하고 중지합니다.
Inspector는 검색을 확인하고, SDK 클라이언트 테스트는
전체 왕복을 테스트합니다. 다음을 참조하세요: [API 소스 및 근거](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->