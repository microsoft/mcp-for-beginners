# Servidor Python de E/S estándar de bajo nivel

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explora un servidor que gestiona solicitudes de herramientas MCP a través de la entrada y salida estándar.
El host inicia el servidor como un subproceso e intercambia mensajes JSON-RPC
(solicitudes y respuestas estructuradas) a través de esos flujos.

## Lo que aprenderás

Usa controladores de bajo nivel para enumerar herramientas y validar llamadas.

## Requisitos previos

Usa CPython **3.13.17** y **mcp==2.3.0**.

## Configurar y ejecutar

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

En macOS o Linux, activa el entorno con `source .venv/bin/activate`.
El servidor espera en stdin. Conéctate con un host MCP moderno usando el ejecutable de
Python de este entorno y la ruta absoluta a `server.py`.
Mantén la salida de diagnóstico en stderr: stdout solo transporta JSON-RPC.
El servidor registra en stderr los nombres y números proporcionados. Usa valores
de ejemplo no confidenciales y revisa los registros antes de compartirlos.

## Lo que aprenderás

El `Server` de bajo nivel recibe los controladores `on_list_tools` y `on_call_tool`,
no decoradores heredados. Expone `add`, `multiply`, `get_greeting` y
`get_server_info`. A diferencia de `MCPServer`, el controlador de bajo nivel debe validar
los argumentos; este ejemplo valida cada llamada según el esquema JSON anunciado.
El esquema describe los nombres y tipos de argumentos esperados.
Los argumentos no válidos y las herramientas desconocidas generan resultados de error explícitos.
Por ejemplo, llamar a `add` con `{"a": 5, "b": 3}` devuelve el texto `8`.

Ejecuta las [pruebas compartidas de Python](../../../tests/python/README.md) desde la
raíz del repositorio. Descubren el subproceso real, llaman a todas las herramientas y
comprueban los metadatos modernos de resultados y los errores de versiones no compatibles.

Patrón de código fuente: [guía oficial de servidores de bajo nivel](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Prueba el servidor

Después de instalar los requisitos de prueba compartidos, ejecuta esto desde la raíz del
repositorio en el mismo entorno de Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Las pruebas seleccionadas deberían pasar. Inician su propio subproceso del servidor, así que
detén el servidor en la primera terminal cuando hayas terminado.

## Solución de problemas

Si fallan las importaciones, activa el entorno que contiene el ejemplo y los
requisitos de prueba compartidos. Si el descubrimiento agota el tiempo de espera en Windows, prueba a establecer
`PYTHONUNBUFFERED=1` en la terminal de pruebas antes de volver a ejecutar el comando.
En PowerShell, establécelo con `$env:PYTHONUNBUFFERED = "1"`.

## Comprueba lo que has aprendido

¿Qué debe hacer este controlador de bajo nivel con los argumentos de las herramientas? Validarlos según
el esquema anunciado antes de ejecutar la herramienta.

## Resumen

El servidor valida las entradas de las herramientas e intercambia mensajes MCP a través de E/S estándar.

## Qué sigue

Continúa con [HTTP transmisible](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->