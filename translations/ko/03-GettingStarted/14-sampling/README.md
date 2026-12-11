# 강의 3.14의 변경 사항: 사용자 또는 모델에 요청하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

독립형 블로그 요약 및 제품 설명 예시는
삭제되었습니다. SEP-2577에 따라 Sampling은 페이로드가
여러 왕복 요청을 통해 전달되는 경우에도 (MRTR). 새로운 구현에서는
직접 모델 제공자 API를 사용해야 합니다. 자세한 내용은 [지원 중단된 기능 레지스트리](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
및 [개정 변경 로그를 참조하세요](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 무엇으로 대체되었나요

원하는 작업에 맞는 행을 선택하세요:

| 원하는 작업 | 이동할 곳 | 이유 |
| --- | --- | --- |
| <strong>사용자에게</strong> 누락된 비민감 값을 요청 | [3.18 다중 왕복 요청](../18-multi-round-trip/README.md) | 서버는 `input_required` 결과와 elicitation 요청을 반환하고, 클라이언트는 사용자의 답변으로 재시도합니다. Python, TypeScript 및 C# 예제는 실행할 수 있습니다. |
| **모델에 요청** 서버에서 텍스트를 생성하도록 | [5.6 모델 직접 호출](../../05-AdvancedTopics/mcp-sampling/README.md) | 서버가 제공자 설정, 비용 한도 및 자격 증명을 관리합니다. 이는 삭제된 직접 LLM 비교 예제도 대체합니다. |
| **모델에 요청** 클라이언트 또는 호스트에서 | [3.3 LLM 클라이언트](../03-llm-client/README.md) | 클라이언트가 제공자 자격 증명, 모델 선택 및 도구 승인 권한을 유지합니다. 예제에는 Python, TypeScript, C#와 Java 및 Rust가 포함됩니다. |
| **서버에 컨텍스트 제공**, 예를 들어 사용할 문서와 같은 | [3.17 무상태 코어](../17-stateless-core/README.md) 및 [5.4 명시적 컨텍스트](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Roots 기능 대신 허용 목록에 포함된 인수, 리소스 URI, 호출자에 바인딩된 핸들을 사용하세요. |

이어가기 상태는 불투명하게 유지하고 변경 없이 그대로 반환하세요. 상태 무결성과
만료만으로는 호출자 권한 부여를 대체하거나 중복 쓰기를 방지할 수 없습니다:
각 재시도를 승인하고, 변경 작업에는 영구적이고 호출자에 바인딩된 멱등성을 사용하세요.
다음의 [공유 Python 검사](../tests/python/README.md#protocol-and-security-checks)
항목은 변조, 만료, 요청/호출자 바인딩 및 재생에 대한 테스트 범위를 유지하며,
elicitation 전용 테스트 픽스처를 사용합니다.

이 경로는 기존 북마크를 위한 대체 안내로 남아 있습니다. Sampling 관련
할당이나 실행 가능한 Sampling 예제는 더 이상 여기에 없습니다.

## 다음 단계

계속해서 [MCP Apps](../15-mcp-apps/README.md) 또는 돌아가기:
[학습 경로](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->