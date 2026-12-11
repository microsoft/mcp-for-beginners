# MCP stdio 서버 솔루션

이 강의에서는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

... 후 [stdio 강의](../README.md), 솔루션을 선택하세요. 각 가이드에서는
런타임 필수 조건과 실행 방법을 설명합니다. Stdio ((표준 입력 및 출력))
는 클라이언트를 로컬 프로세스에 연결합니다. 별도로
호스팅되는 서버에는 Streamable HTTP를 사용하세요. 레거시 HTTP+SSE는 더 이상 사용되지 않습니다.

런타임을 선택하세요:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

이 솔루션은 stdio를 통해 도구를 사용하는 방법을 보여 줍니다. Stdio는 로컬 HTTP 리스너가 필요하지 않습니다.
하지만 안전한 도구 구현이나 권한 부여를 대체하지는 않습니다. 각
가이드의 지침에 따라 대상 프로토콜을 지원하는 클라이언트를 사용하세요.

## 다음 단계

다음으로 [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->