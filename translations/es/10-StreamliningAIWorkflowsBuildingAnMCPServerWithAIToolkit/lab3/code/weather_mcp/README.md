# Servidor MCP del clima

Aprende sobre herramientas tipadas, recursos e instrucciones.
Esta lección tiene como objetivo [la especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa CPython **3.13.17**, MCP SDK **2.3.0**, debugpy opcional **1.8.22**,
y el Inspector opcional **2.18.0**. Los datos meteorológicos son un conjunto de datos de prueba determinista,
no un pronóstico en tiempo real; no se necesita una cuenta meteorológica externa.

Este es el complemento ejecutable del [Laboratorio 3](../../README.md). Una herramienta ejecuta
la consulta meteorológica, un recurso explica los datos de prueba y un prompt proporciona una
solicitud reutilizable para un modelo.

## Instalar y ejecutar

Desde este directorio en PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Mantén el servidor en ejecución. Su endpoint es `http://127.0.0.1:3001/mcp`.
Para usar stdio, ejecuta `& $python .\src\__init__.py stdio` mediante un cliente
MCP; stdout está reservado para los mensajes del protocolo. Detén el servidor HTTP con
Ctrl+C cuando termines.

Para uv, establece `UV_PROJECT_ENVIRONMENT` en una ruta corta dedicada, como
`$env:TEMP\mcp10-weather-uv`. Para usar la resolución transitiva confirmada en el repositorio, ejecuta
`uv sync --frozen --extra dev
--python 3.13.17` y luego `uv run --frozen python src/__init__.py http`.
Consulta las [notas de configuración y plataforma del módulo](../../../README.md#install-and-test-the-complete-module).

## Ejercitar todas las capacidades

Sigue la [configuración compartida de Inspector](../../../inspector/README.md) en lugar de
instalar el antiguo paquete de dependencias de Inspector 2.0. Es opcional y no forma
parte de las dependencias de ejecución del servidor.

| Operación | Entrada | Resultado esperado |
| --- | --- | --- |
| `server/discover` | Sin argumentos | Incluye `2026-07-28` e identidad del servidor |
| `tools/list` | Sin argumentos | `get_weather` con esquemas de entrada y salida |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny` y una fuente de datos sintéticos |
| `resources/read` | `weather://guide` | Explica los datos de prueba |
| `prompts/get` | `weather_report`, Seattle | Advertencia sobre los datos sintéticos |

Enumera los recursos y prompts antes de leerlos. Las ubicaciones vacías producen un
resultado de herramienta con `isError: true`; los recursos faltantes usan el error JSON-RPC
`-32602`. El SDK proporciona `resultType` obligatorios, metadatos de identidad y
sugerencias de caché sin serialización personalizada del protocolo.

Para Agent Builder, agrega manualmente el endpoint local de Streamable HTTP y
selecciona una implementación disponible. No se proporciona configuración de `.aitk` ni conexión
automática. Un agente alojado en la nube no puede acceder a tu servidor de loopback.

## Depurar y probar

Detén el listener existente, selecciona este entorno en VS Code e inicia:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Conecta Python Debugger a `127.0.0.1:5678`, establece un punto de interrupción en `get_weather`,
y conecta Inspector por separado. No hay ningún perfil de lanzamiento compuesto
preconfigurado. Para la validación automatizada, instala el
[entorno de pruebas en la raíz del módulo](../../../README.md#install-and-test-the-complete-module),
y luego ejecuta desde el directorio del módulo:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Las pruebas cubren la herramienta meteorológica, el recurso y el prompt mediante el SDK real.
La depuración visual y las conexiones de Agent Builder requieren una comprobación interactiva.

## Configurar HTTP de forma segura

Establece `PORT` antes del inicio para seleccionar otro puerto y actualiza la URL del cliente.
El servidor solo acepta el Host/Origin de loopback correspondiente. No tiene
autenticación: no lo publiques mediante un túnel ni lo vincules públicamente.
Para autorización de producción, TLS, aislamiento y permisos por usuario, consulta
el [límite de despliegue](../../../README.md#connect-and-deploy-safely).

## Solución de problemas

- Si el listener no puede iniciarse porque el puerto 3001 está ocupado, detén el otro
  servidor o establece `PORT` y actualiza la URL del cliente.
- Si Inspector no puede conectarse, comprueba que el servidor esté en ejecución y que hayas
  seleccionado HTTP para la URL de loopback o stdio para el comando de Python.
- Si una herramienta indica que la ubicación no es válida, proporciona una cadena no vacía de como máximo
  120 caracteres. Un recurso faltante es un error de protocolo, no datos meteorológicos.

Vuelve al [Laboratorio 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->