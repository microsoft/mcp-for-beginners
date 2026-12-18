# Python 실습 서버 및 클라이언트

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPython을 사용하고 `3.13.17`, 공식 `mcp` SDK `2.3.0`와 pytest를 사용합니다 `9.2.0`.
다음은 [실습 구현 강의](../../README.md):
설정 및 다운로드 시간을 제외하고 강의에 60~120분이 소요됩니다. 다음을
할 수 있어야 합니다. Python을 실행하는 방법을 알고 도구와 리소스를 이해해야 합니다.
클라이언트를 실행하고, 도구 호출을 추적하며, 프롬프트와
모델 응답을 구분합니다.
SDK는 MCP 애플리케이션을 만들기 위한 라이브러리입니다. 리소스 템플릿은 다음과 같은 리소스 주소 모음을
설명합니다 `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 다음 기능을 제공합니다:

| 종류 | 이름 또는 URI | 용도 |
| --- | --- | --- |
| 도구 | `completion` | 다음의 모의 응답 반환 `demo-model` |
| 도구 | `add` | 두 정수 더하기 |
| 리소스 | `models://` | 로컬 데모 모델 설명 |
| 리소스 템플릿 | `greeting://{name}` | 개인 맞춤 인사말 반환 |
| 프롬프트 | `review_code` | 코드 검토 프롬프트 구성 |

모델 제공자에 연결하지 않습니다. 온도 및 토큰 매개변수는
실제 모델 생성이나 사용의 증거가 아니라 설명을 위한 입력입니다.
토큰은 모델이 사용하는 텍스트 조각입니다. 온도는 일반적으로
모델 응답의 다양성에 영향을 줍니다. 두 설정 모두 이 시뮬레이션을 바꾸지 않습니다.

## 설치 및 실행

이 디렉터리에서 대상 Python 인터프리터를 사용합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 동일한 Python 인터프리터를 사용해 자체 서버 하위 프로세스를
시작하고 종료합니다. 별도의 터미널에서 다른 서버를 시작하지 마세요.
검색된 버전, 도구 이름, 합계, `12`,
모의 완료 결과, 모델 설명, 인사말 및 검토 프롬프트가 포함된 JSON을 출력합니다.
예를 들어, 다음을 찾으세요 `"sum": "12"` 및 `"greeting": "Hello, MCP Explorer!"`.

활성화가 차단되면 다음을 실행하세요
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
그런 다음 `.\.venv\Scripts\python.exe client.py` 활성화하지 않고 실행합니다. 아래 테스트에도
같은 인터프리터를 사용하세요. 가져오기에 실패하면 클라이언트를 실행하는 인터프리터에
설치가 성공적으로 완료되었는지 확인하세요.

**Windows 제한 사항:** Python에서 테스트 중 검색 시간이 초과되었습니다
`3.13.14` 및 `mcp` `2.3.0`. 위 설정은 클라이언트의 버퍼링을 해제하지만,
SDK는 `PYTHONUNBUFFERED` 를 서버 하위 프로세스로 전달하지 않습니다. 해당 프로세스의 버퍼링을 해제하려면
를 명시적으로 설정하거나 `env={"PYTHONUNBUFFERED": "1"}` 에
`StdioServerParameters` 를 추가하세요 `-u` 또는 Python 인수에서 서버 스크립트 앞에 추가하세요
. 어느 쪽도 페이지 매김 시간 초과를 해결한다고 확인된 방법은 아닙니다.

다른 stdio 클라이언트가 서버를 시작하도록 하려면 다음을 설정하세요 `python server.py`.
이 명령을 직접 시작하면 표준
입력/출력 (stdio)를 통해 MCP 메시지를 기다립니다. 서버 로그는 표준 오류 (stderr)로 출력되며, 절대
표준 출력 (stdout)으로 출력되지 않습니다. 표준 출력에는 프로토콜 메시지가 전달됩니다. 이 샘플에는 원격 리스너나
OAuth가 없습니다. OAuth는 서비스 접근 권한을 부여하는 프레임워크입니다.
서비스.

## 현재 프로토콜의 검색 이해하기

검색을 통해 클라이언트는 서버가 지원하는 기능을 파악할 수 있습니다. 클라이언트는 다음을 선택하므로
`mode="2026-07-28"` 이전 버전을 조용히 사용할 수 없습니다
SDK에서는 `2.3.0`버전을 선택하면 로컬 검색 결과도 미리 채워집니다
만 호출하면 `session.discover()` 서버에 요청하지 않고 저장된 결과를 반환할 수 있습니다
실제 서버를 확인하려면 클라이언트가 다음을 전송합니다
`session.send_discover`, 응답을 검증하고 제공된 버전을 확인한
다음 해당 응답을 사용합니다.

이후 요청에는 프로토콜 버전과 클라이언트 메타데이터, 즉
클라이언트를 식별하는 정보가 포함됩니다. 이 최신 흐름에는 `initialize` /
`notifications/initialized` 교환이 없습니다.

## 테스트 실행하기

```powershell
python -m pytest -q tests
```

다섯 가지 검사는 실제 SDK 서버를 시작하고, 모든 기능을 실행하며, 지원되지 않는 모델과 잘못된 인수를 거부하고, 문서에 나온 두 클라이언트를 실행하며,
원시 stdio 결과 메타데이터와 지원되지 않는 버전 오류를 확인합니다.
테스트 모음에는 다음도 포함됩니다
페이지 매김 서버 및
[클라이언트](../../pagination/README.md). 다음을 모두 확인합니다
페이지, 오래되었거나 잘못된 커서, 누락된 리소스.

## 서버 검사하기

다음 안내를 따르세요 [Inspector CLI 설정](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector가 동일한 인터프리터와 설치된 SDK를 실행하도록 가상 환경을 활성화된 상태로 유지하세요.
및 설치된 SDK.

## 확인하고 계속하기

다음을 찾으세요 `add` 에 있는 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 및 해당 호출이 있는 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
왜 `review_code` 자체로 코드 검토가 아닌가요? 프롬프트를 반환할 뿐,
모델을 호출하지 않기 때문입니다.

클라이언트는 서버를 검색하고 해당 서버의 도구, 리소스 및 프롬프트를 사용합니다.
완료 응답은 모델이 생성한 것이 아니라 시뮬레이션된 것입니다. 다음으로 돌아가세요
해당 [강의 실습](../../README.md#exercise) 또는 다음을 시도하세요
[페이지 매김](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->