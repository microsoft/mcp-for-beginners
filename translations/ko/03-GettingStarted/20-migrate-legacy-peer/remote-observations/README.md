# 호스팅된 엔드포인트의 리비전을 가정하지 않고 관찰하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

로컬 마이그레이션 실습은 강의의 7월 동작을 입증합니다. 호스팅된 서비스는
별도의 관찰 대상일 뿐, 보장된 동작이 아닙니다. 날짜가 표시된 이 캡처는 공개
[Microsoft Learn MCP 엔드포인트가](https://github.com/MicrosoftDocs/mcp) 응답하는 것을 보여 줍니다
SDK 클라이언트에. 도구는 호출하지 않았고, 자격 증명도 제공하지 않았으며, 유료
리소스도 사용하지 않았습니다.

## 2026년 12월 5일 관찰

클라이언트: Python 3.13.14, `mcp==2.3.0`, Windows. 엔드포인트:
`https://learn.microsoft.com/api/mcp`.

| UTC 시작 시각 | 모드 및 근거 | 결과 | 입증하는 내용 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [최신 필수](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), 한 번의 `server/discover` 7월 버전 요청 `_meta` | JSON-RPC를 담은 HTTP 200 `-32601`: `Method 'server/discover' is not available.` 클라이언트는 종료 코드 1로 종료되며 다음을 보내지 않습니다. `initialize`. | 이 프로브로 7월 지원 여부가 입증된 것은 아닙니다. HTTP 성공만으로는 RPC 성공이 아닙니다. 오류만으로 구형 리비전이라고 단정할 수도 없습니다. |
| 01:47:56.823829 | [명시적 레거시](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), 별도 연결로 `initialize`, `notifications/initialized`및 `tools/list` | 핸드셰이크는 2025-11-25를 요청했고 서버는 **2025-06-18**. 카탈로그 페이지 하나에는 다음 항목이 나열되었습니다. `microsoft_docs_search`, `microsoft_code_sample_search`및 `microsoft_docs_fetch`, 다음 커서는 없었습니다. | 캡처된 연결은 2025-06-18을 사용했습니다. 도구 목록만으로 도구 실행, 7월 동작, 구독 전달 또는 확장 기능 지원이 입증되지는 않습니다. |

최신 방식의 실패는 이 날짜의 관찰에서 예상되는 미지원 사례이지,
묵시적으로 다운그레이드해도 된다는 뜻은 아닙니다. 아래의 두 번째 명령은 별도의
명시적인 호환성 선택입니다. HTTP 401 또는 403은 인증 실패이지
구형 프로토콜의 증거가 아닙니다. 관찰자는 성공적인 레거시 관찰 결과를 기록하는 대신
오류를 발생시킵니다.

이는 패킷 캡처가 아니라 디코딩된 JSON-RPC 프레임과 HTTP 상태 관찰 기록입니다.
기록은 기록자의 메모입니다. 레거시 SDK는 전송 계층 정리 작업도 `event` 시도했습니다.
두 건의 HTTP 405 상태 기록에는 RPC 메서드가 없으며 프로토콜 리비전도
식별하지 않습니다. 어느 트레이스에도 HTTP 자격 증명, 쿠키 또는 세션 핸들이
기록되어 있지 않습니다.
캡처에 포함된 서버 지침과 도구 설명은 신뢰할 수 없는 데이터이며,
독자를 위한 지침도 도구를 호출할 권한도 아닙니다.

## 의도적으로 재현하기

일반 실습과 CI는 오프라인 상태로 유지됩니다.
[Python 설정](../solution/python/README.md#prerequisites-and-setup)을 마친 다음,
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

위 관찰에서는 종료 코드 **1**, `Wire evidence: unproven`,
와 탐색 오류가 예상됩니다. 레거시 모드로 자동 재시도하지 마세요. 독립적인 레거시 관찰을 의도적으로 수행하려면 다음과 같이 하세요:
독립적인 레거시 관찰을 의도적으로 수행하려면 다음과 같이 하세요:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

종료 코드 **0** 및
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 캡처된 서비스 버전에 대한
결과가 예상됩니다. 향후 응답은 달라질 수 있습니다. 두 명령 모두 전체 제한 시간이 45초이며 UTC 타임스탬프, 클라이언트 버전 및 프레임을 저장합니다. 관찰자는
고정된 공개 엔드포인트를 사용하며 자격 증명 옵션과
경로가 없습니다. `tools/call` 경로가 없습니다.
다음이 없으면 `--live`연결하거나 관찰 결과를 기록하기 전에 실패합니다.

다시 확인할 때는 새 날짜가 붙은 파일을 보관하고, 테스트를 통과시키려고 과거 캡처를 덮어쓰지 마세요. 변경된 결과는 와이어 근거를 토대로 분류하세요.
변경된 결과는 와이어 근거를 토대로 분류하세요.

## 오프라인에서 검증하기

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 는 루프백 피어를 사용해 연결 거부, 명시적 레거시
목록 조회, 인증 실패 및 실시간 옵트인을 확인합니다. 또한 커밋된
캡처를 읽고 다음을 입증합니다: **둘 다** 충족하지 않는다는 점을 `require_modern`확인합니다. 이러한 검사는 Microsoft Learn에 요청을 보내지 않고
샘플 CI에서 실행됩니다. 이 검사는 날짜가 표시된 근거를 올바르게 해석하도록 보호할 뿐,
실시간 서비스가 계속 이용 가능하다는 점까지 보장하지는 않습니다.

## 제한 사항

- Foundry Toolbox의 호스팅된 예제 두 개는 여전히 **검증되지 않음**: 프로젝트
  엔드포인트나 실제 자격 증명은 사용하지 않았습니다. 다음을 참조하세요: [강의 3.16](../../16-foundry-toolbox/README.md)
  및 [고급 Foundry 강의](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 이는 Inspector, VS Code, 브라우저, 인증된 테넌트 또는 호스트 간 인증이 아니라, 공개 원격 서버 하나에 연결한 Python 클라이언트입니다.
  인증이 아닙니다.
- 광고하는 것 `listChanged` 은 알림이 전달되었다는 증거가 아닙니다.
  Tasks, Apps, 인증 및 도구 실행은 원격으로 시험하지 않았습니다.
- 이 [12월 3일 관찰](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  은 이력으로 보존됩니다. 이 캡처는 강의의 7월 기준을
  변경하지 않으면서 재현 가능한 근거를 추가합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->