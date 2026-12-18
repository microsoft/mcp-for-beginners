# lesson 3.14가 옮겨진 곳: 사용자에게 묻기 또는 모델에게 묻기

이 lesson은 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

독립형 블로그 요약 및 제품 설명 예시는
삭제되었습니다. Sampling은 페이로드가 다중 왕복 요청을 통해 전달되더라도 SEP-2577에 따라 더 이상 사용되지 않습니다
다중 왕복 요청을 통해 (MRTR). 새 구현에서는 다음을 사용해야 합니다
모델 제공업체의 직접 API. 자세한 내용은 [사용 중단된 기능 레지스트리](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
및 [개정 내역](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 무엇으로 대체되었나요

하려는 작업에 맞는 행을 선택하세요:

| 하려는 작업… | 이동 | 이유 |
| --- | --- | --- |
| **사용자에게 묻기** 누락된 민감하지 않은 값에 대해 | [3.18 다중 왕복 요청](../18-multi-round-trip/README.md) | 서버는 `input_required` 결과를 반환합니다. 여기에는 elicitation 요청이 포함되며, 클라이언트는 사용자의 답변으로 다시 시도합니다. Python, TypeScript 및 C# 예제는 실행할 수 있습니다. |
| **모델에게 요청하기** 서버에서 텍스트를 생성하도록 | [5.6 모델 직접 호출](../../05-AdvancedTopics/mcp-sampling/README.md) | 서버가 제공업체 설정, 비용 한도, 자격 증명을 관리합니다. 이 방법은 삭제된 직접 LLM 비교도 대체합니다. |
| **모델에게 요청하기** 클라이언트 또는 호스트에서 | [3.3 LLM 클라이언트](../03-llm-client/README.md) | 클라이언트가 제공업체 자격 증명, 모델 선택, 도구 승인을 관리합니다. 예제에는 Python, TypeScript, C#, Java 및 Rust가 포함됩니다. |
| **서버에 컨텍스트 제공하기**, 예: 사용할 문서 지정 | [3.17 무상태 코어](../17-stateless-core/README.md) 및 [5.4 명시적 컨텍스트](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots 기능 대신 허용 목록에 포함된 인수, 리소스 URI, 호출자에 바인딩된 핸들을 사용하세요. |

연속 작업 상태는 불투명하게 유지하고 변경 없이 그대로 되돌려 보내세요. 상태 무결성과
만료는 호출자 권한 확인을 대체하거나 중복 쓰기를 방지하지 않습니다:
각 재시도에서 권한을 확인하고 변경 작업에는 영구적이며 호출자에 바인딩된 멱등성을 사용하세요.
다음 [공유 Python 검사](../tests/python/README.md#protocol-and-security-checks)
는 변조, 만료, 요청/호출자 바인딩 및 재생 검사를 elicitation 전용 테스트 픽스처로
유지합니다.

이 경로는 기존 북마크를 위한 대체 안내로 남아 있습니다. Sampling
할당이나 실행 가능한 Sampling 예제는 여기에 남아 있지 않습니다.

## 다음 단계

계속 진행: [MCP Apps](../15-mcp-apps/README.md) 또는 돌아가기:
[학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->