# Ejemplo de calculadora MCP en Python

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17** y **mcp==2.3.0**.

Este ejemplo opcional acompaña a [tu primer servidor](../../01-first-server/README.md).
Expone cuatro herramientas aritméticas mediante una conexión stdio local; no
requiere un servicio de IA ni una clave de API.

## Qué aprenderás

Ejecuta una calculadora local e identifica cómo informa de una división no válida.

## Requisitos previos

Repasa la lección sobre el primer servidor de arriba y usa CPython 3.13.17 con el
SDK de Python de MCP.

## Configuración y ejecución

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

En macOS o Linux, activa el entorno con `source .venv/bin/activate`.
El servidor espera JSON-RPC en stdin. Configura un host MCP moderno con
el ejecutable de Python de este entorno y la ruta absoluta del script.
Es normal que el proceso espere a un cliente en lugar de mostrar una página web.
Pulsa Ctrl+C para detenerlo.

## Qué aprenderás y verificarás

El SDK genera esquemas para `add`, `subtract`, `multiply` y `divide`.
Cada esquema describe las entradas esperadas por la herramienta. Stdio significa que el cliente y
el servidor se comunican mediante la entrada y la salida estándar.
La división por cero produce `isError: true`; no es una cadena con apariencia de éxito.
El ejemplo usa los mecanismos nativos de descubrimiento y metadatos del SDK, no
envoltorios personalizados de flujos que inyecten versiones o reescriban respuestas de error.

Desde la raíz del repositorio:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Consulta la [matriz de pruebas compartida](../../tests/python/README.md) para ver la cobertura
del protocolo y las limitaciones. `test_calculator.py` también se ejecuta de forma independiente con pytest.

## Solución de problemas

Si Python no puede importar `mcp`, activa el entorno virtual e instala
`requirements.txt` desde el directorio de este ejemplo. Si falta `pytest`, instala
los requisitos de prueba que se indican arriba. Un host debe iniciar el servidor como un
subproceso stdio en lugar de conectarse a un puerto HTTP.

Patrón de código fuente: [herramientas oficiales del SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Comprueba lo que has entendido

¿Qué ocurre cuando el divisor es cero? La herramienta devuelve un resultado de error.

## Resumen

El servidor local expone cuatro herramientas aritméticas y rechaza la división por cero.

## Qué sigue

Continúa con [tu primer cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->