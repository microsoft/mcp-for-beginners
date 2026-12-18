# Azure Content Safety를 MCP로 구현하기

이 단원은 다음을 대상으로 합니다 [MCP 사양 2026-07-28][mcp-spec].
현재 [권한 부여 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [공식 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
실행 가능한 Azure SDK 구현이 아닌 통합 패턴을 설명합니다.
함께 제공되는 로컬 권한 부여 샘플은 Azure 리소스를 배포하지 않습니다.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 중급 설계 참고 자료. **예상 소요 시간:** 20분,
설정 시간 제외.

**선수 조건:** 다음을 읽으세요 [Azure Content Safety 개념](./azure-content-safety.md)
그리고 다음을 완료하세요 [보안 단원](./README.md). <strong>미들웨어</strong> 는 다음과 같은 코드입니다.
요청 처리의 일부로 실행되는 코드이며, <strong>분류기</strong> 콘텐츠를 분석하여
잠재적 위험을 식별합니다. 분류기 결과는 권한을 부여하지 않습니다. 다음을 참조하세요
[고급 용어](./README.md#terms-for-the-advanced-references) OAuth
요청 용어. 이 페이지에서는 검사가 필요한 위치를 설명하며, 실행 가능한
Azure SDK 구현은 아닙니다. 서비스 설정에는 링크된 Azure 빠른 시작 가이드를 사용하세요.

## 학습 목표

이 설계 참고 자료를 읽고 나면 다음을 수행할 수 있습니다.

- 요청 흐름에서 콘텐츠 검사와 권한 부여를 배치합니다.
- 필수 검사 확인이 시간 초과될 때 취할 조치를 설명합니다.

> **대응하는 OWASP MCP 위험**: [MCP06 - 의도 흐름 변조](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

프롬프트 인젝션, 도구 포이즈닝 및 기타 AI 관련 취약점에 대한 MCP 보안을 강화하려면 Azure Content Safety를 통합하는 것이 좋습니다. 이 구현 가이드는 다음과 부합합니다 [MCP Security Summit 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) 캠프 3: I/O 보안.

## MCP 서버와의 통합

Azure Content Safety를 MCP 서버와 통합하려면 요청 처리 파이프라인에 콘텐츠 안전 필터를 미들웨어로 추가하세요.

1. 서버 시작 시 필터를 초기화합니다.
2. 각 요청을 인증하고, 범위와 인수를 검증한 다음 해당
   `Host`, `Origin`, 예약된 `_meta`, 그리고 미러링된 HTTP 헤더를 확인합니다.
3. 도구를 실행하기 전에 신뢰할 수 없는 콘텐츠를 검사합니다. 작업 권한은 콘텐츠
   분류기의 결정과 별개로 유지합니다.
4. 반환하기 전에 발신 콘텐츠를 검사합니다. 여기에는 다음에서 가져온 콘텐츠도 포함됩니다
   다운스트림 도구. 프로토콜의 `resultType` 봉투를 보존합니다.
5. 토큰, 개인 데이터 또는 민감한 원시 콘텐츠를
   기록하지 않고, 수정된 안전 이벤트를 기록하고 정책 위반 시 알림을 보냅니다.
6. 검사에 실패하면 보호 대상 작업을 중단하고 명시적인
   오류를 반환합니다. 안전 검사를 통과한 것처럼 계속 진행하지 마세요.

MCP `2026-07-28` 에는 초기화 핸드셰이크나 프로토콜 세션이 없습니다. 다음을 사용하세요
`server/discover` 그리고 명시적 인수 또는 주체에 연결된 핸들을 사용하세요. MRTR의 경우,
재시도할 때마다 다시 권한을 부여하고 콘텐츠를 검사하며, 보호된 항목을 사용하기 전에
`requestState` 이를 검증하세요. 다음을 참조하세요
[요청 모델 체크리스트](./README.md#secure-the-current-request-model).

콘텐츠 검사는 안전하지 않거나 적대적인 텍스트를 식별하는 데 도움이 될 수 있지만,
도구 포이즈닝, 데이터 유출 또는 유해한 콘텐츠를 반드시 탐지한다고 보장할 수는 없습니다.
도구 무결성 검사, 접근 제어 및 출력 처리를 별도의
방어 수단으로 사용하세요.

## 실패 경로 확인

도구가 정책상 검사가 필요한 작업을 수행하기 전에 검사 서비스에서 시간 초과가 발생한다고
가정해 보세요. 해당 작업을 중단하고 시간 초과를 통과 결과로 처리하는 대신
명시적인 오류를 반환합니다. 새 요청이 권한 부여되고 검사가 성공한 후에만 재시도하세요.
새 요청에 대한 권한 부여와 검사가 성공한 후에만 다시 시도하세요.

## Azure Content Safety 통합 모범 사례

1. **사용자 지정 차단 목록**: MCP 인젝션 패턴 전용 사용자 지정 차단 목록을 만듭니다
2. **심각도 조정**: 구체적인 사용 사례와 위험 허용 수준에 따라 심각도 임계값을 조정합니다
3. **포괄적인 적용 범위**: 모든 입력과 출력에 콘텐츠 안전 검사를 적용합니다
4. <strong>캐싱</strong>: 콘텐츠, 정책/모델 버전 및
   테넌트 경계를 기준으로 검사 결과를 키로 지정합니다. MCP 결과에는 `ttlMs`/`cacheScope` 를 준수하고,
   다른 주체의 캐시된 콘텐츠나 권한 부여 결정을 재사용하지 마세요.
5. **실패 시 동작**: 검사가 필요한 작업은 닫힌 상태로 실패 처리합니다
   서비스 시간이 초과되거나 사용할 수 없는 경우 명시적인 오류를 반환합니다
6. **사용자 피드백**: 안전 문제로 콘텐츠가 차단된 경우 사용자에게 명확한 피드백을 제공합니다
7. **지속적인 개선**: 새롭게 등장하는 위협에 따라 차단 목록과 패턴을 정기적으로 업데이트합니다

분류기가 모든 프롬프트 인젝션을 안정적으로 방지하지는 못합니다. 허용된
콘텐츠도 신뢰할 수 없는 것으로 취급하고, 최소 권한을 적용하며, 심볼릭 링크를
확인한 후 파일 시스템 접근을 제한하고, 민감한 작업에는 사람의 승인을 유지하세요.

## 추가 자료

### OWASP MCP 보안 지침
- [OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/) - Azure 구현을 포함한 포괄적인 OWASP MCP Top 10
- [MCP06 - 프롬프트 인젝션](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 프롬프트 인젝션 완화 패턴 자세히 알아보기
- [MCP Security Summit 워크숍](https://azure-samples.github.io/sherpa/) - 실습 캠프 3: I/O 보안에서 콘텐츠 안전을 다룹니다

### Azure 설명서
- [Azure Content Safety 개요](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 설명서](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety 빠른 시작](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 핵심 요점

콘텐츠를 별도의 계층에서 검사하고, 필수 검사가 실패하면 보호 대상 작업을
중단하세요. 요청에 대한 권한 부여를 계속 수행하고 도구 접근을 제한하세요.

## 다음 단계

- 이전: [Azure Content Safety 개념](./azure-content-safety.md)
- 돌아가기: [보안 단원](./README.md)
- 핵심 여정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->