# 이 샘플 실행하기

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 샘플은 공식 Rust SDK를 사용합니다 `rmcp` 3.12.1.

모델을 로컬 계산기 서버에 연결하는 클라이언트를 실행합니다.

## 배울 내용

모델이 도구를 선택하고 도구 결과를 최종 답변으로 반환하도록 합니다.

## 필수 조건

Rust 1.100.1 (에디션 2024)을 사용하세요. 자세한 내용은 [공식 설치 가이드](https://www.rust-lang.org/tools/install).
형제 Rust 서버와 Microsoft
Foundry 모델 배포가 포함된 전체 저장소 복제본을 사용하세요. 이 디렉터리에서 명령을 실행합니다. 공급자 요청으로
요금이 발생할 수 있습니다.
고정된 산술 프롬프트와 도구 정의가 공급자에게 전송되며, 모델이 도구를 선택하면
도구 결과도 전송됩니다. 프롬프트를 변경하는 경우 민감하지 않은 예시를
사용하세요.

클라이언트는 Azure OpenAI
v1 엔드포인트를 통해 배포된 Microsoft Foundry 모델을 호출합니다.

> [!NOTE]
> 로 전달하는 값은 `model` 기본 모델 이름이 아닐 수도 있는 Foundry 배포 이름입니다.
> 입니다.

## -0- Microsoft Foundry 구성

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- 샘플 빌드

```bash
cargo build --locked
```

## -2- 샘플 실행

```bash
cargo run --locked
```

클라이언트는 계산기 MCP 서버를 `01-first-server/solution/rust`
자체에서 시작하고 (을 사용해 `cargo run`)도구 목록을 가져온 다음 배포된 모델에
두 수를 더하도록 요청합니다. 모델이 `add`을 선택하면 클라이언트는 제안된
이름과 인수를 표시하여 승인을 요청합니다. 실행하려면 `y` 을 입력하고
그 외의 답변을 입력하거나 대화형 터미널 없이 실행하면 호출이 거부됩니다.
승인했다고 해서 도구가 안전하다는 뜻은 아닙니다. 승인하면 클라이언트는
결과를 모델에 다시 전송하고 최종 답변을 출력합니다. 표현과 모델
동작은 달라질 수 있습니다. 출력은 다음과 비슷할 수 있습니다.

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

MCP 연결은 `server/discover` 초기화 핸드셰이크 없이 사용합니다.
SDK는 모든 요청에 버전과 클라이언트 기능 정보를 첨부합니다.

## -3- 클라우드 자격 증명 없이 테스트하기

```bash
cargo test --locked
```

이 테스트는 모델 엔드포인트의 로컬 모의 구현과 실제 Rust MCP 서버를 사용합니다.
입력이 대화형이 아닐 때 모델이 선택한 도구가 거부되는지 확인합니다.
승인 도우미도 승인, 거부, 빈 답변을 사용해 테스트합니다.
Azure를 호출하거나 키를 요구하지 않습니다. 실제 Foundry를
실행하려면 자체 배포와 자격 증명이 필요합니다.

## 배운 내용

MCP 도구 스키마를 모델 함수 정의로 변환하고 도구 결과를 모델에 반환합니다.

## 문제 해결

서버가 시작되지 않으면 전체 복제본에 형제 Rust 서버가 포함되어 있는지
확인하세요. 공급자 오류가 발생하면 키를 공유하지 말고 동일한 터미널에서 엔드포인트, 배포 및 키를
확인하세요.

## 이해도 확인

이 `cargo test` 은 클라우드 모델에 연결하나요? 아니요. 로컬 모델 모의 구현을 사용합니다.

## 요약

클라이언트는 모델이 선택한 도구를 실행하고 결과를 모델에 반환합니다.

## 다음 단계

다음 내용을 계속 살펴보세요: [VS Code에서 서버 사용하기](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->