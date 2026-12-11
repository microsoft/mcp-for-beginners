# Azure Content Safety를 활용한 고급 MCP 보안

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28][mcp-spec].
현재의 [권한 부여 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
콘텐츠 검사를 추가하기 전에 이를 적용하세요. 콘텐츠 필터링은 여러 방어 계층 중 하나일 뿐이며,
작업에 권한이 부여되었거나 도구 출력이 안전하다는 증거는 아닙니다.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 초급~중급 개념. **예상 소요 시간:** 20분,
설정 시간 제외.

**선수 조건:** 먼저 [보안 강의](./README.md) 를 완료하세요.
**탈옥 시도** 란 AI 시스템이 안전장치를 무시하도록 유도하는 시도입니다.
콘텐츠 검사는 텍스트의 위험을 확인하지만, 호출자에게
권한이 있는지는 판단하지 않습니다. 이 개념을 학습하는 데 Azure 계정이나 배포는 필요하지 않습니다.

## 학습 목표

이 개념을 학습한 후 다음을 할 수 있습니다.

- 콘텐츠 검사가 위험한 텍스트를 식별하는 데 어떻게 도움이 되는지 설명합니다.
- 검사 통과 결과가 권한 부여를 대체하지 못하는 이유를 설명합니다.

JWT 및 MRTR에 대한 설명은 [고급 용어](./README.md#terms-for-the-advanced-references).

> **해결되는 OWASP MCP 위험**: [MCP06 - 의도 흐름 변조](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety는 MCP 구현의 보안을 강화할 수 있는 여러 강력한 도구를 제공합니다. 직접 구현해 보려면 다음을 참고하세요. [MCP 보안 서밋 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) 캠프 3: I/O 보안.

## Prompt Shields

Microsoft의 AI Prompt Shields는 직접 및 간접 프롬프트 인젝션
시도를 다음과 같은 방법으로 탐지하는 데 도움을 줍니다.

1. **고급 탐지**: 머신 러닝을 사용하여 콘텐츠에 삽입된 악성 지침을 식별합니다.
2. <strong>스포트라이팅</strong>: AI 시스템이 유효한 지침과 외부 입력을 구별하도록 입력 텍스트를 변환합니다.
3. **구분자 및 데이터마킹**: 신뢰할 수 있는 데이터와 신뢰할 수 없는 데이터 사이의 경계를 표시합니다.
4. **Content Safety 통합**: Azure AI Content Safety와 함께 작동하여 탈옥 시도와 유해 콘텐츠를 탐지합니다.
5. **지속적인 업데이트**: Microsoft는 새롭게 등장하는 위협에 대응해 보호 메커니즘을 정기적으로 업데이트합니다.

## MCP에 Azure Content Safety 구현하기

애플리케이션은 여러 제어 기능을 조합할 수 있습니다.
- 처리 전에 입력 검사
- 반환 전에 출력 검증
- 알려진 유해 패턴에 차단 목록 사용
- 지속적으로 업데이트되는 Azure 콘텐츠 안전 모델 활용

## 요청 및 신뢰 경계 유지

각 요청을 독립적으로 승인합니다. 필수 `_meta` 필드
및 HTTP `MCP-Protocol-Version`, `Mcp-Method`와 해당하는 `Mcp-Name`
헤더를 디스패치 전에 검증합니다. MCP 핸드셰이크나 프로토콜 세션은 없습니다.
다음과 같은 `server/discover`명시적 도구 인수 및 주체에 바인딩된 상태
핸들을 사용합니다. 자세한 내용은 [모듈 체크리스트](./README.md#secure-the-current-request-model).

에서 확인하세요. 분류기가 문서를 승인한 후에도 검색된 문서와 도구 출력을
신뢰할 수 없는 데이터로 취급하세요. 도구 권한을 제한하고 파일 시스템 접근을 격리하며,
민감한 작업에는 승인을 요구하세요. 탐지기가 인젝션을 놓칠 수 있으므로
새 권한을 부여하거나 JWT/범위 검증을 대체해서는 안 됩니다.
MRTR 재시도 시 권한 부여와 콘텐츠 검사를 다시 수행해야 합니다.

## 이해도 확인

권한이 있는 호출자가 검색된 문서의 요약을 요청합니다. 콘텐츠
검사 서비스는 문서에서 문제를 발견하지 못했지만, 문서에는 다른 파일을
외부로 보내라는 지침이 들어 있습니다. 어시스턴트는 해당 파일을 보내야 할까요?

**답변:** 아니요. 탐지기는 공격을 놓칠 수 있으며, 검사 통과 결과가 파일 전송
권한을 부여하지는 않습니다. 문서를 신뢰할 수 없는 데이터로 취급하고, 제안된 작업에 대해 별도로
권한을 확인하고 적절한 경우 승인을 요청하세요.

## Azure Content Safety 리소스

MCP 서버에 Azure Content Safety를 구현하는 방법을 자세히 알아보려면 다음 공식 리소스를 참고하세요.

1. [Azure AI Content Safety 설명서](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure Content Safety 공식 설명서입니다.
2. [Prompt Shield 설명서](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 프롬프트 인젝션 공격을 방지하는 방법을 알아보세요.
3. [Content Safety API 참조](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Content Safety 구현을 위한 상세 API 참조입니다.
4. [빠른 시작: C를 사용한 Azure Content Safety#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - C를 사용한 빠른 구현 가이드#.
5. [Content Safety 클라이언트 라이브러리](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 다양한 프로그래밍 언어용 클라이언트 라이브러리입니다.
6. [탈옥 시도 탐지](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 탈옥 시도를 탐지하고 방지하기 위한 구체적인 지침입니다.
7. [Azure AI 보안 모범 사례](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 콘텐츠 필터링과 Prompt Shields를 포함한 심층 방어 지침입니다.

보다 심층적인 구현 방법은 다음을 참고하세요. [Azure Content Safety 구현 가이드](./azure-content-safety-implementation.md).

## 핵심 요점

콘텐츠 검사는 위험한 텍스트를 식별하는 데 도움이 되지만, 신뢰할 수 없는 콘텐츠를
권한이 부여된 지침으로 바꾸지는 않습니다.

## 다음 단계

- 이전: [보안 강의](./README.md)
- 선택 사항: 다음 단계 [Azure Content Safety 구현 패턴](./azure-content-safety-implementation.md)
- 돌아가기: [보안 모듈 개요](./README.md)
- 핵심 학습 과정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->