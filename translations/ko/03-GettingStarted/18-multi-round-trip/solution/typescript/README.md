# TypeScript에서 여러 차례 왕복하는 입력

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

형식이 지정된 elicitation 헬퍼, 서명된 상태, 명시적 사용자 입력, 그리고 새 ID로 재시도하는 방법을 알아봅니다.
다음을 읽어 보세요: [ID와 재생의 경계](../../README.md#protect-continuation-state).

## 사전 요구 사항 및 설정

표준 라이브러리 테스트 실행기에는 Node.js 26.14.0과 Python 3.13.17을 사용합니다.
이 디렉터리에서:

```powershell
npm ci
npm run build
```

모듈형 클라이언트/서버/코어 패키지는 2.4.0으로 고정되어 있으며, Node 어댑터는
2.1.2, Zod는 4.6.7, TypeScript는 6.0.3입니다. 모듈형 SDK의 최소 지원 버전은
2.0.0입니다. 이 샘플에서는 저장소의 더 높은 버전을 대상으로 합니다.

이 `cross-spawn` 는 업스트림 7.1.1 릴리스 커밋으로 고정합니다
`f408280b07671b1c24d22c7282259016da80403a`, 저장소의 관례를 따릅니다
이는 패치된 Windows 프로세스 생성 종속성에 적용됩니다. npm은
잠금 파일의 아카이브 무결성을 확인하므로 TLS 우회는 필요하지 않습니다.

## 실행

```powershell
npm run client
```

다음 결과를 예상합니다 `input_required: original request has ended`. `brief` 일 때
메시지가 표시되면 입력합니다. 여기서 `complete:` 콘텐츠 배열에는 `brief note about MCP`.
다음으로 반복합니다 `decline` 또는 `cancel`; 메모가 없는 오류 결과를 예상합니다.

HTTP의 경우 이 서버를 실행 상태로 유지합니다:

```powershell
npm start -- --http
```

다른 터미널에서:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

상호작용 방식은 동일합니다. Ctrl+C로 서버를 중지합니다.

## 확인

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

테스트 5개가 모두 통과하고 `preview_note` 도구가 예상됩니다. 테스트는 자체 서버를 시작하고 중지합니다. Inspector는 검색을 확인하고,
SDK 클라이언트 테스트는 전체 왕복을 실행합니다. 자세한 내용은
다음을 참조하세요: [API 소스 및 근거 자료](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->