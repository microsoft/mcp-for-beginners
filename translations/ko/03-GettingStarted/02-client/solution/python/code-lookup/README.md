# 선택 과제: stdio를 통한 로컬 코드 조회

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython을 사용하고 **3.13.17** 및 **mcp==2.3.0**, 에 나온 것처럼
[Python 클라이언트 설정](../README.md)을 참고하세요. Git도 필요합니다.

임시로 사용할 Git 저장소를 만들고, 명시적으로 선택한 다음 MCP
클라이언트를 사용해 로컬 조회 도구를 찾고 호출해 보세요. 클라우드 계정은 필요하지 않습니다.
버전을 고정한 종속 항목을 설치한 뒤에는 네트워크에 연결하지 않고도 실습할 수 있습니다.

## 임시 저장소 준비하기

이 디렉터리에서 **새 빈** 폴더를 선택하세요. 다음 예시에서는
이름이 `lookup-fixture` 인 폴더를 시스템 임시 디렉터리 안에 만들고
번들에 포함된 예시만 복사합니다. 해당 경로가 이미 있으면 다른 경로를 선택하세요.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS 또는 Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

클라이언트는 `server.py` 선택한 디렉터리로 실행하고 실제
`server/discover`를 나열한 뒤 `find_symbol`에 대해 호출합니다 `parse_config`하기 위해서. 그
결과에는 정의가 1행에 있고 호출이 6행에 있음을 보여 줍니다. 두 위치 모두
`load_config`안에 있습니다. 임시 `example.py` 를 수정한 다음 클라이언트를 다시 실행해 보세요.
마쳤으면 직접 만든 임시 폴더만 삭제하세요.

## 범위와 한계 이해하기

- 폴더를 선택한다고 해서 샌드박스가 설정되는 것은 아닙니다. 서버 프로세스는
  실행한 사용자의 운영 체제 권한을 그대로 갖습니다. 임시 폴더를 사용하고,
  실행 전에 서버를 확인하며, 필요한 경우 운영 체제 수준의 격리를 적용하세요.
- 이 테스트 픽스처는 다음 항목만 읽으며 `example.py` 색인이나 캐시를 만들지 않습니다.
  다른 로컬 코드 조회 서버는 색인이나 캐시를 기록할 수 있습니다. `git init`
  자체적으로 `.git` 디렉터리를 기록합니다.
- 이 클라이언트는 모델에 연결하지 않습니다. 모델에 연결된 클라이언트는 반환된
  소스 줄을 제공업체에 보낼 수 있습니다. 이러한 통합을
  활성화하기 전에 데이터와 권한을 검토하고, 비밀 정보를 보내지 마세요.
- 이 도구는 파일을 실행하지 않고 Python 구문을 분석합니다. 직접적인
  이름 호출을 보고하지만, 완전하거나 검증된 호출 그래프를 제공하지는 않습니다. 별칭, 메서드,
  동적 호출, 가져오기, 런타임 동작은 별도로 분석해야 합니다.
  함수 데코레이터와 기본값 안의 호출은 해당 함수에 귀속되며, 함수가 없으면
  모듈 범위에 귀속됩니다. 최대 64KiB까지만 읽고 심볼릭 링크로 된
  항목은 거부합니다. `example.py`.

다음을 실행해 [공유된 Module 03 Python 테스트](../../../../tests/python/README.md)
를 실행하여 검색, 호출, 오류 처리를 확인하세요. 커뮤니티 예시인
[Sem](https://github.com/Ataraxy-Labs/sem) 은 관련 아이디어를 실제 저장소에 적용하는 오픈 소스 코드 조회
서버입니다. 이 실습에 필요하지 않으며, 이 실습에서 보증하는 것도
아닙니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->