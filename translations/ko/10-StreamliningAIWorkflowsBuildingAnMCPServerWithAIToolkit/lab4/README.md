# 실습 4: GitHub 및 VS Code 워크플로 자동화

명시적으로 승인된 GitHub 저장소를 복제하고
MCP SDK 2.3.0을 사용해 결과 폴더를 VS Code에서 여는 MCP 도구를 빌드합니다. **2.3.0**.
이 강의의 대상 버전은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**수준:** 중급. **소요 시간:** 45~90분(설정, 다운로드
및 클라우드 프로비저닝 시간 제외).

## 학습 목표

- 모델의 의도와 운영자의 승인을 구분합니다.
- 에이전트에 도구를 추가하기 전에 파일 시스템 및 프로세스 접근을 제한합니다.
- 유형이 지정된 결과와 명시적인 실행 오류를 반환합니다.
- 격리된 픽스처를 사용해 실제 MCP 경로를 통해 부작용이 있는 도구를 테스트합니다.
- 로컬 교육용 코드와 인증된 프로덕션 서비스를 구분합니다.

## 사전 요구 사항

완료하세요 [실습 1~3](../README.md#learning-path). CPython **3.13.17**
과 Git을 설치하세요. 실제 편집기 실행에는 VS Code 또는 VS Code
Insiders와 운영자의 명시적인 승인이 추가로 필요합니다. 디버깅에는 선택 사항인 debugpy
**1.8.22** 와 [Inspector **2.18.0**](../inspector/README.md).
를 사용합니다. 테스트에는 모델 구독이 필요하지 않습니다.

## 도구 설계

읽어 보세요 [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). 여기에는
`git_clone_repo` 와 `open_in_vscode`가 제공되며, 복사해 온 날씨 도구는 제거되었습니다.
도구는 Pydantic 모델을 반환하므로 클라이언트가 기계 판독 가능한 출력을 받습니다.

운영자는 (서버를 실행하는 사람이며) 이미 존재하는 전용
`MCP_WORKSPACE`을 구성합니다. 허용 목록은 허용된 값으로 명시적으로 구성된 집합입니다.
요청된 모든 폴더는 엄격하게 해당 목록 내에 있어야 합니다. 복제하려면 추가로
에 정확히 일치하는 HTTPS GitHub URL이 필요합니다. `MCP_ALLOWED_REPOSITORIES`.
대상 경로가 이미 있으면 거부됩니다. Git 프로세스는 하위 모듈을 재귀적으로 가져오지 않으며 제한 시간이 설정되어 있습니다. 셸은 사용하지 않습니다.
프로젝트를 여는 것은 별도의 부작용입니다. 다음을 요구하세요

그리고 다음 위치에 신뢰할 수 있는 기본 실행 파일을 지정하세요 `MCP_ALLOW_EDITOR=1`
또는 `MCP_VSCODE_EXE` . 도구는 모델이 제공한 경로를
`MCP_VSCODE_INSIDERS_EXE`셸 명령으로 변환하거나 Windows 파일 연결에 의존하지 않습니다.
와 같은 주석은

설명용 메타데이터일 뿐 `destructiveHint: false` 승인 권한을 부여하지 않습니다. 인증된 배포 환경에서도 복제하거나 편집기를 실행하기 전에 사용자별 권한과 확인 절차가 필요합니다.
사용자별 권한과 확인 절차가 필요합니다.
복제하거나 편집기를 실행하기 전에 확인 절차를 거쳐야 합니다.

## 샘플 실행

다음 안내를 따르세요 [샘플의 정확한 설정 및 명령](code/github_mcp_server/README.md).
기본적으로 검색은 가능하지만 두 도구 모두 부작용이 있는 작업을 거부합니다. 스키마와 오류 결과를 Inspector에서 살펴보는 동안에는 이 기본 설정을 유지하세요.
이 기본 설정을 유지하세요.
다음 도구를 사용해 보세요 `git_clone_repo` HTTPS GitHub URL과 새 상대 폴더를 지정합니다
허용 목록을 설정하지 않은 상태에서 실행하세요. 저장소가
에 없다는 오류가 표시되어야 합니다 `MCP_ALLOWED_REPOSITORIES`. 복제 작업이 시작되어서는 안 됩니다.

데스크톱 Agent Builder 또는 Copilot 에이전트 모드에서는 로컬
Streamable HTTP 엔드포인트를 수동으로 추가하거나 stdio 프로세스를 구성하세요. 대상 프로토콜을 지원하는 호스트 버전만 사용하고 의도한 도구만 승인하세요.
의도한 도구만 승인하세요.
계정에서 사용할 수 있는 모델을 선택하세요. 이전 워크숍에서 언급한 모델 이름에 의존하지 마세요.
이전 워크숍에서 언급한 모델 이름에 의존하지 마세요.

운영자가 작업 공간, 저장소 허용 목록, 편집기를 구성한 후
다음과 같은 프롬프트를 사용할 수 있습니다.

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

도구 프롬프트는 호스트가 강제하는 확인 절차를 대체하지 않습니다. 자동화된
검증 중에는 자격 증명을 제공하거나 실제 저장소를 대상으로 이 프롬프트를 실행하지 마세요.
검증 중에는 이 프롬프트를 실행하지 마세요.

## 외부 변경 없이 테스트하기

다음 환경에서 [모듈 루트 검증 환경](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Git 테스트는 임시 로컬 저장소를 만들고 복제합니다. 실제 GitHub 원본만
대체하므로, 픽스처 내에서 실제 Git 및 파일 시스템 동작이 실행됩니다.
편집기 테스트는 애플리케이션을 열지 않고 기본 프로세스 호출 내용을 정확히 캡처합니다. 대상 경로 중복, 잘못된 URL, 경로 이탈,
권한 및 시간 초과 사례는 MCP를 통해 명시적인 오류를 반환합니다.
MCP를 통해 명시적인 오류를 반환합니다.

이 테스트는 실제 GitHub 복제나 데스크톱 GUI의 동작을 입증하지 않습니다. 이러한 검사는 별도의 권한을 확보하고 전용 디렉터리에서만 수행하세요. 배포 전에
별도의 권한을 확보하고 전용 디렉터리에서만 수행하세요. 다음을 확인하세요
[프로덕션 배포 기준](../README.md#connect-and-deploy-safely) 배포하기 전에
프로세스를 실행하는 서비스를 배포하세요.

## 확인 및 문제 해결

예시 프롬프트만으로 승인이 충분하지 않은 이유는 무엇인가요? 모델은 도구를 요청할 수 있지만 서버가 작업 공간, URL 허용 목록, 편집기
전환을 강제하며, 프로덕션 호스트에는 사용자별 확인 절차도 필요합니다. 승인을 받은 후에도 호출이
거부되면 정확한 URL, 기존 작업 공간 및
상대 폴더를 확인하세요. 다음을 참고하세요
상대 폴더는 [샘플 안내](code/github_mcp_server/README.md#troubleshooting).

## 워크숍 학습 결과

모델 선택, 최신 도구 검색, 브라우저 자동화,
유형이 지정된 날씨 기능, 승인 여부를 고려하는 워크플로 도구를 연습했습니다.
이전: [실습 3: 날씨 서버 빌드 및 디버그](../lab3/README.md).
계속해서
[모듈 11](../../11-MCPServerHandsOnLabs/README.md)로 이동하거나
[모듈 10 개요를 다시 살펴보세요.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->