# Azure Content Safety와 MCP 구현

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28][mcp-spec].
현재의 [인가 요구 사항을 적용하고](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [공식 보안 모범 사례를 따르세요](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
이 문서는 통합 패턴을 설명하며, 실행 가능한 Azure SDK 구현을 제공하지 않습니다.
함께 제공되는 로컬 인가 샘플은 Azure 리소스를 배포하지 않습니다.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 중급 설계 참고 자료. **예상 소요 시간:** 20분,
설정 시간 제외.

**사전 요구 사항:** 다음을 읽으세요 [Azure Content Safety 개념](./azure-content-safety.md)
을 읽고 [보안 강의를 완료하세요](./README.md). <strong>미들웨어</strong> 란 다음과 같은 코드입니다.
요청 처리의 일부로 실행되며, <strong>분류기</strong> 콘텐츠를 분석하여
잠재적 위험을 찾아냅니다. 분류기의 결과가 인가를 부여하지는 않습니다. OAuth의
[고급 용어](./README.md#terms-for-the-advanced-references) 요청 용어는
이 페이지에서 확인하세요. 이 페이지는 검사가 필요한 위치를 설명하며, 실행 가능한
Azure SDK 구현은 아닙니다. 서비스 설정에는 링크된 Azure 빠른 시작 가이드를 사용하세요.

## 학습 목표

이 설계 참고 자료를 읽고 나면 다음을 수행할 수 있습니다.

- 요청 흐름에서 콘텐츠 검사와 인가를 배치합니다.
- 필수 검사 시간이 초과될 때 취해야 할 조치를 설명합니다.

> **해결하는 OWASP MCP 위험**: [MCP06 - 의도 흐름 변조](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

프롬프트 인젝션, 도구 오염 및 기타 AI 특유의 취약점으로부터 MCP 보안을 강화하려면 Azure Content Safety를 통합하는 것이 좋습니다. 이 구현 가이드는 다음과 부합합니다. [MCP 보안 서밋 워크숍 (셰르파)](https://azure-samples.github.io/sherpa/) 캠프 3: I/O 보안.

## MCP 서버와의 통합

Azure Content Safety를 MCP 서버에 통합하려면 요청 처리 파이프라인에 콘텐츠 안전 필터를 미들웨어로 추가하세요.

1. 서버 시작 시 필터를 초기화합니다.
2. 각 요청을 인증하고, 범위와 인수를 검증한 다음 해당 항목을 확인합니다.
   `Host`, `Origin`, 예약된 `_meta`및 미러링된 HTTP 헤더.
3. 도구를 실행하기 전에 신뢰할 수 없는 콘텐츠를 검사합니다. 작업 권한은 콘텐츠 분류기의 판단과
   별도로 유지합니다.
4. 반환하기 전에 발신 콘텐츠를 검사하며, 다음에서 얻은 콘텐츠도 포함합니다.
   다운스트림 도구. 프로토콜의 `resultType` 엔벌로프를 보존합니다.
5. 민감한 콘텐츠의 토큰, 개인 데이터 또는 원문을
   기록하지 말고, 마스킹된 안전 이벤트를 기록하고 정책 위반에 경고를 보냅니다.
6. 검사에 실패하면 보호된 작업을 중단하고 명시적인
   오류를 반환합니다. 안전 검사를 통과한 것처럼 계속 진행하지 마세요.

MCP `2026-07-28` 에는 초기화 핸드셰이크나 프로토콜 세션이 없습니다. 대신
`server/discover` 명시적인 인수 또는 주체에 바인딩된 핸들을 사용하세요. MRTR의 경우
매 재시도마다 다시 인가하고 콘텐츠를 검사하세요. 보호된 항목을 사용하기 전에
`requestState` 검증하세요. 다음을 참조하세요.
[요청 모델 체크리스트](./README.md#secure-the-current-request-model).

콘텐츠 검사는 안전하지 않거나 적대적인 텍스트를 식별하는 데 도움이 될 수 있지만,
도구 오염, 데이터 유출 또는 유해한 콘텐츠를 반드시 탐지한다고 보장할 수는 없습니다.
도구 무결성 검사, 접근 제어 및 출력 처리를 별도의
방어 수단으로 사용하세요.

## 실패 경로 확인

도구가 정책상 검사가 필요한 작업을 수행하기 전에 검사 서비스에 시간 초과가 발생했다고
가정해 보세요. 해당 작업을 중단하고 시간 초과를 통과 결과로 간주하는 대신
명시적인 오류를 반환하세요. 새로운 요청이 인가되고 검사가 성공한
후에만 재시도하세요.

## Azure Content Safety 통합 모범 사례

1. **사용자 지정 차단 목록**: MCP 인젝션 패턴 전용 사용자 지정 차단 목록을 만듭니다.
2. **심각도 조정**: 사용 사례와 위험 허용 수준에 따라 심각도 임계값을 조정합니다.
3. **포괄적인 적용 범위**: 모든 입력과 출력에 콘텐츠 안전 검사를 적용합니다.
4. <strong>캐싱</strong>: 콘텐츠, 정책/모델 버전 및
   테넌트 경계를 기준으로 검사 결과를 키로 지정합니다. 다음을 준수하세요. `ttlMs`/`cacheScope` MCP 결과에 적용하며,
   다른 주체의 캐시된 콘텐츠나 인가 결정을 재사용하지 마세요.
5. **실패 시 동작**: 검사가 필요한 작업은 실패 시 차단합니다.
   서비스 시간 초과 또는 이용 불가 시 명시적인 오류를 반환합니다.
6. **사용자 피드백**: 안전 문제로 콘텐츠가 차단되면 사용자에게 명확한 피드백을 제공합니다.
7. **지속적인 개선**: 새롭게 등장하는 위협에 따라 차단 목록과 패턴을 정기적으로 업데이트합니다.

분류기가 모든 프롬프트 인젝션을 안정적으로 방지하지는 못합니다. 허용된
콘텐츠도 신뢰할 수 없는 것으로 취급하고, 최소 권한을 적용하며, 심볼릭 링크를 확인한 뒤 파일 시스템 접근을 제한하고,
민감한 작업에는 사람의 승인을 유지하세요.

## 추가 자료

### OWASP MCP 보안 가이드
- [OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/) - Azure 구현을 포함한 포괄적인 OWASP MCP Top 10
- [MCP06 - 프롬프트 인젝션](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 프롬프트 인젝션 완화 패턴에 대한 자세한 설명
- [MCP 보안 서밋 워크숍](https://azure-samples.github.io/sherpa/) - 실습형 캠프 3: I/O 보안에서 콘텐츠 안전을 다룹니다.

### Azure 문서
- [Azure Content Safety 개요](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 문서](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety 빠른 시작](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 핵심 요점

콘텐츠를 별도의 계층에서 검사하고, 필수
검사에 실패하면 보호된 작업을 중단하세요. 요청 인가와 도구 접근 제한도 계속 적용하세요.

## 다음 단계

- 이전: [Azure Content Safety 개념](./azure-content-safety.md)
- 돌아가기: [보안 강의](./README.md)
- 핵심 학습 과정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->