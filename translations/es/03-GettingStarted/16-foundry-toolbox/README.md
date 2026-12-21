# ¿Qué es Foundry Toolbox?

**Opcional: se requiere la nube.** Esta lección queda fuera del itinerario gratuito para principiantes.

**Nivel:** Intermedio; opcional. **Tiempo estimado:** 15 minutos para los
pasos prácticos si ya tienes un toolbox; de 30 a 45 minutos incluida la
lectura. **Requisito previo:** [Crear un cliente](../02-client/README.md),
[Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md), y
[Toolkit vs. Toolbox vs. puente](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Ruta opcional:** Después de [Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md);
vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

> [!WARNING]
> **Requiere Azure (recursos de pago).** Necesitas una suscripción de Azure, un proyecto de
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> con un toolbox y un modelo implementado. Estos recursos pueden generar cargos
> mientras existan. Omite esta lección si sigues el itinerario gratuito para
> principiantes; nada de lo que viene después en el curso depende de ella.

<!-- Separate callouts. -->

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el endpoint hospedado:** Ese objetivo se aplica al código local y las
herramientas de este curso, no al servicio hospedado de Microsoft. Esta lección no certifica qué revisión de MCP utiliza el endpoint de Foundry Toolbox hospedado, y el curso no ha
probado ese endpoint con
. Antes de confiar en cualquier `2026-07-28`comportamiento, consulta la `2026-07-28`
documentación de Foundry Toolbox
[y la versión del protocolo que realmente negocie tu cliente; el](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
script del paso 3
[la imprime. Sigue tu progreso en](#step-3-list-tools-with-python) .
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpia los recursos al terminar

Esta lección solo lee datos de un toolbox, así que no crea recursos. Si
creaste un toolbox o proyecto solo para esta lección, elimínalo después para
dejar de pagar por él:

1. Borra el token de acceso de tu shell (consulta [el paso 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` en PowerShell o `unset TOKEN` en bash.
2. Elimina el toolbox con la
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 o posterior y la `microsoft.foundry` extensión), o elimínalo
   desde la pestaña Toolboxes de Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Después de eliminar un toolbox, su endpoint deja de funcionar.
3. Si creaste un grupo de recursos solo para esta lección, elimina el grupo de recursos
   en Azure Portal o ejecuta `azd down` desde la carpeta del proyecto que
   lo creó. `azd down` elimina permanentemente todo lo que hay en ese grupo de recursos,
   así que no lo ejecutes en un proyecto compartido o existente. Consulta
   [Limpiar los recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Qué aprenderás

Al final de esta lección, podrás:

- Explicar qué es un toolbox de Foundry y qué tipos de herramientas puede agrupar.
- Describir cómo se conectan los agentes a un toolbox.
- Iniciar sesión con Microsoft Entra ID y enumerar las herramientas de un toolbox con MCP Inspector
  y con un cliente MCP de Python.
- Explicar por qué `require_approval=always` no detiene una llamada a una herramienta por sí solo.

## Toolkit, Toolbox y puente son cosas diferentes

**Foundry Toolkit** es una extensión de VS Code. **Foundry Toolbox** es un endpoint MCP administrado
en un proyecto de Foundry; es lo que abarca esta lección. El
**puente MCP** de la [lección 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
es un patrón del curso en el que tu propio código pasa herramientas MCP a un agente. Consulta
la [tabla comparativa](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) y el
glosario [.](../../00-Introduction/glossary.md#foundry-toolbox).

## ¿Qué es un toolbox?

Un [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
es un conjunto seleccionado de herramientas que Foundry expone a través de **un único endpoint compatible con
MCP.**. Lo creas una vez en un proyecto de Foundry, y cualquier agente o cliente MCP
con acceso puede descubrir y usar sus herramientas. Las credenciales de cada herramienta se encuentran
en las conexiones del proyecto, no en el código de tu agente.

Cada cambio en un toolbox crea una **versión inmutable.**. La primera versión
se convierte en la `default_version`predeterminada; las versiones posteriores deben promocionarse antes de que los agentes
puedan verlas.

### Tipos de herramientas que puede agrupar un toolbox

Según la [lista de herramientas compatibles](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
, un toolbox puede combinar:

- [Servidores MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  incluidos los [servidores MCP administrados que usan espacios de nombres de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Versión preliminar**)
- [Herramientas de OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [De agente a agente ((A2A)) herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Búsqueda web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), intérprete de código, búsqueda de archivos, navegador
  automatización, Fabric IQ, Work IQ y la herramienta de recordatorios
- [Búsqueda de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  que agrega `tool_search` y `call_tool` funciones auxiliares para toolboxes grandes
- [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Versión preliminar**)

Algunas herramientas de agente no se pueden incluir en un toolbox, como
[la llamada a funciones](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
. No todos los tipos de herramientas están disponibles en todas las regiones o con todos los modelos.

## Cómo se conecta un toolbox a los agentes

El toolbox es un servidor MCP al que se accede mediante HTTP transmitible. Los clientes envían un
token de portador de Microsoft Entra para el ámbito `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descripción textual alternativa:* un agente o cliente MCP envía solicitudes MCP con un token de Entra
a un único endpoint de toolbox. El toolbox reenvía cada llamada al servidor MCP,
herramienta de OpenAPI, agente A2A o herramienta integrada correspondiente, usando las credenciales
almacenadas en las conexiones del proyecto.

Formas habituales de conectarse:

- **Agentes hospedados** con las integraciones mantenidas por Microsoft para
  [Python y .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consulta [agentes hospedados](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** con [Usar Foundry Toolbox con LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Cualquier cliente MCP**, como MCP Inspector o el cliente de Python de esta
  lección, para comprobar qué herramientas expone un toolbox.

Un toolbox tiene dos [patrones de endpoint:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Endpoint | Uso |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Conectar agentes; siempre sirve la `default_version` |
| Desarrollador | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Probar una versión específica antes de promocionarla |

`{project_endpoint}` tiene este aspecto:
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### La aprobación es responsabilidad de tu agente

Un toolbox puede marcar una herramienta como `require_approval=always`. El endpoint **no
bloquea las llamadas** `tools/call` a esa herramienta: un agente puede seguir llamándola sin que nadie
lo autorice. El código de tu agente debe mostrar al usuario el nombre de la herramienta y sus
argumentos, esperar a que acepte y solo entonces realizar la llamada. Un prompt del sistema por sí solo
no impone esto. Consulta
[Imponer la aprobación de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
la guía de aprobación de [Agregar un LLM a tu cliente](../03-llm-client/README.md),
y la aprobación tipada de la`yes` lección 5.13
[.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Enumerar herramientas no las ejecuta. Los ejemplos de esta lección solo enumeran herramientas.

## Antes de empezar

Necesitas:

- Un proyecto existente de Foundry que ya tenga un toolbox. Para crear uno, sigue
  [Crear y administrar un toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  o la [guía de inicio rápido de toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- El **rol Foundry User** en el proyecto
  ([requisitos previos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- La [CLI de Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  con la sesión iniciada `az login` en el inquilino propietario del proyecto.
- Node.js 26.14.0 LTS para MCP Inspector y Python 3.13 para el cliente de Python.

### Obtener el endpoint del toolbox

Usa el endpoint de **consumidor** . Cualquiera de estas opciones sirve:

- En VS Code, selecciona **Foundry Toolkit** en la barra de actividad. En
  **Mis recursos**, , expande tu proyecto y luego **Herramientas**. En la pestaña **Toolboxes**
  , copia el valor de la columna **URL del endpoint** .
- O ejecuta `azd ai toolbox show <toolbox-name>` y construye la URL a partir del
  patrón de consumidor anterior.

Guárdala en una variable de entorno. En PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

En bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Paso 1: Iniciar sesión y obtener un token

Inspector necesita un token de portador. Obtén un token de Entra de corta duración para Foundry y
guárdalo en una variable de entorno. Nunca incluyas un token en la URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Trata el token como una contraseña. No lo imprimas, compartas ni confirmes en el repositorio.
> Los tokens escritos en la línea de comandos pueden terminar en el historial del shell o en las listas de procesos,
> así que borra la variable cuando termines (; consulta
> [Limpiar los recursos](#clean-up-when-you-finish)).

## Paso 2: Enumerar herramientas con MCP Inspector

Ejecuta la CLI de Inspector fijada a una versión específica contra el toolbox. Envía `tools/list` la solicitud
e imprime el resultado.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Cada herramienta del resultado tiene un `name`, un `description`, una `inputSchema`y,
para las herramientas del toolbox, un valor de `_meta.tool_configuration.require_approval` .
Inspector oculta los encabezados confidenciales al imprimirlos. Para ver más
opciones de Inspector, consulta [Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md).

## Paso 3: Enumerar herramientas con Python

El [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script inicia sesión con
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, que reutiliza tu `az login` sesión. Se conecta al toolbox, enumera todas las herramientas
e imprime el nombre, la configuración de aprobación y la descripción de cada una. Nunca
llama a una herramienta ni imprime el token.

Desde la carpeta `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

El script lee `TOOLBOX_ENDPOINT` desde el entorno. También puedes copiar
`.env.example` en `.env` y pegar ahí el endpoint; `.env` Git lo ignora. Si falta la variable, el script se detiene antes de iniciar sesión.
Si la variable no está definida, el script se detiene antes de iniciar sesión.

La parte principal del script envía el token como encabezado y solicita las herramientas:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` permite que el cliente recurra al protocolo de conexión anterior cuando
un servidor lo necesita. El script imprime la versión del protocolo que el cliente realmente
negoció, para que puedas ver cuál usó el toolbox.

Salida de ejemplo (solo ilustrativa; los nombres, la versión y las descripciones de tus herramientas
serán diferentes):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Si se usara `send_email` por un agente, el código de este tendría que pedirle al
usuario permiso antes de llamarla.

## Otros lenguajes

Microsoft mantiene integraciones de toolbox solo para **Python y .NET** , así que esta
lección no incluye ejemplos de TypeScript, Java ni Rust. Para llamar a un toolbox desde
otro lenguaje, tendrías que usar un cliente MCP HTTP transmitible estándar, obtener tu propio
token de Entra para `https://ai.azure.com/.default`y programar por tu cuenta el
contrato de tiempo de ejecución del agente hospedado
([Usar un toolbox con un agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Se planean ejemplos para otros lenguajes cuando sea posible mostrarlos sin
código de inicio de sesión personalizado.

## Solución de problemas

| Síntoma | Qué comprobar |
| --- | --- |
| HTTP 401 | El token ha caducado o se usó un ámbito incorrecto. Obtén un token nuevo para `https://ai.azure.com/.default`. |
| HTTP 403 | Hay dos comprobaciones de acceso: tu identidad al llamar al toolbox y el toolbox al llamar a cada herramienta posterior. Comprueba primero el proyecto, la versión y tu rol; consulta [Autenticación de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| No hay herramientas o hay menos de las esperadas | Comprueba el nombre del toolbox y que la versión predeterminada tenga las herramientas. Para las herramientas MCP, A2A u OpenAPI, comprueba sus conexiones y permisos. Es posible que las herramientas integradas aún se estén aprovisionando; espera unos segundos y vuelve a intentarlo. |
| Las herramientas de una nueva versión no aparecen | El punto de conexión del consumidor solo sirve la versión predeterminada. [Promueve la versión](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), o pruébala con el punto de conexión para desarrolladores. |
| ¿Algo más? | Consulta [Solución de problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) y [diagnóstico de errores de detección](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nunca incluyas tokens en las solicitudes de soporte. |

## Comprueba lo que has aprendido

1. ¿Cuál es el punto de conexión MCP administrado: Foundry Toolkit o Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit es la extensión de VS Code.*
2. Una herramienta está marcada `require_approval=always`. ¿Se negará la toolbox a ejecutar una
   `tools/call` que nadie haya aprobado? *No. El código de tu agente debe preguntarle al usuario
   primero.*
3. ¿Por qué usar el punto de conexión del consumidor en los agentes? *Siempre sirve la versión predeterminada
   , así que puedes promover una versión nueva sin cambiar el código del agente.*

## Resumen y siguiente paso

Una toolbox de Foundry reúne muchos tipos de herramientas detrás de un punto de conexión MCP, con inicio de sesión
mediante Microsoft Entra ID. Has enumerado sus herramientas con Inspector y Python
sin ejecutar ninguna. Recuerda [limpiar](#clean-up-when-you-finish),
y luego volver a [la ruta de aprendizaje](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->