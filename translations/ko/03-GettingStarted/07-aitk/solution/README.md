# 📘 과제 풀이: 제곱근 도구로 Calculator MCP 서버 확장하기

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

먼저 [Foundry Toolkit 연습을](../README.md) 완료하세요. 아래 Python
코드 조각은 계산기 서버를 확장하지만, 시작 블록을 추가하기 전까지는 완전한 애플리케이션이
아닙니다.

## 학습 내용

제곱근 도구를 등록하고 음수 입력을 처리합니다.

## 필수 조건

Python 3.13.17과 다음에 설명된 환경을 사용하세요:
[Python 계산기 설정](../../samples/python/README.md).

## 개요
이 과제에서는 숫자의 제곱근을 계산하는 새 도구를 추가해 계산기 MCP 서버를 개선했습니다. 이 도구를 추가하면 AI 에이전트가 자연어 프롬프트를 사용해 "16의 제곱근은 얼마야?" 또는 "√49를 계산해 줘"와 같은 더 복잡한 수학 질문을 처리할 수 있습니다.

## 🛠️ 제곱근 도구 구현
이 기능을 추가하려면 server.py 파일에 새 도구 함수를 정의해야 합니다. 구현은 다음과 같습니다:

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

이 예제를 stdio 서버로 실행하려면 코드를 다음 이름으로 저장하고 `server.py` 다음을 추가하세요:

```python
if __name__ == "__main__":
    server.run()
```

다음을 사용해 [Python 계산기 설정](../../samples/python/README.md) 을 참조하여
가상 환경을 만들고 고정된 버전의 SDK를 설치하세요. 실행은 `python server.py` 부터
파일이 들어 있는 디렉터리에서 시작하세요. 이 서버는 표준
입력으로 MCP 클라이언트를 기다리며, 웹 페이지를 열지는 않습니다.

## 🔍 작동 방식

- **가져오기 `math` 모듈**: 기본 산술 연산을 넘어서는 수학 연산을 수행하기 위해 Python은 내장된 `math` 모듈을 제공합니다. 이 모듈에는 다양한 수학 함수와 상수가 포함되어 있습니다. 이 모듈을 가져오면 `import math`과 같은 함수에 접근할 수 있습니다 `math.sqrt()`. 이 함수는 숫자의 제곱근을 계산합니다.
- **함수 정의**: 이 `@server.tool()` 데코레이터는 `sqrt` 함수를 AI 에이전트가 사용할 수 있는 도구로 등록합니다.
- **입력 매개변수**: 이 함수는 다음과 같은 단일 인수 `a` 를 받습니다: 형식은 `float`.
- **오류 처리**: 이 `a` 가 음수이면 함수는 `ToolError`
  지원되지 않는 값을 `math.sqrt()` 에 전달하는 대신 예외를 발생시킵니다. 클라이언트에서
  도구 결과를 확인해 오류가 어떻게 표시되는지 살펴보세요.
- <strong>반환값</strong>: 음수가 아닌 입력의 경우 함수는 `a` 의 제곱근을 Python 내장 `math.sqrt()` 메서드를 사용해 반환합니다.

## 🔄 서버 다시 시작하기
새 `sqrt` 도구를 추가한 후에는 에이전트가 새 기능을 인식하고 사용할 수 있도록 MCP 서버를 다시 시작해야 합니다.

## 💬 새 도구 테스트용 예시 프롬프트
제곱근 기능을 테스트할 때 다음과 같은 자연어 프롬프트를 사용할 수 있습니다:

- "25의 제곱근은 얼마야?"
- "81의 제곱근을 계산해 줘."
- "0의 제곱근을 구해 줘."
- "2.25의 제곱근은 얼마야?"

에이전트가 다음을 호출할 수 있습니다 `sqrt`. 호출 세부 정보를 살펴보고 확인하세요.
예를 들어, `sqrt(25)` 는 다음을 반환합니다 `5.0`. 음수를 입력하면 예외가 발생합니다 `ToolError`.

## 문제 해결

클라이언트에 다음 항목이 표시되지 않으면 `sqrt`, 변경 사항을 저장한 후 서버를 다시 시작하고
클라이언트가 업데이트된 `server.py`.

## 이해도 확인

이 `sqrt` 음수를 받으면 어떻게 될까요? 다음 예외를 발생시킵니다 `ToolError`
. 숫자 결과를 반환하지 않습니다.

## ✅ 요약
이 과제를 완료하면 다음을 수행한 것입니다:

- 계산기 MCP 서버를 새 `sqrt` 도구로 확장했습니다.
- AI 에이전트가 자연어 프롬프트를 통해 제곱근 계산을 처리하도록 했습니다.
- 새 도구를 추가하고 서버를 다시 시작해 기능을 통합하는 방법을 익혔습니다.

계속해서 에이전트의 기능을 향상할 수 있도록 거듭제곱이나 로그 함수와 같은 수학 도구를 더 추가해 보세요!

## 다음 단계

다음으로 돌아가세요: [Foundry Toolkit 강의](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->