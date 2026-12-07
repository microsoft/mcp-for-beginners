
# 📘 Solución de la tarea: Ampliar tu servidor Calculator MCP con una herramienta de raíz cuadrada

Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Completa primero el [ejercicio de Foundry Toolkit](../README.md). El fragmento de
Python siguiente amplía un servidor de calculadora; no es una aplicación completa
hasta que añadas un bloque de inicio.

## Qué aprenderás

Registrar una herramienta de raíz cuadrada y gestionar entradas negativas.

## Requisitos previos

Usa Python 3.13.17 y el entorno descrito en la
[configuración de la calculadora en Python](../../samples/python/README.md).

## Descripción general
En esta tarea, mejoraste tu servidor Calculator MCP añadiendo una nueva herramienta que calcula la raíz cuadrada de un número. Esta incorporación permite que tu agente de IA responda consultas matemáticas más avanzadas, como «¿Cuál es la raíz cuadrada de 16?» o «Calcula √49», mediante instrucciones en lenguaje natural.

## 🛠️ Implementación de la herramienta de raíz cuadrada
Para añadir esta funcionalidad, definiste una nueva función de herramienta en tu archivo server.py. Esta es la implementación:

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

Para ejecutar este ejemplo como servidor stdio, guarda el código como `server.py` y añade:

```python
if __name__ == "__main__":
    server.run()
```

Usa la [configuración de la calculadora en Python](../../samples/python/README.md) para crear un
entorno virtual e instalar el SDK fijado. Inicia `python server.py` desde
el directorio que contiene tu archivo. Espera a un cliente MCP en la entrada
estándar; no abre una página web.

## 🔍 Cómo funciona

- **Importación del módulo `math`**: Para realizar operaciones matemáticas que van más allá de la aritmética básica, Python proporciona el módulo integrado `math`. Este módulo incluye una variedad de funciones y constantes matemáticas. Al importarlo mediante `import math`, obtienes acceso a funciones como `math.sqrt()`, que calcula la raíz cuadrada de un número.
- **Definición de la función**: El decorador `@server.tool()` registra la función `sqrt` como una herramienta a la que puede acceder tu agente de IA.
- **Parámetro de entrada**: La función acepta un único argumento `a` de tipo `float`.
- **Gestión de errores**: Si `a` es negativo, la función genera una excepción `ToolError`
  en lugar de llamar a `math.sqrt()` con un valor no admitido. Inspecciona el
  resultado de la herramienta en tu cliente para ver cómo se presenta el error.
- **Valor devuelto**: Para las entradas no negativas, la función devuelve la raíz cuadrada de `a` usando el método integrado `math.sqrt()` de Python.

## 🔄 Reinicio del servidor
Después de añadir la nueva herramienta `sqrt`, es esencial reiniciar tu servidor MCP para que el agente reconozca y pueda usar la nueva funcionalidad.

## 💬 Ejemplos de instrucciones para probar la nueva herramienta
Aquí tienes algunas instrucciones en lenguaje natural que puedes usar para probar la funcionalidad de raíz cuadrada:

- «¿Cuál es la raíz cuadrada de 25?»
- «Calcula la raíz cuadrada de 81».
- «Encuentra la raíz cuadrada de 0».
- «¿Cuál es la raíz cuadrada de 2.25?»

Es posible que el agente decida invocar `sqrt`; inspecciona los detalles de la llamada a la herramienta para comprobarlo.
Por ejemplo, `sqrt(25)` devuelve `5.0`; una entrada negativa genera `ToolError`.

## Solución de problemas

Si el cliente no ve `sqrt`, reinicia el servidor después de guardar los cambios
y comprueba que el cliente inicia la versión actualizada de `server.py`.

## Comprueba lo que has aprendido

¿Qué sucede si `sqrt` recibe un número negativo? Genera `ToolError`
en lugar de devolver un resultado numérico.

## ✅ Resumen
Al completar esta tarea, has:

- Ampliado tu servidor Calculator MCP con una nueva herramienta `sqrt`.
- Permitido que tu agente de IA realice cálculos de raíces cuadradas mediante instrucciones en lenguaje natural.
- Practicado cómo añadir nuevas herramientas y reiniciar el servidor para integrar funcionalidades adicionales.

¡No dudes en seguir experimentando y añadir más herramientas matemáticas, como funciones de exponenciación o logarítmicas, para ampliar aún más las capacidades de tu agente!

## Qué sigue

Vuelve a la [lección de Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->