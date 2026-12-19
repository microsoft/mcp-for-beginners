# 📘 Solução do exercício: ampliar o servidor MCP da calculadora com uma ferramenta de raiz quadrada

Esta lição tem como alvo a especificação [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conclua primeiro o exercício do [Foundry Toolkit](../README.md) . O fragmento Python
abaixo amplia um servidor de calculadora; não é uma aplicação completa
até adicionar um bloco de arranque.

## O que vai aprender

Registar uma ferramenta de raiz quadrada e tratar entradas negativas.

## Pré-requisitos

Utilize Python 3.13.17 e o ambiente descrito na
[configuração da calculadora Python](../../samples/python/README.md).

## Descrição geral
Neste exercício, melhorou o seu servidor MCP da calculadora ao adicionar uma nova ferramenta que calcula a raiz quadrada de um número. Esta adição permite que o seu agente de IA responda a consultas matemáticas mais avançadas, como «Qual é a raiz quadrada de 16?» ou «Calcula √49?», utilizando instruções em linguagem natural.

## 🛠️ Implementar a ferramenta de raiz quadrada
Para adicionar esta funcionalidade, definiu uma nova função de ferramenta no ficheiro server.py. Eis a implementação:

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

Para executar este exemplo como servidor stdio, guarde o código como `server.py` e adicione:

```python
if __name__ == "__main__":
    server.run()
```

Utilize a [configuração da calculadora Python](../../samples/python/README.md) para criar um
ambiente virtual e instalar o SDK com a versão fixada. Inicie `python server.py` a partir
do diretório que contém o seu ficheiro. Aguarda um cliente MCP na entrada padrão
; não abre uma página Web.

## 🔍 Como funciona

- **Importar o `math` módulo**: Para realizar operações matemáticas além da aritmética básica, o Python disponibiliza o módulo integrado `math` . Este módulo inclui várias funções e constantes matemáticas. Ao importá-lo com `import math`, passa a ter acesso a funções como `math.sqrt()`, que calcula a raiz quadrada de um número.
- **Definição da função**: O decorador `@server.tool()` regista a função `sqrt` como uma ferramenta acessível ao seu agente de IA.
- **Parâmetro de entrada**: A função aceita um único argumento `a` do tipo `float`.
- **Tratamento de erros**: Se `a` for negativo, a função gera um erro `ToolError`
  em vez de chamar `math.sqrt()` com um valor não suportado. Inspecione o resultado da ferramenta
  no seu cliente para ver como o erro é apresentado.
- **Valor devolvido**: Para entradas não negativas, a função devolve a raiz quadrada de `a` utilizando o método `math.sqrt()` integrado do Python.

## 🔄 Reiniciar o servidor
Depois de adicionar a nova ferramenta `sqrt` , é essencial reiniciar o servidor MCP para garantir que o agente reconhece e consegue utilizar a nova funcionalidade adicionada.

## 💬 Exemplos de instruções para testar a nova ferramenta
Eis algumas instruções em linguagem natural que pode utilizar para testar a funcionalidade de raiz quadrada:

- «Qual é a raiz quadrada de 25?»
- «Calcula a raiz quadrada de 81.»
- «Encontra a raiz quadrada de 0.»
- «Qual é a raiz quadrada de 2,25?»

O agente poderá optar por invocar `sqrt`; inspecione os detalhes da chamada à ferramenta para confirmar.
Por exemplo, `sqrt(25)` devolve `5.0`; uma entrada negativa gera um erro `ToolError`.

## Resolução de problemas

Se o cliente não detetar `sqrt`, reinicie o servidor depois de guardar as alterações
e confirme que o cliente inicia a versão atualizada de `server.py`.

## Verifique a sua compreensão

O que acontece se `sqrt` receber um número negativo? Gera um erro `ToolError`
em vez de devolver um resultado numérico.

## ✅ Resumo
Ao concluir este exercício, conseguiu:

- Ampliar o seu servidor MCP da calculadora com uma nova ferramenta de `sqrt` .
- Permitir que o seu agente de IA efetue cálculos de raízes quadradas através de instruções em linguagem natural.
- Praticar a adição de novas ferramentas e o reinício do servidor para integrar funcionalidades adicionais.

Experimente também adicionar outras ferramentas matemáticas, como funções de potenciação ou logaritmos, para continuar a melhorar as capacidades do seu agente!

## O que se segue

Volte à lição do [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->