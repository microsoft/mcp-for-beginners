# Rust 첫 번째 서버

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 예제는 공식 Rust SDK를 사용합니다 `rmcp` 3.12.1.

덧셈 도구를 제공하는 로컬 Rust 서버를 실행합니다.

## 학습 내용

stdio를 통해 서버를 시작하고 해당 도구를 살펴봅니다.

## 사전 요구 사항

Rust 1.100.1 (에디션 2024); 자세한 내용은 [rustup](https://rustup.rs/)을 참조하세요. Inspector
명령을 실행하려면 [Node.js](https://nodejs.org/).
도 필요합니다. 아래 명령을 이 디렉터리에서 실행하세요.
검토하려면 [첫 번째 서버 강의](../../README.md).

## -1- 종속 항목을 설치하고 프로젝트를 빌드합니다

```bash
cargo build --locked
```

## -2- 예제를 실행합니다

```bash
cargo run --locked
```

서버는 stdio 전송 방식을 사용하며 stdin에서 클라이언트가 연결되기를 기다립니다. Cargo는 빌드 정보를
출력할 수 있습니다. 서버를 중지하려면 `Ctrl+C` 를 누르세요.

## -3- 예제를 테스트합니다

산술 연산, 공식 SDK 클라이언트, 원시 프로토콜 테스트를 실행합니다:

```bash
cargo test --locked
```

클라이언트는 `server/discover`를 사용한 다음 각
요청의 `_meta`에 버전과 기능을 전송합니다. 초기화 핸드셰이크는 필요하지 않습니다. 테스트는 또한
`resultType`와 목록 캐시 힌트, 지원되지 않는 프로토콜 버전의 거부 여부도 확인합니다.

### MCP Inspector 2.18.0 준비하기

아래 명령은 다음에서 빌드한 CLI를 사용합니다:
[공식 Inspector 2.18.0 소스](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
해당 버전의 npm 패키지를 레지스트리에서 사용할 수 없다면 소스에서 빌드하세요.
별도의 도구 디렉터리에서 다음을 실행합니다:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

PowerShell에서는 [소스 빌드 가이드](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
를 따르고 `$env:INSPECTOR_CLI = $inspector`를 설정하세요. 아래의 `$env:INSPECTOR_CLI` 대신
을 사용하고, 각 줄 끝의 `"$INSPECTOR_CLI"` 를 `\` 백틱으로 바꾸세요.
Inspector 명령을 실행하기 전에 Rust 예제 디렉터리로 돌아가세요.
Inspector는 서버의 환경 변수를 필터링합니다. 세션별 Rust
설치의 경우 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`를 전달하고
`CARGO_TARGET_DIR` 를 반복해서 지정하는 `-e KEY=VALUE` 옵션을 사용해 `--`.

Inspector가 서버를 자체적으로 시작하므로, 2단계에서 실행한 서버를
계속 실행해 둘 필요가 없습니다.

도구를 나열하려면 다음을 실행하세요:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

다음과 같이 `add` 도구와 해당 `a` 및 `b` 숫자 매개변수가 표시됩니다.

도구를 호출하려면 다음을 실행하세요:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

반환된 도구 콘텐츠에는 `3` 가 포함되어 있고 도구 오류가 없다고 표시됩니다.

Inspector에는 전체 와이어 봉투가 아니라 도구 콘텐츠가 표시됩니다. 원시
프로토콜 테스트에서 별도로 `resultType: "complete"`를 확인합니다.
`--protocol-era modern` 옵션은 검색 기반 프로토콜을 선택합니다.

## 학습한 내용

stdio를 통해 형식이 지정된 계산기 도구를 제공하고
독립 실행형 MCP 요청으로 검색합니다.

## 문제 해결

Inspector가 서버를 시작할 수 없다면 Rust와 Cargo가 설치되어 있는지
확인하고 이 디렉터리에서 `cargo build --locked` 가 성공하는지 확인하세요.

## 이해도 확인

Inspector를 실행하려면 2단계에서 시작한 서버를 계속 실행해야 하나요? 아닙니다. 표시된
Inspector 명령이 자체적으로 서버를 시작합니다.

## 요약

Inspector는 서버를 시작하고 stdio를 통해 덧셈 도구를 호출합니다.

## 다음 단계

계속해서 [첫 번째 클라이언트](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->