# 모델을 직접 호출하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 및
`azure-identity` **1.27.1**, 에 고정된 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
및 클라우드 프로비저닝 시간은 제외합니다. 먼저 [모듈 09를 완료하고](../../09-CaseStudy/README.md)
다음을 준비하세요: [로컬 테스트 환경](../README.md#run-and-validate).
모델 공급자는 모델 응답을 생성하는 서비스를 제공합니다.
Responses API는 여기서 생성 요청에 사용하는 공급자 인터페이스입니다.

## 학습 목표

- 추출, 설명, 브레인스토밍에 적합한 생성 매개변수를 선택합니다.
- 입력 크기, 출력 크기, 지연 시간, 비용을 제한합니다.
- 더 이상 사용되지 않는 MCP Sampling 대신 공급자를 직접 통합합니다.
- 재현성 목표와 모델 서비스가 보장하지 않는 사항을 구분합니다.
- 인간의 승인과 공급자 자격 증명을 신뢰할 수 없는 모델 입력에서 분리합니다.

## 아키텍처

이 [생성 서버는](../../../../05-AdvancedTopics/samples/generation_server.py) 도구를 `generate`
공식 MCP SDK를 통해 제공합니다. 설정된 Microsoft Foundry
모델 배포를 OpenAI 호환 Responses API를 통해 호출합니다. MCP는 도구
요청과 결과를 전달하지만, 모델을 선택하거나 실행하지는 않습니다.

| 작업 | 추론 수준 | 최대 출력 토큰 수 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

이는 애플리케이션 프리셋이며, MCP 필드나 모든 모델에서 지원되는
매개변수가 아닙니다. 이 예제는 Responses API를 통해 GPT-5 추론 수준을 사용합니다.
두 항목을 모두 지원하는 배포를 선택하세요. 추론 수준이 높으면 지연 시간과
추론 토큰 사용량이 늘어날 수 있습니다. 이 `max_output_tokens` 한도에는 추론과
표시되는 출력이 포함되므로, 예산이 너무 적으면 응답이 불완전할 수 있습니다.
지원되지 않는 매개변수는 명확하게 실패 처리해야 합니다. 다른 모델로 조용히 재시도하거나
제어 항목을 제거하지 마세요.

추론 수준은 모델이 추론하는 정도를 제어합니다. 무작위성을 제어하는
설정이 아니며 **결정론적 출력을 보장하지 않습니다**. 공급자 버전
변경, 인프라, 비결정적 작업으로 인해 응답이 달라질 수 있습니다.
지원되는 경우 배포 버전을 고정하고, 평가 입력과 공급자 식별자를 기록하며,
바이트 단위로 완전히 동일한 결과를 재현한다고 약속하는 대신 품질 지표를
비교하세요.

## 배포 환경에서 실행하기

설정된 모델을 호출하면 비용이 발생할 수 있습니다. 권한이 부여된 배포와
예산을 사용하세요.

다음에서 `05-AdvancedTopics`, 고정된 요구 사항을 설치하고
`az login`에 로그인한 다음 엔드포인트와 **실제 배포 이름**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

엔드포인트는 HTTPS를 사용하고 다음으로 끝나야 합니다: `/openai/v1/`. `DefaultAzureCredential`
는 Foundry 서비스용 토큰을 가져옵니다. API 키나 사용자 액세스 토큰을 도구 인수에 넣지 마세요.
필요한 모델 호출 역할만 부여하세요.
이 stdio 프로세스를 MCP 호스트에서 실행하거나, 호스트가 이를 실행하도록 설정하세요.
자격 증명이나 개인 데이터가 포함된 자유 형식 프롬프트를 보내지 마세요.

서버는 입력 길이와 작업 열거형을 검증하고, 명시적인
배포와 제한된 프리셋을 전달하며, 불완전하거나 비어 있는 공급자
응답을 거부합니다. 공급자 오류는 꾸며낸 답변이 아니라 MCP 도구 오류로
처리됩니다. 유료 작업에 자동 재시도를 추가하기 전에 오류 및 재시도 정책을
검토하세요.

## 클라우드 연결 없이 테스트하기

```powershell
python -m pytest tests\test_providers.py -q
```

테스트는 모의 공급자를 주입하고 실제 SDK 요청 매개변수,
불완전한 응답 처리, 오류 전파를 검증합니다. 테스트에서는 설정된 배포와 자격 증명이 필요한
실제 Foundry 생성을 실행하지 않습니다.
모의 테스트만으로는 지역별 가용성, 모델 지원 또는 실제
권한 부여를 확인할 수 없습니다.

## 인간의 통제

생성 설정은 동의가 아니며, 모델 호출은 무료가 아닙니다. 다음 세 가지
문제를 구분하세요:

| 문제 | 관련 학습 내용 |
| --- | --- |
| <strong>비용</strong>: 토큰, 지연 시간, 동시성 및 공급자 지출을 제한합니다 | [확장: 공급자 비용 한도](../mcp-scaling/README.md) 및 위의 프리셋 |
| <strong>동의</strong>: 도구가 메시지를 보내거나, 비용을 지출하거나, 데이터를 수정하기 전에 승인합니다 | [보안 실천: 도구 요청 평가하기](../../02-Security/README.md#practice-assess-a-tool-request) |
| **입력 누락**: 서버에 사용자로부터 비민감 값이 필요합니다 | [3.18 다중 왕복 요청](../../03-GettingStarted/18-multi-round-trip/README.md) |

누락된 입력을 수집할 때만 3.18을 사용하세요. 서버는
`resultType: "input_required"` 보완 요청과 함께 를 반환하고, 클라이언트는
사용자의 답변을 포함해 원래 호출을 다시 시도합니다. 그 답변은 입력일 뿐, 비용 지출에 대한
승인이 아니며 MCP Sampling도 아닙니다. 이 강의에서는 모델
공급자를 직접 호출합니다.
운영 로그에는 stderr 또는 OpenTelemetry를 사용하세요. 프로토콜 로깅을
유지하는 경우 호출자가 요청별로 설정한
`io.modelcontextprotocol/logLevel` 을 준수하고, 설정이 없으면 프로토콜 로그를 출력하지 마세요.

## 실습

출력 예산이 더 작은 요약용 프리셋을 추가하고 테스트하세요. 동일한 입력으로
를 평가하고, `explain`지연 시간과 답변 품질을 측정하며
배포 버전을 기록하세요. 추론 수준을 변경해도 정확성이나 결정론이
보장되지 않는 이유를 설명하세요.

## 레거시 참고 사항

MCP Sampling은 `2026-07-28`에서 더 이상 사용되지 않습니다. 새 구현에서는
공급자 API를 직접 호출해야 합니다. 호환성을 유지하는 동안 sampling 요청은
요청되지 않은 `sampling/createMessage` 호출 대신 MRTR을 사용합니다. 예제에
sampling 기능을 추가하지 마세요.

## 확인 및 복습

추론 수준을 설정하면 `none` 매번 같은 답변이 보장되나요?
아니요. 배포 및 공급자에 따라 결과는 여전히 달라질 수 있습니다. MCP는
도구 요청을 전달하고, 설정된 공급자가 생성을 수행하며 자체 액세스 및 비용 제어를
적용해야 합니다.

## 참고 자료

- [더 이상 사용되지 않는 기능](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry OpenAI 호환 엔드포인트](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 다음 내용

**이전:** [라우팅](../mcp-routing/README.md) ·
**다음:** [확장](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->