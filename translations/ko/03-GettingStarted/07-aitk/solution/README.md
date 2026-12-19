# 📘 과제 솔루션: 제곱근 도구로 계산기 MCP 서버 확장하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

먼저 [Foundry Toolkit 연습](../README.md) 을 완료하세요. Python
아래 조각은 계산기 서버를 확장하며, 완전한 애플리케이션이 되려면
시작 블록을 추가해야 합니다.

## 학습 내용

제곱근 도구를 등록하고 음수 입력을 처리합니다.

## 사전 요구 사항

Python 3.13.17과 다음에 설명된 환경을 사용하세요.
[Python 계산기 설정](../../samples/python/README.md).

## 개요
이 과제에서는 숫자의 제곱근을 계산하는 새 도구를 추가하여 계산기 MCP 서버를 개선했습니다. 이 도구를 추가하면 AI 에이전트가 자연어 프롬프트를 사용해 "16의 제곱근은 얼마인가요?" 또는 "√49를 계산해 주세요"와 같은 더 복잡한 수학 질문도 처리할 수 있습니다.

## 🛠️ 제곱근 도구 구현하기
이 기능을 추가하려면 server.py 파일에 새 도구 함수를 정의해야 합니다. 구현은 다음과 같습니다.

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

이 예제를 stdio 서버로 실행하려면 코드를 `server.py` 로 저장하고 다음을 추가하세요:

```python
if __name__ == "__main__":
    server.run()
```

다음을 사용해 [Python 계산기 설정](../../samples/python/README.md) 을 사용하여
가상 환경을 만들고 고정 버전 SDK를 설치하세요. 시작 명령은 `python server.py` 이며,
파일이 있는 디렉터리에서 실행하세요. 이 명령은 표준
입력에서 MCP 클라이언트를 기다리며 웹 페이지는 열지 않습니다.

## 🔍 작동 방식

- **가져오기 `math` 모듈**: 기본 산술 연산을 넘어서는 수학 연산을 수행하기 위해 Python은 내장 `math` 모듈을 제공합니다. 이 모듈을 `import math`을 사용해 가져오면 다음과 같은 함수에 접근할 수 있습니다. `math.sqrt()`는 숫자의 제곱근을 계산합니다.
- **함수 정의**: 이 `@server.tool()` 데코레이터는 `sqrt` 함수를 AI 에이전트가 사용할 수 있는 도구로 등록합니다.
- **입력 매개변수**: 이 함수는 하나의 인수인 `a` 유형의 값을 받습니다. `float`.
- **오류 처리**: 만약 `a` 가 음수이면 함수는 `ToolError`
  를 발생시키며, 이는 `math.sqrt()` 에 지원되지 않는 값을 전달하는 대신입니다. 클라이언트에서
  도구 결과를 확인하여 오류가 어떻게 표시되는지 살펴보세요.
- **반환 값**: 음수가 아닌 입력의 경우 이 함수는 `a` 의 제곱근을 Python 내장 `math.sqrt()` 메서드를 사용해 반환합니다.

## 🔄 서버 다시 시작하기
새 `sqrt` 도구를 추가한 후에는 에이전트가 새 기능을 인식하고 사용할 수 있도록 MCP 서버를 다시 시작해야 합니다.

## 💬 새 도구를 테스트할 예시 프롬프트
제곱근 기능을 테스트할 때 사용할 수 있는 자연어 프롬프트는 다음과 같습니다.

- "25의 제곱근은 얼마인가요?"
- "81의 제곱근을 계산해 주세요."
- "0의 제곱근을 구해 주세요."
- "2.25의 제곱근은 얼마인가요?"

에이전트가 `sqrt`을 호출할 수 있습니다. 호출 세부 정보를 살펴보세요.
예를 들어, `sqrt(25)` 은 다음을 반환하고 `5.0`음수 입력은 `ToolError`.

## 문제 해결

클라이언트에 `sqrt`가 표시되지 않으면 변경 사항을 저장한 뒤 서버를 다시 시작하고
클라이언트가 업데이트된 `server.py`.

## 이해도 확인

에 음수를 전달하면 어떤 일이 발생하나요? 이 함수는 `sqrt` 를 발생시킵니다 `ToolError`
숫자 결과를 반환하지 않습니다.

## ✅ 요약
이 과제를 완료하면 다음을 수행한 것입니다.

- 새 `sqrt` 도구로 계산기 MCP 서버를 확장했습니다.
- 자연어 프롬프트를 통해 AI 에이전트가 제곱근 계산을 처리할 수 있게 했습니다.
- 새 도구를 추가하고 서버를 다시 시작하여 기능을 통합하는 방법을 연습했습니다.

지수 계산이나 로그 함수와 같은 수학 도구를 더 추가하여 에이전트의 기능을 계속 향상해 보세요!

## 다음 단계

다음으로 돌아가세요. [Foundry Toolkit 강의](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->