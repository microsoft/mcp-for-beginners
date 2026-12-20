# Construir flujos de trabajo MCP con Microsoft Foundry Toolkit

Lección anterior del recorrido: [Módulo 07: Lecciones de la adopción temprana](../07-LessonsfromEarlyAdoption/README.md).
Aplica sus conceptos MCP a un agente de navegador, un servidor meteorológico y un
flujo de trabajo autorizado de Git/editor.
Esta lección apunta a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta es una extensión **intermedia** de la ruta para principiantes. Completa las
lecciones anteriores sobre clientes, servidores y herramientas MCP primero. Cada laboratorio toma
**45–90 minutos**, sin contar la configuración del software, descargas y cualquier nube
provisión. Los laboratorios se basan unos en otros; la página Inspector es una
referencia opcional usada por los Laboratorios 2–4.

Un **agente** es una aplicación que usa un modelo y herramientas para llevar a cabo una
tarea. El **anfitrión** ejecuta el agente, un MCP **cliente** lo conecta a un
**servidor**, y el servidor expone capacidades como herramientas. Una herramienta realiza
una operación; un recurso proporciona datos; un prompt proporciona una plantilla de mensaje reutilizable.
Una **implementación** es la instancia con nombre de un modelo en tu proveedor.
Por ejemplo, el agente de Python del laboratorio de navegador es el anfitrión, `mcp.Client` es el
cliente, y el adaptador de navegador es el servidor.
**stdio** conecta un cliente y servidor locales a través de la entrada y salida estándar.
HTTP con transmisión usa solicitudes HTTP en su lugar; `127.0.0.1` es la
dirección de loopback del equipo actual, no una dirección de red pública.

## Ruta de aprendizaje

| Laboratorio | Lo que aprenderás | Ejemplo ejecutable |
| --- | --- | --- |
| [1: Explorar modelos y agentes](lab1/README.md) | Compara implementaciones, diseña prompts y identifica el límite anfitrión/cliente/servidor | No hay servidor MCP en este ejercicio solo de interfaz de usuario |
| [2: Conectar un agente de navegador](lab2/README.md) | Descubre herramientas, automatiza Chromium y traduce llamadas a herramientas a un proveedor de modelos | [Adaptador y agente de navegador](lab2/code/README.md) |
| [3: Construir un servidor meteorológico](lab3/README.md) | Publica herramientas, recursos y prompts tipados; depura stdio y HTTP | [Ejemplo meteorológico](lab3/code/weather_mcp/README.md) |
| [4: Automatizar un flujo de trabajo de desarrollo](lab4/README.md) | Autoriza clonaciones desde GitHub y el lanzamiento del editor; prueba sin escrituras externas | [Ejemplo Git/editor](lab4/code/github_mcp_server/README.md) |

El [video del taller](https://youtu.be/r34Csn3rkeQ) original y las capturas de pantalla
preceden a esta migración. Usa el código y los comandos registrados en el repositorio en lugar de
reconstruir antiguos archivos de plantilla del Toolkit.

## Versiones y requisitos previos

La base reproducible es CPython **3.13.17**, SDK de Python de MCP **2.3.0**,
SDK de Python de OpenAI **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, y el Inspector opcional **2.18.0** con Node.js **26.14.0 LTS**.
Las versiones fijadas del proveedor de modelos y de la biblioteca del navegador son versiones probadas y disponibles,
no afirmaciones de que sean los paquetes publicados más recientes.

Instala Python y Git primero. Para los ejercicios visuales, instala VS Code,
las extensiones de Python y Python Debugger, y
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot es opcional. No se necesita ningún recurso o credencial de Azure para los
flujos predeterminados de navegador/meteorología ni para las pruebas automatizadas.

**Microsoft Foundry** es el nombre de producto actual. Las etiquetas de la IU del Toolkit y
la disponibilidad de los proveedores dependen de la versión de la extensión y de la cuenta. Un nombre de
implementación pertenece a tu recurso; no sustituyas un nombre de modelo de
una captura de pantalla antigua. El agente opcional usa
[Azure OpenAI in Microsoft Foundry Models' v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
en `/openai/v1/`, no en el endpoint retirado de GitHub Models ni en una API de vista previa desactualizada.

## Instalar y probar el módulo completo

Ejecuta estos comandos de PowerShell desde este directorio. Una ruta corta para el entorno virtual
evita el límite de ruta máximo heredado de Windows en la dependencia `pywin32`.
Usa un entorno nuevo en lugar de reutilizar el intérprete de otro proyecto.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Espera un recuento de pruebas distinto de cero y sin fallos. La ejecución por defecto del agente lanza
Chromium, navega a una página incluida y muestra `resultType: "complete"` con
`structuredContent.title` igual a `MCP browser lesson`. No llama a un modelo.
En macOS/Linux, usa `python3`, una ruta corta como `/tmp/mcp10-env`, y el
`bin/python` de ese entorno; los prerrequisitos del sistema de Playwright en Linux pueden requerir
`python -m playwright install --with-deps chromium`.

Los archivos lock comprometidos registran versiones exactas de dependencias y hashes. Como una
alternativa a pip, instala uv **0.13.10** y ejecuta:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Estas son lecciones que se ejecutan desde la fuente, no distribuciones de Python instaladas. Si un
host de paquetes no está disponible, usa un mirror aprobado o resuelve el problema de TLS
; no desactives la verificación de certificados. Consulta
[Configuración del Inspector](inspector/README.md) para su ruta opcional de compilación desde la fuente.

### Cambio de dependencias

Mantén `pyproject.toml`, `uv.lock`, y `requirements.lock` sincronizados. Después de un
cambio intencional en las dependencias, usa la versión documentada de uv para regenerar
ambos archivos de bloqueo desde este directorio:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Actualice la referencia de versiones anterior cuando sea necesario. El flujo de validación de ejemplo
comprueba que el manifiesto coincide con `uv.lock` y que los requisitos verificados mediante hash
coincidan con una exportación congelada. Luego prueba ambas instalaciones documentadas
rutas en entornos limpios separados, incluido el cliente HTTP local/servidor
las pruebas y el flujo predeterminado de página local del agente de navegador. Estas comprobaciones no
verifican el acceso opcional a modelos en vivo, el inicio de sesión de Azure ni las escrituras externas en GitHub.

## Entender la conexión

En estos ejemplos, el descubrimiento permite a un cliente conocer la identidad del servidor,
las versiones soportadas y las capacidades. El cliente usa
`Client(..., mode="2026-07-28")` seguido de
`client.session.send_discover("2026-07-28")`, valida la respuesta tipada,
y la adopta. Esto evita la caché de descubrimiento sintético poblada por
el modo de versión explícita. Comprueba la versión anunciada y nunca vuelve
a `initialize`. El SDK 2.3.0 maneja la versión por solicitud, la capacidad del cliente,
y metadatos de identidad, encabezados HTTP `Mcp-Method`/`Mcp-Name`, identidad del servidor,
sugerencias de caché, y `resultType`. Cada solicitud HTTP es autocontenida; los
ejemplos no usan `Mcp-Session-Id`, SSE reanudable, ni estado de conexión implícito.

Las pruebas ejercitan rutas del SDK para herramientas, recursos y prompts. Usan
meteorología sintética, un repositorio Git local temporal, una invocación de editor capturada
y respuestas simuladas del proveedor. No crean repositorios de GitHub,
abren un editor, despliegan en Azure ni incurren en costes de modelo.

## Conectar y desplegar de forma segura

Prefiere stdio para herramientas de escritorio. HTTP solo se liga a `127.0.0.1`; su Host/Origin
lista blanca está habilitada. Un agente alojado en la nube no puede alcanzar tu loopback
dirección. Los servidores HTTP del laboratorio no tienen autenticación y no son servicios de producción.
No los expongas mediante túneles públicos ni cambies la dirección de enlace
a `0.0.0.0` como atajo.

Para producción, implementa TLS, autorización MCP con tokens ligados a audiencia,
permisos de herramienta por usuario, una lista blanca de orígenes explícita, cuotas, tiempos de espera,
y trabajadores aislados. No reenvíes credenciales de proveedor a servidores MCP ni
aceptes el texto del servidor/página como autoridad para realizar mutaciones. Revisa las
[Mejores prácticas de seguridad de MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
antes del despliegue.

## Solución de problemas

- Si `python --version` no es 3.13.17, instala esa versión y recrea el
  entorno antes de instalar el archivo lock.
- Si Chromium no está instalado, vuelve a ejecutar el comando `playwright install chromium`
  con el mismo intérprete `$python` usado para ejecutar el agente.
- Si el puerto 3001 ya está en uso, detén el otro servidor antes de iniciar el
  siguiente, o configura `PORT` y actualiza la URL del cliente.
- Si `server/discover` supera el tiempo de espera, comprueba la versión de Python, el entorno, y
  los errores del servidor. La ejecución no ha tenido éxito hasta que el descubrimiento se complete.
- Una prueba que usa un fixture no establece que un proveedor en vivo, una clonación de GitHub,
  o un anfitrión de escritorio funcionen. Sigue los pasos opcionales en vivo de cada laboratorio por separado.

## Próximos pasos

Comienza con [Laboratorio 1](lab1/README.md). Después del Laboratorio 4, continúa con
[Módulo 11: Laboratorios prácticos de servidores MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->