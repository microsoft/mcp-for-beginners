# Transmitir el progreso de MCP por HTTP

Esta lección está dirigida a [la especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor y un cliente HTTP locales que informan del progreso durante una llamada a una herramienta.

## Qué aprenderás

Recibe notificaciones de progreso asociadas a la solicitud mediante HTTP transmisible.
Estas notificaciones pertenecen a la solicitud de herramienta que las activó.

## Requisitos previos

Usa CPython **3.13.17** y **mcp==2.3.0**.

## Configuración y ejecución

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

En macOS o Linux, activa el entorno con `source .venv/bin/activate`.
En una segunda terminal que use el mismo entorno, ejecuta `python client.py`.
El punto de conexión es `http://127.0.0.1:8000/mcp`.
Espera informes de progreso crecientes `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, seguidos
de los nombres de archivo procesados y el mensaje `hello`.

## Qué aprenderás

`process_files` simula el trabajo; no lee archivos del disco.
`ctx.report_progress` envía notificaciones como eventos enviados por el servidor (SSE) en la
respuesta POST HTTP. Una ruta `/stream` normal de FastAPI no es una implementación de MCP
y no se usa aquí. En este ejemplo no se ofrece el antiguo `welcome.html`.


El servidor no tiene estado: cada solicitud lleva su propio contexto de protocolo. Solo se
enlaza a la interfaz de bucle local (la máquina local) y valida los encabezados Host y Origin
para limitar las direcciones y los orígenes del navegador que acepta.
El cliente usa la detección moderna y metadatos por solicitud. No envía
`initialize`, no usa un encabezado de sesión ni abre una transmisión GET independiente.
No habilites `json_response=True` si necesitas transmitir el progreso.
Esta lección local sin autenticación no es una implementación en Internet; antes de
exponer un punto de conexión a otros usuarios, continúa con la lección sobre autorización.

Ejecuta las [pruebas compartidas de Python](../../../tests/python/README.md) desde la
raíz del repositorio. Verifican el progreso HTTP real, los encabezados de enrutamiento, los errores
de versión y los valores Host/Origin rechazados.

Patrones de origen: [progreso del SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
y [HTTP transmisible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor siga ejecutándose en la
primera terminal y que el puerto 8000 no esté ya en uso. Si fallan las importaciones,
activa el entorno donde instalaste los requisitos.

## Comprueba lo que has aprendido

¿`process_files` lee archivos del disco? No. Simula el trabajo e informa del
progreso para los nombres proporcionados.

## Resumen

El cliente recibe progreso asociado a la solicitud mientras se ejecuta el servidor HTTP local.

## Qué sigue

Continúa con [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->