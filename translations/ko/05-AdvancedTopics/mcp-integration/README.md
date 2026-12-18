# MCP를 엔터프라이즈 AI 서비스와 통합하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python 사용 **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, 및
`azure-ai-ml` **1.35.2**, 다음 파일에 고정된 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5단계 · 고급 · 예상 소요 시간 60~120분**, 설정, 다운로드,
클라우드 프로비저닝 시간은 제외합니다. 이 강의를 시작하기 전에 [모듈 09](../../09-CaseStudy/README.md)
를 완료하세요. 로컬 테스트 환경은 다음
[모듈 설정](../README.md#run-and-validate).
역할 기반 액세스 제어 (RBAC) 는 할당된 역할을 통해 권한을 부여합니다.
Microsoft Foundry는 AI 애플리케이션 구축을 위한 서비스를 제공합니다. Azure
Machine Learning (Azure ML) 은 ML 작업과 모델 관리를 위한 서비스를 제공합니다.

## 학습 목표

- 구성된 Azure OpenAI/Foundry 모델을 MCP 도구에서 호출합니다.
- 공식 MCP 클라이언트를 통해 Microsoft Foundry 에이전트를 도구에 연결합니다.
- 운영자가 구성한 Azure ML 파이프라인을 제출하고 모델 메타데이터를 노출합니다.
- 클라우드 자격 증명과 리소스 선택을 모델이 제어하는 입력에서 분리합니다.

## 예제 선택

이 소스 파일은 최신 SDK를 사용합니다. 테스트에서는 모의 프로바이더와
공식 MCP 클라이언트를 사용합니다:

| 통합 | 소스 | 경계 |
| --- | --- | --- |
| 직접 모델 생성 | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | MCP 도구가 구성된 Responses API 배포를 호출 |
| Foundry 에이전트 오케스트레이션 | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | 호스트가 승인된 함수 호출을 최신 MCP에 매핑 |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | 로컬 서버가 검토를 거친 작업과 정확한 등록 모델 버전을 노출 |

MCP는 요청, 스키마, 결과를 전송합니다. 모델 추론, 에이전트
대화 상태, ML 컴퓨팅은 프로토콜 외부의 서비스로 유지됩니다.
검색도 도구 주석도 해당 서비스를 사용할 권한을 부여하지 않습니다.

## 직접 모델 및 에이전트 설정

다음 안내를 따르세요: [직접 프로바이더 생성](../mcp-sampling/README.md) 및
OpenAI 호환 엔드포인트와 [Foundry 통합](../mcp-foundry-agent-integration/README.md)
을 사용해 프로젝트 엔드포인트를 설정하세요. 리소스의 실제 배포 이름을 사용하고,
자습서에서 복사한 모델 이름은 사용하지 마세요. 엔드포인트 유형은 서로 바꿔 쓸 수 없습니다.

`DefaultAzureCredential` 는 승인된 개발자 ID 또는
배포의 관리 ID를 사용합니다. 각 서비스에 필요한 역할만 부여하세요.
모델 서비스의 전달자 토큰은 MCP 액세스 토큰이 아닙니다. 이를 다른 리소스로
전달하지 마세요.

## Azure ML 구성

ML 예제의 도구 인수는 임의의 구독, 모델, 파일 시스템 경로,
또는 실행 가능한 작업을 허용하지 않습니다. 운영자가 다음 항목을 설정합니다:

| 변수 | 값 |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | 작업 영역이 포함된 구독 |
| `AZURE_RESOURCE_GROUP` | 작업 영역의 리소스 그룹 |
| `AZURE_ML_WORKSPACE` | 기존 작업 영역 |
| `AZURE_ML_JOB_FILE` | 검토를 거친 작업의 절대 경로/파이프라인 YAML |
| `AZURE_ML_MODEL_NAME` | 기존에 등록된 모델 이름 |
| `AZURE_ML_MODEL_VERSION` | 정확한 등록 모델 버전 |

다음에서 `05-AdvancedTopics`(고정된 요구 사항이 설치되어 있고)
승인된 ID를 사용하여 실행합니다:

```powershell
python samples\ml_server.py
```

해당 stdio 명령을 실행하도록 MCP 호스트를 구성하세요. `model_metadata` 는 구성된 모델의 ID와 버전을 읽습니다.
는 `submit_pipeline` 를 호출합니다.
`MLClient.jobs.create_or_update` 에 로드된 작업과 함께 `load_job`; 도구는
제출된 작업의 이름, ID, 상태를 반환하며 작업이 완료되었다고 주장하지 않습니다.
검토를 거친 YAML은 승인된 컴퓨팅, 환경, 입력을 참조해야 합니다.

**파이프라인 제출은 부작용을 일으키며 비용이 발생할 수 있습니다.** 실행 전에 호스트의
승인과 Azure RBAC를 요구하세요. 파괴적이고/멱등성이 없는
주석은 힌트일 뿐, 강제 적용 수단이 아닙니다. 이 로컬
프로세스를 인증되지 않은 원격 서비스로 노출하거나 불확실한 제출을
자동 재시도하지 마세요. 새 온라인 모델 엔드포인트 배포는 의도적으로
운영자의 작업으로 두며, 모델 검색 과정에 숨겨진 부작용으로 처리하지 않습니다.

## 검증 및 실습

```powershell
python -m pytest tests\test_providers.py -q
```

테스트는 최신 SDK 모델 유형과 유료 클라우드/작업에 대한 모의 객체를 사용합니다.
실제 Foundry 생성, 에이전트 생성, Azure ML 제출, 모델 액세스,
또는 배포를 테스트하지 않습니다. 자격 증명과 프로비저닝된 리소스를 사용해 테스트하세요.
모의 동작은 실제 권한이나 모델
가용성을 입증하지 않습니다.

통합 하나를 선택하고 ID, 동의, 데이터 보존, 비용 경계를 그려 보세요.
실제 실습을 실행하기 전에 프로바이더 오류와 작업 거부를 테스트하세요.
작업 ID를 보존하여 운영자가 작업을 다시 제출하지 않고도 검사하거나
취소할 수 있게 하세요.

## 점검 및 요약

만약 `submit_pipeline` 가 작업 ID를 반환한다면, 학습이 완료된 것일까요? 아닙니다. 이 ID는
제출을 확인할 뿐 완료를 확인하지는 않습니다. 작업 상태는 별도로 검사하세요. 호스트는
부작용을 승인해야 하며, 클라우드 자격 증명은
MCP 권한 부여와 분리된 상태로 유지됩니다.

## 참고 자료

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Foundry 함수 호출](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Azure OpenAI SDK 지원](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## 다음 내용

**이전:** [모듈 09 사례 연구](../../09-CaseStudy/README.md) ·
**다음:** [멀티모달 콘텐츠](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->