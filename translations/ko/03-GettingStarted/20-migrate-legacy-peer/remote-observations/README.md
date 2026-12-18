# 호스팅 엔드포인트를 관찰하되 해당 버전이라고 단정하지 않기

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 마이그레이션 실습에서는 과정의 7월 동작을 확인합니다. 호스팅 서비스는
별도의 관찰 대상이지 보장된 동작이 아닙니다. 날짜가 표시된 이 캡처는 공개
[Microsoft Learn MCP 엔드포인트가](https://github.com/MicrosoftDocs/mcp) 응답하는 모습을 보여줍니다.
SDK 클라이언트에 응답했습니다. 도구를 호출하지 않았고, 자격 증명을 제공하지 않았으며, 유료
리소스도 사용하지 않았습니다.

## 2026년 12월 5일 관찰

클라이언트: Python 3.13.14, `mcp==2.3.0`, Windows. 엔드포인트:
`https://learn.microsoft.com/api/mcp`.

| UTC 시작 시각 | 모드 및 증거 | 결과 | 확인된 내용 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [최신 필수](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), 하나의 `server/discover` 7월 버전으로 요청 `_meta` | JSON-RPC를 담은 HTTP 200 `-32601`: `Method 'server/discover' is not available.` 클라이언트는 종료 코드 1로 종료되며 다음을 전송하지 않습니다: `initialize`. | 이 프로브로 7월 버전 지원이 확인된 것은 아닙니다. HTTP 요청의 성공만으로 RPC 성공을 의미하지는 않습니다. 오류만으로는 더 오래된 버전을 식별할 수 없습니다. |
| 01:47:56.823829 | [명시적 레거시](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), 별도 연결, `initialize`, `notifications/initialized`그리고 `tools/list` | 핸드셰이크에서 2025-11-25를 요청했으며 서버가 선택한 버전은 **2025-06-18**. 카탈로그 페이지 하나에는 다음 항목이 나열되었습니다: `microsoft_docs_search`, `microsoft_code_sample_search`그리고 `microsoft_docs_fetch`, 다음 커서는 없었습니다. | 캡처된 연결에서는 2025-06-18을 사용했습니다. 도구 목록을 확인했다고 해서 도구 실행, 7월 동작, 구독 알림 전달 또는 확장 지원까지 확인된 것은 아닙니다. |

최신 버전에서의 실패는 이 날짜의 관찰에서 예상되는 미지원 사례이지,
묵시적으로 버전을 낮춰도 된다는 뜻이 아닙니다. 아래의 두 번째 명령은 별도의
명시적 호환성 선택입니다. HTTP 401 또는 403은 인증 실패이지,
이전 프로토콜을 사용한다는 증거가 아닙니다. 관찰기는 성공적인 레거시 관찰로 기록하는 대신
오류를 발생시킵니다.

이는 디코딩된 JSON-RPC 프레임과 HTTP 상태 관찰 결과이지, 패킷
캡처가 아닙니다. `event` 기록은 관찰기 메모입니다. 레거시 SDK는 전송 계층 정리 작업도 시도했으며,
HTTP 405 상태 기록 두 건에는 RPC 메서드가 없고
프로토콜 버전을 식별해 주지 않습니다. 어느 트레이스에도 HTTP 자격 증명,
쿠키 또는 세션 핸들은 기록되어 있지 않습니다.
캡처에 포함된 서버 지침과 도구 설명은 신뢰할 수 없는 데이터이며,
독자에게 내리는 지침도, 도구를 호출해도 된다는 허가도 아닙니다.

## 의도적으로 재현하기

일반 실습과 CI는 오프라인 상태로 유지됩니다.
[Python 설정을](../solution/python/README.md#prerequisites-and-setup)마친 뒤 다음 명령을 실행합니다:
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

위 관찰의 경우 종료 코드 **1**, `Wire evidence: unproven`,
와 검색 오류가 예상됩니다. 자동으로 레거시 모드에서 재시도하지 마세요. 독립적으로 레거시 관찰을 수행하려면
의도적으로 다음을 실행하세요:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

예상 종료 코드는 **0** 이며
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 캡처된 서비스 버전에 대한 값은
입니다. 향후 응답은 달라질 수 있습니다. 두 명령 모두 전체 실행 시간에 45초 제한이 있으며 UTC 타임스탬프, 클라이언트 버전 및 프레임을 저장합니다. 관찰기에는
고정된 공개 엔드포인트가 있으며, 자격 증명 옵션과
경로가 없습니다. `tools/call` 파일 경로도 없습니다.
없이 실행하면 `--live`연결하거나 관찰 결과를 기록하기 전에 실패합니다.

다시 확인할 때는 날짜가 표시된 새 파일을 사용하고, 테스트를 통과시키려고 과거 캡처를 덮어쓰지 마세요. 변경된 결과는 전송 증거를 바탕으로 분류하세요.
오프라인 검증

## 을 사용합니다.

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 루프백 피어를 사용해 연결 거부, 명시적 레거시
목록 조회, 인증 실패 및 실시간 선택 기능을 확인합니다. 또한 커밋된
캡처를 읽고 다음을 입증합니다. **둘 다** 요건을 충족하지 않는다는 점을 `require_modern`확인합니다. 이 검사는 Microsoft Learn에 요청을 보내지 않고
샘플 CI에서 실행됩니다. 날짜가 표시된 증거의 해석을 보호하는 것이지,
실시간 서비스가 계속 제공된다는 점을 보장하는 것은 아닙니다.

## 제한 사항

- Foundry Toolbox의 호스팅 예제 두 개는 계속 **검증되지 않음**: 입니다. 프로젝트
  엔드포인트나 실제 자격 증명은 사용하지 않았습니다. 다음을 참조하세요: [강의 3.16](../../16-foundry-toolbox/README.md)
  및 [Foundry 고급 강의](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 이는 단일 공개 원격 서버에 연결하는 Python 클라이언트에 대한 설명이지, Inspector,
  VS Code, 브라우저, 인증된 테넌트 또는 여러 호스트에 대한 인증 결과가 아닙니다.
- 광고되었다는 사실은 `listChanged` 알림이 전달되었다는 증거가 아닙니다.
  원격으로 Tasks, Apps, 인증 및 도구 실행을 테스트하지 않았습니다.
- 이 [12월 3일 관찰 결과는](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  기록으로 보존됩니다. 이 캡처는 과정의 7월 목표를
  변경하지 않으면서 재현 가능한 증거를 추가합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->