# 모델 직접 호출하기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 및
`azure-identity` **1.27.1**, 에 고정된 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
및 클라우드 프로비저닝 시간 제외. 먼저 [모듈 09](../../09-CaseStudy/README.md)
을 완료하고 [로컬 테스트 환경](../README.md#run-and-validate).
모델 공급자는 모델 응답을 생성하는 서비스를 제공합니다.
Responses API는 여기서 생성을 요청하는 데 사용하는 공급자 인터페이스입니다.

## 학습 목표

- 정보 추출, 설명, 브레인스토밍을 위한 생성 매개변수를 선택합니다.
- 입력 크기, 출력 크기, 지연 시간, 비용을 제한합니다.
- 더 이상 사용되지 않는 MCP Sampling 대신 공급자를 직접 통합합니다.
- 재현성 목표와 모델 서비스가 보장하지 않는 사항을 구분합니다.
- 사람의 승인과 공급자 자격 증명을 신뢰할 수 없는 모델 입력과 분리합니다.

## 아키텍처

생성 [서버](../../../../05-AdvancedTopics/samples/generation_server.py) 는 다음을 노출합니다 `generate`
공식 MCP SDK를 통한 도구. 이 도구는 구성된 Microsoft Foundry
모델 배포를 OpenAI 호환 Responses API로 호출합니다. MCP 전송 계층은
도구 요청과 결과를 전달하며, 모델을 선택하거나 실행하지 않습니다.

| 작업 | 추론 수준 | 최대 출력 토큰 수 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

이는 애플리케이션 사전 설정이며 MCP 필드나 모든 모델에서 지원되는
매개변수가 아닙니다. 이 샘플은 Responses API를 통해 GPT-5 추론 수준을 사용합니다.
두 가지를 모두 지원하는 배포를 선택하세요. 추론 수준이 높을수록 지연 시간과
추론 토큰 사용량이 늘어날 수 있습니다. 이 `max_output_tokens` 제한에는 추론과
사용자에게 표시되는 출력이 모두 포함되므로, 예산이 너무 적으면 응답이 불완전할 수 있습니다.
지원되지 않는 매개변수는 명시적으로 실패해야 합니다. 다른 모델로 조용히 재시도하거나
제어 기능을 제거하지 마세요.

추론 수준은 모델이 얼마나 추론하는지를 제어합니다. 무작위성 제어가 아니며
또한 **결정론적 출력을 보장하지 않습니다**. 공급자 버전
변경, 인프라 및 비결정적 작업으로 인해 응답이 달라질 수 있습니다.
지원되는 경우 배포 버전을 고정하고, 평가 입력과 공급자
식별자를 기록하며, 바이트 단위로 완전히 동일한
재현을 약속하는 대신 품질 지표를 비교하세요.

## 배포를 사용해 실행하기

구성된 모델을 호출하면 요금이 발생할 수 있습니다. 승인된 배포를 사용하고
예산을 확인하세요.

에서 `05-AdvancedTopics`고정된 요구 사항을 설치하고, 다음으로 로그인한 뒤
`az login`엔드포인트를 설정하고 **실제로 사용하는 배포 이름**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

엔드포인트는 HTTPS를 사용하고 다음으로 끝나야 합니다 `/openai/v1/`. `DefaultAzureCredential`
Foundry 서비스용 토큰을 가져옵니다. API 키나 사용자 액세스 토큰을 도구 인수에
넣지 마세요. 필요한 모델 호출 역할만 부여하세요.
이 stdio 프로세스를 MCP 호스트에서 실행하거나, 호스트가 프로세스를 시작하도록 구성하세요.
자격 증명이나 개인 정보가 포함된 자유 형식 프롬프트를 보내지 마세요.

서버는 입력 길이와 작업 열거형을 검증하고, 명시적인
배포 및 제한된 사전 설정을 전달하며, 불완전하거나 비어 있는 공급자
응답을 거부합니다. 공급자 오류는 조작된 답변이 아니라 MCP 도구 오류가 됩니다.
유료 작업에 자동 재시도를 추가하기 전에 오류 및 재시도 정책을 검토하세요.
유료 작업에 자동 재시도를 추가하기 전에 오류 및 재시도 정책을 검토하세요.

## 클라우드 액세스 없이 테스트하기

```powershell
python -m pytest tests\test_providers.py -q
```

테스트는 모의 공급자를 주입하고 실제 SDK 요청 매개변수,
불완전한 응답 처리 및 오류 전파를 검증합니다. 구성된 배포와 자격 증명이 필요한
실제 Foundry 생성을 테스트하지는 않습니다.
모의 테스트만으로는 리전 가용성, 모델 지원 또는 실제
권한 부여를 확인할 수 없습니다.

## 사람의 통제

생성 설정은 동의가 아니며, 모델 호출은 무료가 아닙니다. 다음 세 가지
문제를 서로 구분하세요.

| 문제 | 학습 위치 |
| --- | --- |
| <strong>비용</strong>: 토큰, 지연 시간, 동시 실행 수 및 공급자 지출을 제한합니다 | [확장: 공급자 비용 제한](../mcp-scaling/README.md) 및 위의 사전 설정 |
| <strong>동의</strong>: 도구가 메시지를 보내거나, 비용을 지출하거나, 데이터를 수정하기 전에 승인합니다 | [보안 실무: 도구 요청 평가](../../02-Security/README.md#practice-assess-a-tool-request) |
| **누락된 입력**: 서버에 사용자로부터 민감하지 않은 값이 필요합니다 | [3.18 다중 왕복 요청](../../03-GettingStarted/18-multi-round-trip/README.md) |

3.18은 누락된 입력을 수집하는 데만 사용하세요. 서버는
`resultType: "input_required"` 유도 요청과 함께 반환하며, 클라이언트는
사용자의 답변을 넣어 원래 호출을 다시 시도합니다. 이 답변은 입력일 뿐 비용 지출에 대한
승인이 아니며, MCP Sampling도 아닙니다. 이 강의에서는 모델
공급자를 직접 호출합니다.
운영 로그에는 stderr 또는 OpenTelemetry를 사용하세요. 프로토콜
로깅을 유지한다면 호출자의 요청별
`io.modelcontextprotocol/logLevel` 설정을 따르고, 설정이 없으면 프로토콜 로그를 출력하지 마세요.

## 연습

출력 예산이 더 작은 요약용 사전 설정을 추가하고 테스트하세요. 동일한 입력에 대해
이를 `explain`와 비교하고, 지연 시간과 답변 품질을 측정하며
배포 버전을 기록하세요. 추론 수준을 변경하는 것이 왜 정확성이나
결정론성을 보장하지 않는지 설명하세요.

## 레거시 참고 사항

MCP Sampling은 다음에서 더 이상 사용되지 않습니다 `2026-07-28`; 새 구현에서는
공급자 API를 직접 호출해야 합니다. 호환성을 유지하는 동안에는 Sampling 요청에
비요청형 `sampling/createMessage` 호출 대신 MRTR을 사용하세요. 예제에
Sampling 기능을 추가하지 마세요.

## 확인 및 요약

추론 수준을 `none` 으로 설정하면 매번 같은 답변이 보장되나요?
아니요. 배포와 공급자에 따라 여전히 결과가 달라질 수 있습니다. MCP는
도구 요청을 전달하며, 구성된 공급자가 생성을 수행하고 자체 액세스 및
비용 제어를 적용해야 합니다.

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