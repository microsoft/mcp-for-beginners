# Python으로 첫 MCP 서버 만들기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

산술 도구와 인사말 리소스를 제공하는 로컬 서버를 만듭니다.
서버는 표준 입력과 출력을 (stdio) 사용해 구조화된
JSON-RPC 메시지를 클라이언트와 주고받습니다.

## 배울 내용

stdio 서버를 시작하고 클라이언트를 연결해 도구와 리소스를 사용합니다.

## 사전 요구 사항

CPython을 사용하고 **3.13.17** 공식 Python SDK인 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서 가상 환경을 만들고 활성화하세요:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS 또는 Linux에서 대신 활성화할 때는 `source .venv/bin/activate` 을 사용하세요.
서버는 stdin에서 JSON-RPC를 기다립니다. 터미널이 아무 작업 없이 대기하는 것은 정상입니다.
Ctrl+C를 눌러 서버를 중지하세요. 예제 클라이언트를 사용해 보려면 두 번째 터미널을 열고,
같은 가상 환경을 활성화한 다음 이 디렉터리에서 다음 명령을 실행하세요:

```sh
python ../../../02-client/client_example_python.py
```

클라이언트는 자체 서버를 시작하고, 서버를 검색한 다음 `add` 을 호출하고 `subtract`,
을 호출한 뒤 `greeting://World`을 읽습니다. 출력에는 결과 `8` 및 `6` 그리고
인사말 `Hello, World!`이 포함됩니다. 클라이언트는 현재
디렉터리와 관계없이 서버 경로를 확인합니다. 작업이 끝나면 첫 번째 서버는 별도로 중지하세요.

## 배우는 내용

`MCPServer` 은 타입 힌트에서 도구 스키마를 추론하고 동적인
리소스 템플릿을 등록합니다. 스키마는 도구에 필요한 입력을 설명하고, 리소스
템플릿에는 다음과 같은 변수가 포함됩니다: `{name}` 의 `greeting://{name}`와 같은 타입
인 `a: int`은 예상되는 Python 값 유형을 선언합니다. SDK가
검색, 요청 메타데이터 (요청에 딸린 정보)및 오류를 처리합니다.
사용자 지정 프로토콜 스트림 어댑터나 초기화 핸드셰이크는 필요하지 않습니다.

저장소 루트에서
[공유 Python 테스트 안내](../../../tests/python/README.md).
를 따르세요. 테스트는 실제 stdio 서버, 두 도구, 리소스 템플릿, 잘못된 인수, 결정적 목록, 캐시 힌트 및 지원되지 않는 버전을 확인합니다.
이 테스트는 실제 stdio 서버, 두 도구, 리소스 템플릿, 잘못된 인수, 결정적 목록, 캐시 힌트 및 지원되지 않는 버전을 확인합니다.

소스 패턴: [공식 SDK 시작하기](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## 문제 해결

클라이언트에서 `mcp`을 가져오지 못하면, 요구 사항을 설치한 환경을 활성화하세요.
서버가 대기 상태인 것처럼 보여도, 클라이언트가 stdio를 통해 요청을
보내기 전까지는 정상입니다.

## 이해도 확인

예제 클라이언트에서 첫 번째 터미널에 시작한 서버가 필요한가요?
아니요. 클라이언트가 자체 서버 프로세스를 시작합니다.

## 요약

서버는 stdio를 통해 산술 도구와 인사말 리소스를 제공합니다.

## 다음 단계

계속해서 [첫 클라이언트를 만들어 보세요.](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->