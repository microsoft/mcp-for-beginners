# 모듈 07 검증 증거

**확인일:** 2026-12-03. **범위:** 영어 원본 및 새 로컬 Python
아래에서 실행한 `07-LessonsfromEarlyAdoption` 만 해당합니다. 이 기록은 다음을 인증하지 않습니다
다른 모듈, 번역본, 외부 서버 또는 프로덕션 배포.

## 결과

대체 Python 서버와 클라이언트는 공식
`mcp==2.3.0` 패키지를 사용해 실행됩니다. **통합 테스트 9개가 통과했습니다** 를 새 환경에 복원한 후
테스트는 실제
stdio 하위 프로세스와 원시 최신 요청을 사용하며, 모의 SDK를 사용하지 않습니다.

세 가지 비즈니스 시나리오는 예시입니다. 이전에 주장한 고객
성과 및 규정 준수 보장은
문서에 증거가 없어 삭제했습니다. 실제 고객 성과는 여전히 **검증되지 않음**.

## 조사 결과 및 대체 항목의 증거

아래 원본 링크는 검토된 기준 버전으로 고정되어 있으며,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`변경되는 브랜치를 가리키지 않습니다.

| 조사 결과 | 원본 증거 | 해결 및 증거 |
| --- | --- | --- |
| 07-01: 출처 없는 도입 사례 및 수치 성과 | [지원 성과](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) 에서 비용 30% 절감 및 일관성 45% 향상을 주장하고, [재무 성과](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) 에서 배포 속도 40% 향상을 주장합니다. 해당 수치에는 연구, 고객 출처, 데이터 세트 또는 측정 방법이 제시되어 있지 않습니다. | **검증되지 않음**, 측정된 결과가 아닙니다. [README.md](README.md) 는 이제 해당 시나리오가 허구임을 밝히고, 도메인에서 얻을 수 있는 교훈은 유지하며, 성과를 측정할 수 있는 방법을 명시합니다. 대체 성능 수치는 주장하지 않습니다. |
| 07-02: Python 코드 조각은 공식 SDK를 사용하는 실행 가능한 예제가 아님 | [원본 가져오기 및 핸들러](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) 는 `modelcontextprotocol.create_server`, `ServerConfig`와 정의되지 않은 애플리케이션 핸들러를 사용합니다. 공식 SDK를 설치한 깨끗한 환경에서 `find_spec("modelcontextprotocol")` 는 `None`; `mcp.server.mcpserver.MCPServer` 가져오기에 성공했습니다. | 다음으로 교체했습니다: [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 및 [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)는 [공식 등록 예제](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)를 바탕으로 하며 실제 stdio 테스트도 포함합니다. |
| 07-03: 의료 분야 코드 조각 및 규정 준수 보장에 실행 가능한 근거가 없음 | [원본 C# 코드 조각](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) 은 `MCPHostClient`, `EncryptionLevel.Medical`및 `HIPAACompliantAuthProvider` 를 패키지/프로젝트 구현 없이 사용한 뒤 HIPAA를 완전히 준수한다고 주장합니다. | 실행한 합성 의료 참조 도구로 대체했습니다. 임상적 유용성과 규정 준수 여부는 **검증되지 않음**; 임상 또는 법률 평가를 수행하지 않았습니다. 삭제된 코드 조각을 컴파일했다고 주장하지 않습니다. |
| 07-04: 재무 코드 조각에 실행 가능한 구현이 없음 | [원본 Java 코드 조각](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) 은 `org.mcp`, `SOCCompliantAccessControl`와 소스 또는 빌드 매니페스트가 없는 애플리케이션별 공급자를 참조합니다. | MCP를 사용한 제한된 십진수 산술 구현으로 대체했습니다. 테스트에서는 알려진 결과, 0/전체 확률 및 복구, 최대 노출액, 0.5센트 반올림, 잘못된 입력을 확인합니다. 기존 코드 조각의 Java 컴파일 여부는 **검증되지 않음**; 이 모듈에는 완전한 Java 프로젝트가 없었습니다. |
| 07-05: 재구성된 Playwright 및 Azure 예제는 게시자 구현을 실행한 것이 아님 | [원본 브라우저 코드는](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) 을 사용하며, `createServer` 에서 가져옵니다. `modelcontextprotocol`; [Azure 섹션](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) 은 관리형 호스팅과 `mcp.microsoft.com/v1` 구현되지 않은 사용자 지정 리소스를 제시합니다. | 게시자 소스 링크와 구체적인 실험 범위로 대체했습니다. 다음 [Playwright 소스](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) 에는 실제 패키지가 명시되어 있습니다. 다음 [Azure 소스](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) 는 서비스 도구와 원격 호스팅을 구분합니다. 두 외부 구현 모두 실행하지 않았습니다. |
| 07-06: 설정 안내에 일치하지 않는 패키지와 오래된 호스트 안내가 포함됨 | [원본 공급업체 가이드](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) 는 VS Code 설정을 `settings.json`로 연결하며, 278, 319, 338행에는 오래된 MarkItDown, Playwright 및 Dev Box 패키지 이름이 포함되어 있습니다. | [수정된 가이드](microsoft-mcp-servers.md) 는 최신 호스트 안내와 고정된 게시자 증거에 연결합니다. 문서에 올바르게 기재된 이름은 Python `markitdown-mcp`, npm `@playwright/mcp`및 디렉터리에 나열된 `@microsoft/devbox-mcp`입니다. 설치 여부는 **검증되지 않음**; 고정되지 않은 원클릭 명령은 조용히 다른 명령으로 대체하지 않고 삭제했습니다. |
| 07-07: 이전 Foundry 명령은 현재 서비스 안내가 아님 | [원본 Foundry 설정](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) 은 실험적인 Git 기반 구현을 설치합니다. | 다음 [게시자 공지](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) 는 해당 정보가 오래되었음을 명시하고 원격 미리보기로 안내합니다. 가이드에는 이제 이 구분을 그대로 반영했습니다. 미리보기 제공 여부와 프로토콜 지원은 여전히 **검증되지 않음**. |
| 07-08: 외부 서버 설명이 호환성과 성과를 과장함 | [원본 개요](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) 는 측정 없이 실제 영향을 주장하며, [브라우저 일화](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) 는 실행 가능한 결과물 없이 생성된 테스트가 첫 실행에서 통과했다고 주장합니다. | 이제 모든 외부 통합에는 명시적인 **검증되지 않음** 프로토콜/실행 범위가 표시되어 있습니다. 소스 설명은 검색 결과, 보안 인증 또는 측정된 생산성 증거가 아닙니다. 확인할 수 없었던 SQL 블로그 출처와 근거 없는 일화는 삭제했습니다. |

이는 문서 및 샘플 재현성에 관한 조사 결과입니다. 이 기록은
비공개 취약점 정보를 공개하거나 포괄적인 보안 평가를 수행했다고
주장하지 않습니다.

## 출처 및 버전 확인

다음 [최신 사양 URL](https://modelcontextprotocol.io/specification/latest)
은 이번 검토 중 `2026-07-28.md` 로 리디렉션되었습니다. 다음
[버전별 변경 로그](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
에는 테스트에서 사용한 상태 비저장 요청, 검색, 결과 메타데이터, 캐시 필드 및
오류 코드 변경이 정의되어 있습니다.

공식 Python SDK 태그 `v2.3.0` 는 GitHub Git Reference API를 통해 확인한 결과
커밋으로 연결되었습니다. `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
설치된 패키지는 버전을 `2.3.0`으로 보고했습니다. 등록, 프롬프트,
검색 및 도입 관련 소스 링크는 다음에 있습니다: [샘플 README](samples/python/README.md).
도메인 픽스처와 수식은 교육용으로 작성한 코드입니다.

외부 기능 설명은 다음 게시자 소스를 기준으로 확인했습니다:

| 게시자 저장소 | 검토한 리비전 | 소스 |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [디렉터리](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) 및 [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [지원 중단 공지](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL 및 Microsoft 365 Agents Toolkit에 대한 설명은
구현을 조사한 결과가 아니라 Microsoft 디렉터리를 출처로 합니다.
외부 통합 10개를 실행했다고 주장하지 않습니다.

## 로컬 검사 재현

PowerShell에서 저장소 루트 기준으로 실행합니다:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

기록된 실행에서는 가상 환경을 저장소에 커밋하지 않고 세션 아티팩트
저장소에 두었습니다. 명령은 해당 환경의 절대 경로 Python 실행 파일을
사용했습니다. 위의 상대 경로 명령은 이에 상응하는 기여자 워크플로입니다.
입니다.

| 검사 | 관찰된 결과 |
| --- | --- |
| 런타임 | Windows x64, CPython `3.13.17` |
| 새 종속성 복원 | 종료 코드 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | 종료 코드 0; `No broken requirements found.` |
| Python 컴파일 | 종료 코드 0 |
| Pytest | 종료 코드 0; `9 passed` |
| 문서화된 클라이언트 | 종료 코드 0; 아래에 관찰된 필드 표시 |
| Markdown 린트 | 종료 코드 0; CLI `0.24.2`, 엔진 `0.42.2` |

관찰된 클라이언트 필드 (전체 출력이 아닌 발췌):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

다음 [통합 테스트](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 에서 확인한 내용:

- 캐싱을 비활성화한 서버에서 실제 검색을 수행한 다음, 형식이 지정된
  기능 검사, 도구, 리소스 및 프롬프트를 확인했습니다.
- 두 지원 주제 및 사람 검토 표시, 고정된 의료 픽스처,
  그리고 `"12.00"` 기대 손실 결과를 확인했습니다.
- 0/전체 손실 한도, 최대
  노출액 및 0.5센트에서의 반올림 동작을 포함한 다섯 가지 재무 경계 사례를 확인했습니다.
- 알 수 없는/누락된 픽스처 인수 및 14가지 잘못된
  재무 값에 대해 명시적인 오류를 확인했습니다. 여기에는 유한하지 않은 값, 음수, 범위 초과,
  정밀도 초과, 잘못된 형식, 과학적 표기법 및 후행 줄바꿈이 포함됩니다.
- 리소스 누락 JSON-RPC `-32602`.
- 문서화된 전체 클라이언트를 별도 프로세스로 실행했습니다.
- 초기화 없이 수행한 원시 stdio 검색 및 목록 조회 **이었습니다.**, 필수 결과
  및 캐시 필드, 서버 식별 메타데이터, 지원되지 않는 버전 `-32022`.

원시 요청은 상위 수준 클라이언트의 직렬화와 독립적입니다.
이는 포괄적인 프로토콜 적합성 테스트가 아닙니다.

## 독립 Inspector CLI 검사

2026-12-03에 공식 Inspector CLI는 버전을 `2.17.0` 으로 보고했고
새 서버의 도구를 성공적으로 나열하고 호출했습니다. 이는 <strong>최신</strong> 모드에서 수행되었습니다.
읽기 전용 소스 체크아웃의 버전은
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js 보고 버전 `v26.14.0`이었습니다. 이는 해당 **소스 빌드 CLI의 증거이지,**,
게시된 npm 패키지나 브라우저 UI 또는 Inspector 트리 감사의 증거는 아닙니다.

두 번의 실행 모두 종료 코드 0을 반환했습니다. `tools/list` 은 도구 3개를 반환했습니다:
`lookup_support_article`, `get_training_case`, 그리고 `estimate_demo_expected_loss`.
호출 결과 `estimate_demo_expected_loss` 는 `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, 그리고 `formula_version="demo-el-v1"`.

아래 명령은 위와 동일한 Python 환경을 사용합니다. 다음을 `$node` 로 설정하세요:
Node 실행 파일, `$inspector` 를 소스 빌드의
`clients\cli\build\index.js`로 설정하고 `$artifacts` 기존 비공개 임시
디렉터리를 가리키도록 설정하세요. 이 디렉터리에는 `inspector-client.json` 가 있어야 하며 `{}`가 포함되어야 합니다.
설정과 상태는 다른 사용자의 Inspector 설정이 아니라 해당 임시 디렉터리에 유지됩니다.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` 은 십진수 입력을 문자열로 유지하므로
키/값 강제 변환에 의존하지 않습니다. 각 명령은 자체 stdio 서버 프로세스를 실행합니다.
기록된 실행에서는 전체 결과 JSON 파일과 해당
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, 그리고
`module07-inspector-loss.stderr.log` 를 세션 아티팩트 저장소에 보존했습니다. 파싱한
결과에서 도구가 정확히 3개이며 합성 기대 손실 결과가 성공적으로 반환되었음을 확인했습니다.
의 결과였습니다. `"12.00"`.

이로써 로컬 서버에 대한 교차 클라이언트 증거가 추가됩니다. 이는
외부 통합, HTTP, UI 워크플로 또는 전체 프로토콜 적합성을 검증하지 않습니다.

## 제한 사항 및 지속적인 검증

**검증되지 않음:** HTTP 전송 및 헤더, 원격 OAuth/인증, 클라우드
배포, 브라우저 워크플로, EHR/데이터베이스 통합, 공급자 호출,
임상적 효과, 위험 모델의 타당성, 규정 준수, 외부 서버
개정 사항, Windows 이외 환경에서의 실행 및 CPython 이외의
`3.13.17`런타임 버전. 로컬 픽스처 테스트에서는 어느 항목도 요구하거나 실행하지 않았습니다.

종속성은 직접 버전만 고정했으며, 완전한 전이 종속성 잠금 파일은 아닙니다.
향후 패키지 제공 여부와 향후의 깨끗한 복원에는 새로운 증거가 필요합니다.
이 검사에 통과했다고 해서 향후의 최신성이나 안전성이 입증되는 것은 아닙니다.

검증 계약은 다음으로 구성됩니다: `requirements-test.txt`, 위의 pytest
명령 및 문서화된 클라이언트 명령입니다. 이 내용을
조정 담당 루트 CI 소유자에게 전달했습니다. 이 모듈만 변경했으며 루트 워크플로를 수정하거나
해당 워크플로가 실행되었다고 주장하지 않습니다.

일반적인 자동 재번역이 필요한 영어 변경 사항:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, 그리고
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
다음 경로 아래의 파일은 `translations/` 또는 `translated_images/` 수정하지 않았습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->