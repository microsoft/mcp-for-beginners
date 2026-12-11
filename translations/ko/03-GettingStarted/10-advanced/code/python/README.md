# 스키마를 사용해 Python 도구 등록하기

이 강의의 대상은 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

도구의 인수를 설명하고 유효성을 검사하는 저수준 Python 서버를 실행합니다.
스키마는 예상되는 인수 이름과 유형을 설명합니다.

## 배울 내용

스키마를 사용해 도구를 등록하고 MCP 클라이언트에서 호출합니다.

## 사전 요구 사항

CPython 사용 **3.13.17** 및 **mcp==2.3.0**.

## 설정 및 실행

이 디렉터리에서 실행합니다:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS 또는 Linux에서는 다음 명령으로 활성화합니다 `source .venv/bin/activate`.
클라이언트는 저수준 stdio 서버를 시작하고 다음을 호출합니다 `add(5, 3)`.
출력에는 다음 도구가 나열되고 결과 콘텐츠에는 다음이 포함됩니다 `add` 도구와 결과 콘텐츠에 포함된 `8.0`.

## 배운 내용

`tools/schema.py` 은 Pydantic을 사용해 입력 모델을 정의하는 Python 데이터
유효성 검사 라이브러리입니다;
`tools/add.py` 은 스키마를 해당 핸들러와 연결합니다. 서버는
완전한 `model_json_schema()` 손실이 있는 스키마를 직접 다시 만드는 대신 사용합니다.
또한 SDK `on_*` 핸들러를 등록하고 잘못된 입력에 대해 도구 오류를 반환합니다.

다음 [공유 Python 테스트](../../../tests/python/README.md) 에서
저장소 루트에서 실행합니다. 테스트는 검색, 올바른 호출과 잘못된 호출, 목록의
안정성 및 이 디렉터리 외부에서의 클라이언트 실행을 확인합니다.

소스 패턴: [공식 저수준 서버 가이드](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 문제 해결

Python에서 다음을 가져올 수 없는 경우 `mcp` 또는 `pydantic`가져올 수 없다면 가상 환경을 활성화하고
다시 실행합니다 `python -m pip install -r requirements.txt` 이 디렉터리에서.

## 이해도 확인

완전한 입력 스키마를 제공하는 이유는 무엇인가요? 이 스키마는 클라이언트에 도구가 어떤 인수를
받는지 알려 주고 유효성 검사를 지원합니다.

## 요약

서버는 스키마에 따라 도구 인수의 유효성을 검사하고 각 호출을 처리합니다.

## 다음 단계

다음으로 돌아가기: [고급 서버 강의](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->