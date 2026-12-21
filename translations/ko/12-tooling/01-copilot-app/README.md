# GitHub Copilot 앱에서 MCP 서버 사용하기

이 강의의 대상은 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**이전:** [모듈 12 개요](../README.md)

**수준:** 중급. **시간:** 45~90분(설치,
종속 항목 다운로드 및 클라우드 프로비저닝 시간 제외).

문서 서버와 로컬 계산기를
[GitHub Copilot 앱](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
앱은 **호스트이며,**: MCP 클라이언트가 각 서버에 연결해 선택한
도구를 에이전트에서 사용할 수 있게 합니다. 여기서 <strong>도구란</strong> 서버가 제공하는 작업을 말합니다. 예를 들어
두 수를 더할 수 있습니다. 프롬프트만으로 도구가 실행되었다고 볼 수는 없습니다. 다음을 확인하세요.
도구 호출과 그 결과.

실습에서는 두 가지 통신 방식을 사용합니다. 이를 **전송 방식이라고 합니다.**. HTTP는
네트워크 엔드포인트, 즉 URL에 연결합니다. 반면 **stdio를 사용하면**, 앱이 로컬 서버
프로세스를 시작하고 표준 입력과 출력을 통해 메시지를 주고받습니다.

## 학습 목표

- 앱에서 MCP 서버를 찾고 관리합니다.
- 호스팅된 문서 서버에 연결하고 도구 결과를 확인합니다.
- 실행 파일과 인수를 사용해 로컬 stdio 서버를 등록합니다.
- 전송 설정, 인증, 프로토콜 호환성을 구분합니다.

## 시작하기 전에

다음이 필요합니다. [GitHub Copilot 앱](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
사용 권한이 있는 로그인 계정과 MCP 서버를 추가할 권한.
Microsoft Learn 실습에는 인터넷 연결이 필요합니다. 계산기 실습에는
로컬 세션, 이 저장소의 클론, CPython 3.13.17이 필요합니다.
클라우드 리소스와 API 키는 필요하지 않습니다.

로컬 실습에서는 가상 환경을 만들고
[계산기 샘플의 종속 항목](../../03-GettingStarted/samples/python/README.md).
을 설치하세요. 앱은 터미널에서 활성화한 환경이나 작업
디렉터리를 상속하지 않을 수 있으므로 Python 실행 파일과 다음 항목의 절대 경로를 기록하세요.
`mcp_calculator_server.py`.

단계는 [앱 사용자 지정 안내](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
를 따릅니다. 스크린샷은 이전 레이아웃을 보여 줍니다. 현재 앱 인터페이스와 이 서버들에 대한 연결은
여기서 테스트하지 않았으므로 레이블과 프롬프트가 다를 수 있습니다.
조직 정책 때문에 진행할 수 없다면 관리자에게 문의하세요.

## 1단계: MCP 제어 메뉴 찾기

1. 앱 사이드바에서 **사용자 지정**, 을 선택한 다음 **MCP**.
2. 를 선택합니다. 사용 가능한 서버를 둘러보거나 사용자 지정 서버를 추가하는 옵션을 선택하세요.
3. 이미 설치된 서버를 관리하려면 <strong>설치됨</strong>.

을 여세요. 공식 안내에 따르면 저장소 및 CLI에서 구성한 MCP 서버도 앱에서 사용할 수 있습니다.
설정을 변경하기 전에 그 범위를 확인하세요. 개인 설치와 저장소에 정의된 서버는
같은 설정이 아닙니다. VS Code 설정을 앱에 복사하거나 모든 클라이언트가
동일한 구성 스키마를 사용한다고 가정하지 마세요.
서버를 설치하기 전에

게시자, 소스, 요청된 액세스 권한 및 실행 명령을 검토하세요.
로컬 서버는 이를 시작하는 컴퓨터에서 코드를 실행합니다.
실습에 필요한 도구만 활성화하고 실행을 허용하기 전에 도구 권한을 검토하세요.
서버를 추가한다고 제한 없는 액세스 권한이 부여된다거나
모든 앱 버전에서 다시 시작해야 한다고 가정하지 마세요. 상태와 다시 로드
안내를 확인하세요.

## 2단계: Microsoft Learn 연결하기

이 [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
는 공식 문서를 검색하고 문서와 코드 샘플을 가져옵니다. 게시된
엔드포인트는 Streamable HTTP를 사용하며 인증이 필요하지 않습니다.
Streamable HTTP는 응답을 이벤트 스트림으로 반환할 수 있습니다. 서버 전송 이벤트
((SSE)) 는 이러한 스트림에 사용되는 형식입니다. 이전 SSE 전송 방식은
별도의 선택지입니다.

1. 에서 **사용자 지정** > **MCP**, 를 선택하고 Microsoft Learn을 검색합니다. 목록에 있으면
   선택한 후 설치 안내를 검토하세요. 목록에 없다면 다음 값을 사용해 사용자 지정
   서버를 추가하세요.

   | 설정 | 값 |
   | --- | --- |
   | 이름 | `Microsoft Learn` |
   | 전송 방식 | HTTP (Streamable HTTP)(이전 SSE 전송 방식이 아님) |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | 인증 | 없음. 자격 증명을 추가하지 마세요. |

2. 엔드포인트를 확인하고 설치를 완료합니다. 그런 다음 <strong>설치됨</strong>, 에서
   연결 상태와 보고된 오류를 확인하세요.
3. 서버를 사용할 수 있는 채팅에서 다음을 입력합니다.

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. 도구 호출, 인수 및 반환된 문서
   링크를 확인하세요. 도구 결과 없이 모델이 답변한 것만으로는
   이 연결이 작동했다고 볼 수 없습니다. 도구를 사용할 수 없다면 답변을 성공으로 간주하지 말고 서버 상태,
   정책 제한 및 오류를 확인하세요.

이 엔드포인트는 이전 `2025-03-26` 리비전으로 결과를 반환한 적이 있습니다.
의 지원 여부는 `2026-07-28` 확인되지 않았습니다. 검색이 성공했다고 해서 앱에서 어떤 리비전을 사용했는지는
알 수 없습니다.

브라우저에서 엔드포인트를 여는 것은 MCP 테스트가 아닙니다. Learn 문서에 따르면
브라우저 접근 시 HTTP 405가 반환될 수 있습니다. 연결이 실패했다고 해서 이 공개 엔드포인트의 TLS 검증을
비활성화하거나 자격 증명을 추가해서는 안 됩니다.

## 3단계: 자체 stdio 서버 연결하기

다음을 사용합니다. [Python 계산기](../../03-GettingStarted/samples/python/README.md).
이 서버는 다음을 제공합니다. `add`, `subtract`, `multiply`및 `divide`을 제공하며 API 키는 필요하지 않습니다.
데이터베이스도 필요하지 않습니다.

1. 터미널에서 다음 경로로 이동합니다. `03-GettingStarted/samples/python` 클론한 저장소의 해당 경로에서
   샘플 README의 안내에 따라 가상 환경을 활성화하고 다음을 실행합니다.

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   환경을 활성화한 후 macOS와 Linux에서도 같은 명령을 사용할 수 있습니다.
   다음이 출력됩니다. `1 passed`. 테스트는 Python의 `-u` 옵션을 사용해 계산기를 시작합니다.
   이 옵션은 출력을 버퍼링하지 않습니다. 이 테스트는 stdio를 통한 계산기 작동 여부를 확인할 뿐,
   앱 연결 여부는 확인하지 않습니다. 계속하기 전에 종속 항목이나 테스트 오류를 해결하세요.
2. 에서 **사용자 지정** > **MCP**, 를 선택한 다음 다음 설정으로 사용자 지정 서버를 추가합니다.
   정확한 필드 이름은 앱 버전에 따라 다릅니다. 아래의 이전 스크린샷에서는 stdio 전송 방식을
   Local이라고 표시합니다. <strong>로컬</strong>.

   | 설정 | 값 |
   | --- | --- |
   | 이름 | `Calculator` |
   | 전송 방식 | stdio (로컬)(HTTP 또는 이전 SSE가 아님) |
   | 명령 | 가상 환경에 있는 Python 실행 파일의 절대 경로 |
   | 인수 | `-u`, 다음으로 `mcp_calculator_server.py`의 절대 경로를 각각 별도의 인수로 입력 |
   | 환경 변수 | 이 샘플에는 필요하지 않음 |

   예를 들어 Windows에서는 명령이
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   이고 스크립트 인수는
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   일 수 있습니다. 두 경로를 실제 경로로 바꾸세요. 경로에 공백이 있으면 실행 파일과 인수를
   분리해 두세요. 스크립트 경로 앞에 `-u` 를 입력하고
   양식의 인수 입력 규칙에 따라 스크립트 경로가 단일 인수로 전달되도록 하세요.
   이 구성은 테스트와 별도로 앱의 서버 프로세스를 설정합니다.

   ![Local 전송 방식, 명령, 인수 및 환경 변수를 보여 주는 이전 사용자 지정 서버 양식의 스크린샷.](../../../../translated_images/ko/config-stdio.7f605ca4d41a23a1.webp)

   스크린샷에 있는 파일 시스템 서버용 자리 표시자는 이 계산기 실습에 사용할 값이
   아닙니다. 호스트가 stdio 프로세스를 시작합니다. 별도의 HTTP 리스너를 시작하거나
   URL을 입력하지 마세요. Windows가 아니라면 해당 운영 체제의 가상
   환경에 있는 Python 실행 파일을 선택하세요.

3. 구성을 저장하고 서버 상태와 노출된 도구를 확인합니다.
4. 서버를 사용할 수 있는 채팅에서 다음을 입력합니다.

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. 다음을 확인하세요. `add` 호출이 해당 인수로 실제 실행되었는지, 그리고
   이 반환되었는지 확인합니다. `8`선택 사항으로 `divide`를 사용해 반복하고, `a=10` 및 `b=0`를 사용해
   도구 오류를 확인하세요. 오류를 유효한 결과로 해석하지 마세요.

stdio에서는 stdout으로 MCP 메시지를 전달합니다. 서버 진단 정보는 대신 stderr로 보내야 합니다.
터미널에서 MCP 입력을 기다리는 프로세스가 있다고 해서 성공 또는 실패를 의미하지는 않습니다.
MCP 클라이언트를 사용해 검색, 목록 조회 및 호출을 확인하세요.

앱과 계산기 간 연결 및 오류 표시 방식은 여기서
테스트하지 않았습니다. 독립 실행형 테스트로는 설치된 앱이 어떤 리비전을
사용할지 알 수 없습니다.

## 4단계: 인증 및 환경 변수 구성하기

인증이 필요한 HTTP 서버의 경우 제공업체의 안내를 따르세요.
제공업체에서 OAuth를 요구한다면 호스트에서 지원하는 OAuth 로그인 흐름을 우선 사용하세요.
OAuth는 서비스에 제한된 액세스 권한을 부여하는 프로토콜입니다. OAuth
클라이언트 ID는 클라이언트를 식별하는 값이며
액세스 토큰이 아닙니다. 이 ID만 입력해도 인증이 완료되지 않습니다.

제공업체에서 API 키 헤더를 명시적으로 요구하는 경우, 지정된 서버 구성에만 입력하고
호스트가 해당 키를 어떻게 저장하는지 확인하세요. 토큰을 프롬프트, 스크린샷, 소스 코드 또는 공유 구성에 붙여 넣지 마세요.
원격 엔드포인트에는
HTTPS를 사용하세요. 개발용 HTTP 리스너는 클라이언트를 실행하는 컴퓨터의
루프백 주소에만 바인딩하세요.

![URL, 헤더 및 선택적 OAuth 클라이언트 ID 필드를 보여 주는 이전 HTTP 서버 양식의 스크린샷.](../../../../translated_images/ko/config-http.b30537274d2c549a.webp)

이전 양식은 전송 방식별 필드를 보여 주는 예시일 뿐, 모든 제공업체의 OAuth 흐름을
지원한다는 검증된 근거가 아닙니다. 자격 증명 저장, OAuth 등록,
토큰 새로 고침 및 인증된 연결은 여기서 테스트하지 않았습니다.

stdio의 경우 필요한 환경 변수를 명령 인수에 비밀 정보를 넣는 대신 자식 프로세스에
전달하세요. 대화형 셸의 임의 변수가 상속된다고 가정하지 마세요.
계산기에는 비밀 정보가 필요하지 않습니다.
자격 증명이 필요하지 않더라도 서버의 권한을 검토하세요.

## 프로토콜 호환성 별도로 확인하기

다음 [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
은 기준 사양이지, 모든 호스트와 외부 서비스의 호환성을 포괄적으로 보장한다는 뜻은 아닙니다.

- [버전 관리에서는](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  각 최신 요청에 프로토콜 메타데이터가 포함되며 별도의 `initialize`
  핸드셰이크는 없습니다. 서버는 `server/discover`를 구현하며, 클라이언트는 이를 사용해 지원되는 버전과 기능을
  확인할 수 있습니다.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  요청은 POST, 버전 및 메서드 헤더, 그리고 일치하는 요청 메타데이터를 사용합니다.
  `tools/call` 또한 `Mcp-Name`이 필요합니다. 프로토콜 세션과 이전 GET SSE
  스트림은 제거되었습니다. 요청 응답은 여전히 SSE 스트림일 수 있습니다.
- [stdio에서는](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  로컬 자식 프로세스가 stdin과 stdout을 통해 통신합니다. stdio를
  선택한다고 해서 최신 프로토콜이 자동으로 선택되는 것은 아닙니다.

이전 **SSE** 전송 옵션은 Streamable HTTP 요청에 대한 SSE 응답과 동일하지 않습니다.
호환되는 클라이언트로 이전 서비스를 연결할 때만 사용하세요. 이전 방식으로 연결했다면
이전 방식임을 기록하고,
최신 프로토콜과 호환된다는 근거로 제시하지 마세요.

계산기의 독립 실행형 테스트는 최신 방식의 검색 및 호출을 확인하지만, 앱에서 어떤
리비전을 선택했는지는 증명하지 않습니다. 직접 연결을 확인할 때는 호스트
빌드, 서버 버전, 전송 방식, 관찰된 프로토콜 리비전, 도구 인수,
결과 또는 오류를 기록하세요. SDK 버전과 연결 표시등이 초록색이라는 사실은 프로토콜 통신의
증거가 아닙니다.

## 문제 해결

| 증상 | 확인할 사항 |
| --- | --- |
| Microsoft Learn이 목록에 없음 | 위 URL을 사용해 사용자 지정 HTTP 서버로 추가하고 조직의 정책과 네트워크 액세스를 확인하세요. |
| 계산기가 시작되지 않음 | Python 및 스크립트 경로가 절대 경로인지, stdio 전송 방식이 선택되었는지, 해당 Python 환경에 종속 항목이 설치되었는지 확인하세요. pytest 명령을 다시 실행하세요. |
| 계산기 테스트가 다음 항목에서 시간 초과됨: `server/discover` | Python 및 SDK 버전을 확인하고 테스트를 다시 실행하세요. 테스트는 다음을 사용해 서버를 시작합니다. `-u`그래도 실패하면 연결이 작동한다고 가정하지 말고 오류를 기록하세요. |
| 앱의 계산기 연결이 시간 초과됨 | 가 앱의 서버 인수에서 스크립트 경로보다 앞에 있는지 확인하세요. 연결이 계속 실패하면 서버 상태와 오류를 확인하세요. `-u` 를 확인하세요. |
| 채팅에서 도구를 사용할 수 없음 | 서버 상태와 활성화된 도구를 <strong>설치됨</strong>, 에서 확인한 다음 권한 프롬프트나 오류를 검토하세요. 채팅이 서버를 사용할 수 있는 환경을 사용하는지 확인하세요. |
| 응답에 도구 호출이 없음 | 이름을 지정해 도구를 명시적으로 요청하고 호출을 확인하세요. 도구를 사용하지 않은 답변을 연결 성공으로 간주하지 마세요. |
| 0으로 나누면 오류가 반환됨 | 예상된 동작입니다. 샘플은 제수가 0인 경우를 거부합니다. 성공적인 결과를 보려면 0이 아닌 제수를 사용하세요. |

오류를 해결하려고 TLS 검증을 비활성화하거나 자격 증명을 공유하지 마세요.

## 요약

호스팅된 HTTP 서버와 로컬 stdio 서버를 구성하는 방법을 익혔습니다.
또한 실제 도구 호출과 검증되지 않은 답변을 구분하는 방법을 익혔습니다. 자체 서비스를 연결할 때는
인증, 도구 권한 및 프로토콜 호환성을 각각 별도로 확인하세요.
이 점을 기억하세요.

마지막으로, 성공적인 `add` 결과가 앱에서
을 사용했다는 사실을 `2026-07-28`증명하지 못하는 이유를 설명하세요. 호환되는 이전 방식의 연결도 같은 결과를 낼 수 있습니다.
더 이상 계산기 서버가 필요하지 않다면 **사용자 지정** >
<strong>설치됨</strong> 에서 비활성화하거나 제거하세요.

다음으로 [모듈 개요](../README.md#finish-the-journey) 로 돌아가
다음 프로젝트를 선택하거나 배운 내용을 공유하세요.

## 추가 리소스

- [GitHub Copilot 앱 사용자 지정](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [앱 저장소 구성 참조](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  앱 저장소 설정에 `.github/github-app.yml` 을 사용합니다. 이것이
  MCP 서버 구성 스키마라고 가정하지 마세요.
- [Microsoft Learn MCP 서버](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP 커뮤니티 소통 채널](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->