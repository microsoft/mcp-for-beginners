# 📘 Solução da tarefa: ampliando seu servidor MCP de calculadora com uma ferramenta de raiz quadrada

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conclua primeiro o [exercício do Foundry Toolkit](../README.md) primeiro. O
trecho Python abaixo amplia um servidor de calculadora; ele não é um aplicativo completo
até que você adicione um bloco de inicialização.

## O que você vai aprender

Registrar uma ferramenta de raiz quadrada e tratar entradas negativas.

## Pré-requisitos

Use Python 3.13.17 e o ambiente descrito na
[configuração da calculadora em Python](../../samples/python/README.md).

## Visão geral
Nesta tarefa, você aprimorou seu servidor MCP de calculadora adicionando uma nova ferramenta que calcula a raiz quadrada de um número. Com isso, seu agente de IA pode lidar com consultas matemáticas mais avançadas, como "Qual é a raiz quadrada de 16?" ou "Calcule √49", usando instruções em linguagem natural.

## 🛠️ Implementando a ferramenta de raiz quadrada
Para adicionar essa funcionalidade, você definiu uma nova função de ferramenta no arquivo server.py. Veja a implementação:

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

Para executar este exemplo como um servidor stdio, salve o código como `server.py` e adicione:

```python
if __name__ == "__main__":
    server.run()
```

Use o [configuração da calculadora em Python](../../samples/python/README.md) para criar um
ambiente virtual e instalar o SDK com versão fixada. Inicie `python server.py` a partir
do diretório que contém seu arquivo. Ele aguarda um cliente MCP na entrada
padrão; ele não abre uma página da web.

## 🔍 Como funciona

- **Importe o `math` módulo**: Para realizar operações matemáticas além da aritmética básica, o Python fornece o módulo integrado `math` módulo. Esse módulo inclui várias funções e constantes matemáticas. Ao importá-lo usando `import math`, você tem acesso a funções como `math.sqrt()`, que calcula a raiz quadrada de um número.
- **Definição da função**: O `@server.tool()` decorador registra a `sqrt` função como uma ferramenta acessível pelo seu agente de IA.
- **Parâmetro de entrada**: A função aceita um único argumento `a` do tipo `float`.
- **Tratamento de erros**: Se `a` for negativo, a função gera um `ToolError`
  em vez de chamar `math.sqrt()` com um valor sem suporte. Examine o resultado da
  ferramenta no cliente para ver como o erro é apresentado.
- **Valor de retorno**: Para entradas não negativas, a função retorna a raiz quadrada de `a` usando o método integrado do Python `math.sqrt()` .

## 🔄 Reiniciando o servidor
Depois de adicionar a nova `sqrt` ferramenta, é essencial reiniciar o servidor MCP para que o agente reconheça e possa usar a nova funcionalidade.

## 💬 Exemplos de instruções para testar a nova ferramenta
Veja algumas instruções em linguagem natural que você pode usar para testar a funcionalidade de raiz quadrada:

- "Qual é a raiz quadrada de 25?"
- "Calcule a raiz quadrada de 81."
- "Encontre a raiz quadrada de 0."
- "Qual é a raiz quadrada de 2,25?"

O agente pode optar por chamar `sqrt`; examine os detalhes da chamada da ferramenta para conferir.
Por exemplo, `sqrt(25)` retorna `5.0`; uma entrada negativa gera `ToolError`.

## Solução de problemas

Se o cliente não encontrar `sqrt`, reinicie o servidor depois de salvar suas alterações
e confira se o cliente inicia o arquivo atualizado `server.py`.

## Verifique sua compreensão

O que acontece se `sqrt` receber um número negativo? Ele gera `ToolError`
em vez de retornar um resultado numérico.

## ✅ Resumo
Ao concluir esta tarefa, você:

- Ampliou seu servidor MCP de calculadora com uma nova `sqrt` ferramenta.
- Permitiu que seu agente de IA realizasse cálculos de raiz quadrada por meio de instruções em linguagem natural.
- Praticou a adição de novas ferramentas e a reinicialização do servidor para integrar funcionalidades adicionais.

Sinta-se à vontade para continuar experimentando, adicionando outras ferramentas matemáticas, como exponenciação ou funções logarítmicas, para ampliar ainda mais os recursos do seu agente!

## O que vem a seguir

Volte à [lição do Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->