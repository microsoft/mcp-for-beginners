# Ejemplo de agente del navegador

Usa CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0** y debugpy **1.8.22** opcional.
Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
El servidor envuelve Playwright directamente en lugar de iniciar un servidor MCP
externo sin versión fijada.

Este es el complemento ejecutable del [Laboratorio 2](../README.md). Inicia un servidor MCP
para una página incluida y un cliente que llama a su única herramienta de solo lectura.
Instala Python 3.13.17 antes de ejecutar los comandos siguientes.

## Instalar y ejecutar

Desde este directorio en PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

La configuración predeterminada sin credenciales usa stdio. Detecta explícitamente el servidor,
imprime el protocolo `2026-07-28` y devuelve un resumen de la página con el título
`MCP browser lesson` y tres encabezados. Chromium navega a
`https://lesson.invalid/`, pero Playwright satisface esa solicitud desde
`lesson.html`; todas las demás solicitudes de red se cancelan.

Para uv, establece `UV_PROJECT_ENVIRONMENT` en la ruta corta dedicada
`$env:TEMP\mcp10-browser-uv` antes de sincronizar. Ejecuta estos comandos:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Consulta las
[notas de configuración y plataforma del módulo](../../README.md#install-and-test-the-complete-module).

## Usar Streamable HTTP

En una terminal, vuelve a este directorio de ejemplo y establece `$python` en el
intérprete del entorno que creaste. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, establece el entorno del proyecto en la misma ruta que usaste para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Inicia el servidor:

```powershell
& $python .\browser_server.py http
```

En una segunda terminal, vuelve a este directorio de ejemplo y establece `$python` en
el intérprete del entorno que creaste. Para pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Para uv, establece el entorno del proyecto en la misma ruta que usaste para `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Después, inicia el cliente con cualquiera de los dos entornos:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` cambia a la vez el listener y la lista de permitidos Host/Origin. Actualiza también la
URL del cliente. El servidor solo se enlaza a la interfaz de loopback; no expongas públicamente este
servidor didáctico sin autenticación. Deténlo con Ctrl+C cuando termines.

## Inferencia opcional de Microsoft Foundry

Usa una implementación existente que admita herramientas. El endpoint debe ser la URL base HTTPS
del recurso, no una URL de proyecto ni una URL que ya termine en `/openai/v1/`.
Establece las credenciales en tu terminal o en un administrador de secretos aprobado, nunca en el control
de código fuente. Por ejemplo:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Esto habilita la inferencia de pago. El cliente llama a la
[API de finalización de chat v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
con el nombre de tu implementación, llamadas asíncronas, sin reintentos automáticos de inferencia
y con un ciclo de herramientas acotado. No usa MCP Sampling ni un endpoint retirado de GitHub Models.
Informa los errores del proveedor en lugar de reemplazar las credenciales faltantes
o las implementaciones no disponibles con un modelo codificado.

## Inspeccionar, depurar y probar

Sigue las [instrucciones compartidas de Inspector](../../inspector/README.md) con
`browser_server.py stdio` o el endpoint HTTP. Llama a `inspect_lesson_page`
con `{}`. Si falta Chromium, se producirá un error de herramienta: ejecuta el comando de instalación del navegador
en lugar de suponer que un navegador del sistema es compatible.

Para usar puntos de interrupción de Python, selecciona este entorno virtual en VS Code y
inicia el script con Python Debugger, o ejecuta:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Conecta el depurador al puerto 5678 y conecta el cliente por separado.
No se incluye ningún perfil de depuración de Toolkit preconfigurado.

Para ejecutar todas las pruebas, crea el [entorno de validación en la raíz del módulo](../../README.md#install-and-test-the-complete-module),
y luego ejecútalas desde el directorio del módulo:

```powershell
& $python -m pytest -q tests
```

Esto cubre la ejecución real del navegador, la detección moderna de stdio/HTTP y los metadatos
del protocolo, los mensajes tipados de herramientas del proveedor y las llamadas no válidas al proveedor. La
inferencia en vivo de Foundry y los hosts visuales requieren una validación interactiva aparte.

## Solución de problemas

- Si la herramienta del navegador indica que falta Chromium, ejecuta
  `& $python -m playwright install chromium` en el mismo entorno.
- Si no se puede establecer la conexión HTTP, inicia primero el servidor, comprueba la URL y el puerto,
  y detén cualquier otro servidor que esté usando ese puerto.
- Si `server/discover` agota el tiempo de espera, comprueba la versión de Python seleccionada y el
  entorno, y busca errores del servidor. Un tiempo de espera agotado significa que la detección no se
  completó; no lo consideres una ejecución exitosa ni uses silenciosamente un protocolo
  anterior. Si stdio sigue sin estar disponible, prueba en su lugar los pasos locales de
  [Streamable HTTP](#use-streamable-http).
- Si `--model` indica que faltan variables de entorno, establece los tres
  valores de `AZURE_OPENAI_...` descritos anteriormente. Comprueba el acceso a la implementación y
  los detalles del error del proveedor en lugar de poner credenciales en archivos fuente.

Vuelve al [Laboratorio 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->