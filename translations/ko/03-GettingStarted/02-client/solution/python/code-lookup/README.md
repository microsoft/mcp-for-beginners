# 선택 연습: stdio를 통한 로컬 코드 조회

이 강의는 다음을 대상으로 합니다 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython을 사용하고 **3.13.17** 및 **mcp==2.3.0을**, 다음에 설명된 대로
[Python 클라이언트 설정](../README.md). Git도 필요합니다.

임시 Git 저장소를 만들고, 명시적으로 해당 저장소를 선택한 다음 MCP
클라이언트로 로컬 조회 도구를 검색하고 호출합니다. 클라우드 계정은 필요하지 않습니다.
지정된 버전의 종속 항목을 설치한 후에는 네트워크에 연결하지 않고도 연습을 진행할 수 있습니다.

## 임시 저장소 준비하기

이 디렉터리에서 **새 빈** 폴더를 선택하세요. 다음 예시에서는
이름이 `lookup-fixture` 인 폴더를 시스템 임시 디렉터리 안에 만들고
번들에 포함된 예시만 그 폴더에 복사합니다. 해당 경로가 이미 있으면 다른 경로를 선택하세요.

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

클라이언트는 선택한 디렉터리에서 `server.py` 실행되고, 실제
`server/discover`를 보내고, `find_symbol`를 나열한 뒤, `parse_config`에 대해 해당 도구를 호출합니다. 그러면
결과에 정의가 1행에, 호출이 6행에 있음을 나타내는
`load_config`가 표시됩니다. 임시 `example.py` 파일을 수정한 다음 클라이언트를 다시 실행해 보세요.
작업을 마치면 직접 만든 임시 폴더만 삭제하세요.

## 경계 이해하기

- 폴더를 선택한다고 해서 샌드박스가 적용되는 것은 아닙니다. 서버 프로세스는 이를 실행한 사용자의 운영
  체제 권한으로 실행됩니다. 임시 폴더를 사용하고, 실행하기 전에 서버를
  검토하세요. 필요하다면 운영 체제 수준의 격리를 적용하세요.
- 이 픽스처는 다음 항목만 읽으며 `example.py` 색인이나 캐시를 만들지 않습니다.
  다른 로컬 코드 조회 서버는 색인이나 캐시를 기록할 수 있습니다. `git init`
  자체적으로 `.git` 디렉터리를 기록합니다.
- 이 클라이언트는 모델에 연결하지 않습니다. 모델에 연결된 클라이언트는 반환된
  소스 코드를 제공업체로 보낼 수 있습니다. 이러한 통합을 활성화하기 전에 데이터와 권한을
  검토하고, 비밀 정보를 보내지 마세요.
- 이 도구는 파일을 실행하지 않고 Python 구문을 분석합니다. 완전하거나 검증된 호출 그래프가 아니라 직접적인
  이름 호출을 보고합니다. 별칭, 메서드,
  동적 호출, 가져오기 및 런타임 동작은 별도로 분석해야 합니다.
  함수 데코레이터와 기본값에 있는 호출은 해당 호출을 포함하는 함수에 귀속됩니다.
  그러한 함수가 없으면 모듈 범위에 귀속됩니다. 최대 64 KiB까지 읽으며
  심볼릭 링크된 `example.py`.

다음 테스트를 실행해 [공유된 Module 03 Python 테스트](../../../../tests/python/README.md)
검색, 호출 및 오류 처리를 확인하세요. 커뮤니티 예시로는
[Sem](https://github.com/Ataraxy-Labs/sem) 이 오픈 소스 코드 조회
서버로, 실제 저장소에 관련 아이디어를 적용합니다. 이 연습에 필수는 아니며
이 연습에서 공식적으로 추천하는 것도 아닙니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->