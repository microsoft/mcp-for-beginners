# Evidencia de validación

Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Fecha de validación: **2026-12-03 UTC**. Entorno: Windows x64, entorno virtual
**CPython 3.13.17** aislado, **mcp 2.3.0** oficial.

## Reproducir las comprobaciones

Desde `11-MCPServerHandsOnLabs/solution`, usa:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

El entorno virtual se creó usando el intérprete CPython 3.13.17 seleccionado.
Las dependencias se instalaron correctamente con pip normal y la verificación de
certificados, después de que fallara el protocolo de enlace TLS de descarga de paquetes de uv.
No se usaron paquetes globales ni opciones para omitir TLS.

## Evidencia observada

| Comprobación | Resultado y límites |
| --- | --- |
| Restauración de dependencias | PASS en un entorno nuevo y aislado usando los requisitos fijados |
| Suite de pytest predeterminada | PASS: **39 passed, 1 skipped**, con las advertencias tratadas como errores (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); no quedan advertencias de obsolescencia del SDK |
| Coherencia de dependencias | PASS: `python -m pip check` no informa de requisitos incumplidos |
| Compilación de Python | PASS: el código fuente de ejecución y las pruebas compilan |
| Lint de Markdown | PASS: markdownlint-cli2 0.24.2, 17 archivos Markdown, cero problemas; las líneas largas de tablas/código están exentas por la configuración específica del módulo |
| Ejemplos de PowerShell | PASS: todos los bloques de PowerShell se analizaron con el analizador nativo de PowerShell; los comandos externos no se ejecutaron solo porque se puedan analizar |
| Enrutamiento de herramientas del SDK oficial | PASS para las cinco herramientas, ambos modos de búsqueda, validación, almacenes denegados, cancelación y casos de error de dependencias; el descubrimiento explícito por cable valida/adopta la respuesta del servidor y comprueba la versión seleccionada |
| JSON-RPC por Stdio | PASS: descubrimiento, tipos de resultado requeridos, error de versión no compatible `-32022`, error de recurso inexistente `-32602`, MRTR, registro del operador en stderr y ninguna notificación de registro de protocolo incluso cuando se proporciona `logLevel` |
| Límite de base de datos | PASS con un grupo inyectado: contexto de tenant local a la transacción, valores SQL enlazados, reversión/liberación ante errores y cancelación |
| Límite del proveedor | PASS con un cliente HTTP real y transporte inyectado: implementación, ámbito, cuerpo de solicitud, validación de vectores y errores con datos sensibles ocultos |
| Ejemplos de documentos | Los fragmentos de código fuente de Python y las comprobaciones de sintaxis/estructura de SQL/configuración se ejecutan en la suite de pytest predeterminada; no se trata de ejecutar servicios externos |
| Inspector 2.17.0 | PASS: `tools/list` y `tools/call` modernos para las cinco herramientas contra la aplicación/router stdio real con dependencias externas exclusivas de las pruebas |

Inspector se compiló a partir del código fuente de la versión oficial 2.17.0 en
`2069a1a4d8c777360621f4c90c04017012bd5fae`, usando Node.js **26.14.0**.
Esto constituye **evidencia de interoperabilidad de una compilación desde el código fuente**,
no una afirmación de que se haya instalado el artefacto npm publicado. La invocación de CLI usó el intérprete de Python
de la aplicación y
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern` y
`--connect-timeout 15000`. Después, se llamó a cada herramienta con `--method tools/call`,
su `--tool-name` y un `--tool-args-json` explícito.

El SDK marca como obsoleto su asistente de notificaciones de registro (SEP-2577). La
aplicación ya no lo llama: la herramienta de informes registra un recuento de filas saneado
mediante el módulo `logging` de Python en stderr. Antes de este cambio, la suite
emitía cuatro mensajes `MCPDeprecationWarning` desde la llamada al asistente; ahora pasa limpiamente
con las advertencias tratadas como errores. La prueba del protocolo stdio comprueba
que no se envíe ningún `notifications/message` incluso cuando una solicitud proporciona
`io.modelcontextprotocol/logLevel`, que aparezca la línea en stderr y que no exista ninguna
modificación persistente del nivel de registro.

### Revalidación del cambio de registro del 2026-12-04

La suite se volvió a ejecutar el 2026-12-04 UTC con CPython 3.13.17 y el archivo
`mcp 2.3.0` fijado. `httpx2` se resolvió en **2.16.2** en vez de la versión fijada
**2.17.0**: el índice de paquetes accesible llegaba hasta 2.16.2 y el servidor de archivos
de PyPI no completó el protocolo de enlace TLS desde esa máquina. `mcp 2.3.0` solo requiere
`httpx2>=2.10.0`, pero la versión exacta fijada **2.17.0 NO ESTÁ VERIFICADA** aquí. No se
usaron opciones para omitir TLS ni instalaciones globales. Inspector **no** se volvió a ejecutar para
este cambio de registro; la evidencia de Inspector anterior es previa a este cambio.

## Regresión del descubrimiento en modo fijo

El SDK 2.3.0 precarga el descubrimiento sintético para `Client(mode="2026-07-28")`;
`session.discover()` puede devolverlo sin enviar una solicitud. El ejemplo y
las pruebas de protocolo ahora llaman a `send_discover("2026-07-28")`, validan la respuesta sin procesar
como `DiscoverResult`, la adoptan y comprueban `session.protocol_version`.

La nueva prueba de regresión del punto de entrada del ejemplo falló con el cliente original:
no observó ninguna solicitud de descubrimiento. Pasa con el cliente corregido mediante
el enrutamiento real del SDK. Las comprobaciones específicas de protocolo, stdio y documentos dieron
**24 passed** (en ese momento con cuatro advertencias del asistente de registro del SDK, ya eliminadas):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

La suite completa se volvió a ejecutar con el resultado anterior. La evidencia de Inspector
sigue siendo independiente; Inspector no se volvió a ejecutar para esta corrección del cliente de Python.

## Elementos explícitamente no verificados

- **PostgreSQL/pgvector/RLS en vivo:** no hay una base de datos de prueba configurada y sembrada.
  `test_live_database.py` la omite explícitamente si no se proporciona `TEST_DATABASE_URL`.
  Las simulaciones y el analizador SQL no cuentan como prueba de RLS.
- **Foundry:** no hay un endpoint activo, una implementación ni credenciales de Azure; la ingesta real,
  la autorización del proveedor, la calidad de similitud, la latencia y el comportamiento de cuotas no están verificados.
- **VS Code:** no se probó la interacción con la aplicación de escritorio ni la interoperabilidad exacta con la compilación del host.
- **Contenedores:** no se validó la compilación/ejecución de Docker ni la imagen base/plataforma.
- **Nube:** no se probó la implementación de Azure, la autorización del servidor/gateway HTTP,
  la alta disponibilidad/conmutación por error de PostgreSQL, la recepción en Application Insights ni se midió el costo en la nube.
- **Carga/copia de seguridad:** no se realizó ninguna prueba comparativa a escala de producción ni una prueba activa de copia de seguridad/restauración.

Estos son ejercicios de aceptación externos con requisitos previos claros, no motivos
para dejar la aplicación MCP ejecutable usando un protocolo anterior. El
[mapa de la lección/código fuente](../README.md) distingue la implementación del trabajo guiado
del operador.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->