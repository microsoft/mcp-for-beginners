# Búsqueda de documentación y planes de estudio con MCP

Usa el SDK oficial de MCP para Python para buscar documentación y crear un
plan de estudio semana a semana. De forma predeterminada, ambos escenarios de línea de comandos se ejecutan en un servidor
MCP local real, sin credenciales ni acceso a la red después de la instalación.
Los mismos clientes admiten endpoints HTTP Streamable remotos.

Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta solución admite el [caso de documentación](../../README.md), un
ejercicio intermedio estimado en 45–90 minutos, sin contar la configuración. Completa
primero la [introducción al cliente](../../../../03-GettingStarted/02-client/README.md).
El cliente solicita una búsqueda; el servidor local proporciona un pequeño
conjunto seleccionado de referencias. El recorrido a continuación se conecta al servidor local
mediante Streamable HTTP usando `--server`. Sin `--server` (o con
`--server demo`), el cliente inicia el servidor local y se comunica mediante
la entrada y salida estándar (stdio) en su lugar.

## Requisitos previos e instalación

Usa Python 3.10 o posterior. Este ejemplo se probó con Python 3.13.17 y
`mcp==2.3.0`. Desde este directorio:

```shell
python -m venv .venv
```

Activar el entorno:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

No se requiere ningún modelo de Azure OpenAI, credenciales de Azure ni un despliegue de pago.

## Iniciar el servidor sin conexión

Desde este directorio, inicia la demostración en loopback en una terminal con el entorno activado:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Déjalo en ejecución durante los ejercicios y ejecuta los comandos del cliente que aparecen a continuación en un
segundo terminal activado en el mismo directorio. Detén el servidor con Ctrl+C
cuando hayas terminado. Loopback solo acepta conexiones desde tu máquina; esta demostración
no tiene autenticación y no es un despliegue de producción.

## Escenario 1: Buscar documentación

Ejecuta una búsqueda interactiva:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Ingresa `Azure Functions`, `Key Vault` o `MCP`; ingresa `exit` o `quit` para detenerte.
Para una consulta reproducible:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

El servidor `demo_server.py` expone la herramienta `microsoft_docs_search` mediante
`MCPServer`. Busca en un pequeño conjunto seleccionado de referencias y etiqueta
cada respuesta como `OFFLINE DEMO`; no pretende recuperar contenido actualizado de Learn.
Si no hay coincidencias para un tema, muestra el mensaje explícito «No local references match».
Para el comando de consulta única, espera `MCP 2026-07-28: server discovery verified.`
y un resultado `OFFLINE DEMO` que contenga la URL de la descripción general de Azure Functions.

## Escenario 2: Generar un plan de estudio

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omite los argumentos para introducir el tema y la duración de forma interactiva. La duración está
limitada a 1-12 semanas para acotar las solicitudes remotas. El cliente busca
fundamentos en la semana 1, tutoriales en las semanas intermedias y un proyecto/revisión en
la última semana. Un plan de una semana comienza con los fundamentos.

La salida incluye una sección por semana y el contenido de la documentación de la herramienta,
incluidas las URL de origen. Este es un plan determinista basado en búsquedas, **no**
una respuesta generada por un LLM ni un programa de certificación verificado. Los resultados pueden solaparse
entre semanas; la demostración sin conexión tiene deliberadamente solo unas pocas referencias. Revisa
las fuentes y adapta los ejercicios a tus objetivos de aprendizaje.
Para el comando anterior, busca `# Study plan: Azure Functions` y las secciones
`## Week 1` a `## Week 4`. Se rechaza un valor de cero semanas antes de conectarse.

## Solución de problemas

- **`No module named mcp`:** Activa el entorno virtual y vuelve a ejecutar los
  comandos de instalación anteriores con el mismo ejecutable `python`.
- **La activación está bloqueada en PowerShell:** Ejecuta directamente el
  intérprete del entorno virtual con `-m pip` para la instalación y para los comandos del servidor
  y del cliente anteriores, reemplazando `python` por `.\.venv\Scripts\python.exe`.
- **No hay referencias locales coincidentes:** Prueba `Azure Functions`, `Key Vault` o `MCP`.
  La demostración sin conexión no busca temas arbitrarios.
- **Falla la detección remota:** Comprueba la URL y la revisión compatible del proveedor.
  Usa `--legacy-server` deliberadamente solo para un endpoint anterior; no
  demuestra la compatibilidad con el protocolo actual.
- **Falta la herramienta de búsqueda:** Confirma que el servidor seleccionado exponga
  `microsoft_docs_search`; no todos los servidores MCP proporcionan esa herramienta.
- **Se agota el tiempo de espera de la detección local mediante stdio:** En Windows con Python 3.13.14 y
  `mcp==2.3.0`, la demostración predeterminada agotó el tiempo de espera durante `server/discover` en un
  entorno. Configurar `$env:PYTHONUNBUFFERED = "1"` en PowerShell permitió
  que algunas llamadas stdio se completaran en ese entorno, pero no eliminó todos los
  tiempos de espera. Usa el [servidor HTTP de loopback](#start-the-offline-server) en su lugar
  si una llamada sigue fallando. Los resultados pueden variar con otras configuraciones.

## Servidores remotos modernos

Seleccione su propio punto de conexión moderno con `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

El [servidor sin conexión](#start-the-offline-server) anterior es un ejemplo. Manténgalo
vinculado a la interfaz loopback; no tiene autenticación.

El cliente usa **MCP 2026-07-28** explícitamente. Transmite `server/discover`,
valida el `supportedVersions` del servidor, adopta ese resultado, enumera las herramientas y
luego llama a `microsoft_docs_search`. El modo de fecha del SDK por sí solo puede iniciar el descubrimiento
localmente, por lo que `send_discover` explícito es importante al comprobar un servidor.
No existe un protocolo de enlace moderno `initialize`. El SDK proporciona metadatos por solicitud
y encabezados de enrutamiento HTTP, incluidos `Mcp-Method` y `Mcp-Name` para las llamadas a herramientas.

Un descubrimiento rechazado falla con un código de salida del proceso distinto de cero. El cliente nunca
cambia automáticamente a una opción inferior. No se presupone que el contenido de texto sea JSON; los resultados estructurados únicamente
se serializan, y los errores de las herramientas, los resultados vacíos y el contenido no textual no compatible
fallan explícitamente en lugar de convertirse en un plan de estudio satisfactorio.

## Microsoft Learn: Interoperabilidad heredada explícita

El **3 de diciembre de 2026**, una solicitud real del SDK a
`https://learn.microsoft.com/api/mcp` devolvió
`Method 'server/discover' is not available.` La búsqueda en vivo y un plan de dos semanas
solo tuvieron éxito con interoperabilidad heredada explícita, negociando **2025-06-18**.
Eso no demuestra que el servicio externo sea compatible con MCP 2026-07-28.

Las [observaciones de wire del 5 de diciembre](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
conservan el error moderno de descubrimiento y un listado independiente del handshake/catálogo
heredado. Se observaron nuevamente el 2025-06-18, sin llamar a ninguna herramienta. Estas capturas
fechadas complementan, en lugar de reemplazar, la observación del 3 de diciembre.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Estas son llamadas de red de solo lectura. `--legacy-server` imprime la revisión negociada real
en stderr y requiere un punto de conexión seleccionado explícitamente. Úsalo solo cuando
tengas la intención de probar un servidor externo antiguo, no de certificar la compatibilidad moderna.
Cuando el proveedor se actualice, quita la marca y vuelve a ejecutar la comprobación estricta de detección.
No se necesita ninguna clave de API ni cuenta de Azure para estas consultas de Learn.

## Validación reproducible sin conexión

Desde la raíz del repositorio, después de instalar las dependencias de este ejemplo:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Las pruebas inician instancias reales de `MCPServer`, usan el `Client` instalado y
solo inyectan la salida del proveedor de documentación. Las pruebas HTTP inspeccionan las solicitudes que realmente
se envían mediante loopback: descubrimiento, listado/llamadas de herramientas, metadatos de versión,
`Mcp-Method`, `Mcp-Name` y la ausencia de un protocolo de enlace de inicialización o de un encabezado de sesión.
También prueban los subprocesos de la CLI, el valor predeterminado de stdio, el contenido semanal,
los límites de entrada y la propagación de errores. No se conectan a servicios en la nube.

Las pruebas sin conexión no establecen que VS Code, los proveedores autenticados o
las implementaciones de nube de terceros admitan la revisión objetivo.

## Escenario 3: Documentación en el editor

Para configurar Copilot de forma nativa, consulta el ejemplo `mcpServers` en el
[recorrido guiado en el editor](../scenario3/README.md). El archivo de
[configuración](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) usa el formato `servers` gestionado por el editor
únicamente para mantener la compatibilidad con los arneses Local existentes; no lo uses como un
`.mcp.json` raíz del espacio de trabajo nativo. VS Code gestiona su propia compatibilidad de protocolo, así que
la configuración por sí sola no confirma la compatibilidad con la revisión de destino.

## Fuentes

- [SDK oficial de Python en v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementación del cliente](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementación del descubrimiento de sesiones](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionado de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Servidor MCP de Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Qué sigue

Vuelve al [estudio de caso](../../README.md#check-your-understanding) para comparar
las búsquedas locales y remotas, o prueba la [rama opcional de VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->