# ¿Qué es Foundry Toolbox?

**Opcional: requiere la nube.** Esta lección queda fuera del itinerario gratuito para principiantes.

**Nivel:** Intermedio; opcional. **Tiempo estimado:** 15 minutos para los
pasos prácticos si ya tienes una caja de herramientas; de 30 a 45 minutos incluida la
lectura. **Requisitos previos:** [Crear un cliente](../02-client/README.md),
[Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md), y
[Toolkit, Toolbox y puente: diferencias](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Itinerario opcional:** Después de [Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md);
vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

> [!WARNING]
> **Requiere Azure (recursos de pago).** Necesitas una suscripción de Azure, un
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> proyecto con una caja de herramientas y un modelo implementado. Estos recursos pueden generar costes
> mientras existan. Omite esta lección si sigues el itinerario gratuito para
> principiantes; nada de lo que viene después en el curso depende de ella.

<!-- Separate callouts. -->

> Esta lección está orientada a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el punto de conexión hospedado:** Esa versión de referencia se aplica al código local y a las
herramientas de este curso, no al servicio hospedado de Microsoft. Esta lección no certifica qué revisión de MCP
utiliza el punto de conexión hospedado de Foundry Toolbox, y el curso no ha
probado ese punto de conexión con `2026-07-28`. Antes de depender de cualquier `2026-07-28`
comportamiento, consulta la
[documentación de Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
y la versión del protocolo que tu cliente negocia realmente; el
[script del paso 3](#step-3-list-tools-with-python) la muestra. Sigue el progreso en
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpia los recursos al terminar

Esta lección solo lee una caja de herramientas, por lo que no crea recursos. Si
creaste una caja de herramientas o un proyecto solo para esta lección, elimínalo después para
dejar de pagar por él:

1. Borra el token de acceso de tu shell (consulta el [paso 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` en PowerShell, o `unset TOKEN` en bash.
2. Elimina la caja de herramientas con
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 o posterior con la `microsoft.foundry` extensión), o elimínala
   desde la pestaña Toolboxes de Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Después de eliminar una caja de herramientas, su punto de conexión deja de funcionar.
3. Si creaste un grupo de recursos solo para esta lección, elimina el
   grupo de recursos en el portal de Azure o ejecuta `azd down` desde la carpeta del proyecto que
   lo creó. `azd down` elimina permanentemente todo lo que hay en ese
   grupo de recursos, así que no lo ejecutes en un proyecto compartido o existente. Consulta
   [Limpiar recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Qué aprenderás

Al final de esta lección, podrás:

- Explicar qué es una caja de herramientas de Foundry y qué tipos de herramientas puede agrupar.
- Describir cómo se conectan los agentes a una caja de herramientas.
- Iniciar sesión con Microsoft Entra ID y enumerar las herramientas de una caja de herramientas con MCP Inspector
  y con un cliente MCP de Python.
- Explicar por qué `require_approval=always` no detiene por sí solo una llamada a una herramienta.

## Toolkit, Toolbox y el puente son cosas distintas

**Foundry Toolkit** es una extensión de VS Code. **Foundry Toolbox** es un punto de conexión MCP
administrado en un proyecto de Foundry; es el tema de esta lección. El
**puente MCP** de la [lección 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
es un patrón del curso en el que tu propio código pasa herramientas MCP a un agente. Consulta
la [tabla comparativa](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) y
el [glosario](../../00-Introduction/glossary.md#foundry-toolbox).

## ¿Qué es una caja de herramientas?

Una [caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
es un conjunto seleccionado de herramientas que Foundry expone mediante **un único punto de conexión
compatible con MCP**. La creas una vez en un proyecto de Foundry, y cualquier agente o cliente MCP
con acceso puede descubrir y usar sus herramientas. Las credenciales de cada herramienta se guardan
en las conexiones del proyecto, no en el código de tu agente.

Cada cambio en una caja de herramientas crea una **versión**. inmutable. La primera versión
se convierte en la `default_version`; las versiones posteriores deben promoverse antes de que los agentes
puedan verlas.

### Tipos de herramientas que puede agrupar una caja de herramientas

Según la [lista de herramientas compatibles](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
una caja de herramientas puede combinar:

- [Servidores MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  incluidos los [servidores MCP administrados basados en espacios de nombres de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Vista previa**)
- [Herramientas OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Herramientas de agente a agente (A2A) de comunicación](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Búsqueda web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), intérprete de código, búsqueda de archivos,
  automatización del navegador, Fabric IQ, Work IQ y la herramienta de recordatorios
- [Búsqueda de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  que añade las funciones auxiliares `tool_search` y `call_tool` para cajas de herramientas grandes
- [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Vista previa**)

Algunas herramientas de agente no pueden incluirse en una caja de herramientas, incluida la
[llamada a funciones](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
No todos los tipos de herramientas están disponibles en todas las regiones o con todos los modelos.

## Cómo se conecta una caja de herramientas a los agentes

La caja de herramientas es un servidor MCP al que se accede mediante Streamable HTTP. Los clientes envían un
token de portador de Microsoft Entra para el ámbito `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Alternativa textual:* un agente o cliente MCP envía solicitudes MCP con un
token de Entra a un punto de conexión de la caja de herramientas. La caja de herramientas reenvía cada llamada al
servidor MCP, herramienta OpenAPI, agente A2A o herramienta integrada correspondiente, utilizando las credenciales
almacenadas en las conexiones del proyecto.

Formas habituales de conectarse:

- **Agentes hospedados** con las
  [integraciones de Python y .NET mantenidas por Microsoft](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consulta [agentes hospedados](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** con [Usar Foundry Toolbox con LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Cualquier cliente MCP**, como MCP Inspector o el cliente de Python de esta
  lección, para comprobar qué herramientas expone una caja de herramientas.

Una caja de herramientas tiene dos [patrones de punto de conexión](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Punto de conexión | Uso |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Conectar agentes; siempre ofrece la `default_version` |
| Desarrollador | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Probar una versión específica antes de promoverla |

`{project_endpoint}` tiene este aspecto:
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### La aprobación es responsabilidad de tu agente

Una caja de herramientas puede marcar una herramienta como `require_approval=always`. El punto de conexión **no
bloquea** `tools/call` para esa herramienta: un agente puede seguir llamándola sin que se le
pregunte a nadie. El código de tu propio agente debe mostrar al usuario el nombre y los
argumentos de la herramienta, esperar una respuesta afirmativa y solo entonces hacer la llamada. Una instrucción de sistema por sí sola
no garantiza esto. Consulta
[Exigir la aprobación de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
las indicaciones sobre aprobación en [Añadir un LLM a tu cliente](../03-llm-client/README.md),
y la aprobación mediante`yes` en
[la lección 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Enumerar herramientas no las ejecuta. Los ejemplos de esta lección solo enumeran herramientas.

## Antes de empezar

Necesitas:

- Un proyecto de Foundry existente que ya tenga una caja de herramientas. Para crear una, sigue
  [Crear y administrar una caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  o la [guía de inicio rápido de cajas de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- El rol **Foundry User** en el proyecto
  ([requisitos previos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- La [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  con una sesión iniciada mediante `az login` en el inquilino propietario del proyecto.
- Node.js 26.14.0 LTS para MCP Inspector y Python 3.13 para el cliente de Python.

### Obtén el punto de conexión de la caja de herramientas

Usa el punto de conexión de **consumidor** . Tienes dos opciones:

- En VS Code, selecciona **Foundry Toolkit** en la barra de actividad. En
  **My Resources**, expande tu proyecto y luego **Tools**. En la pestaña **Toolboxes**
  copia el valor de la columna **Endpoint URL** .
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

## Paso 1: Inicia sesión y obtén un token

Inspector necesita un token de portador. Obtén un token de Entra de corta duración para Foundry y
guárdalo en una variable de entorno. Nunca pongas un token en la URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Trata el token como una contraseña. No lo imprimas, compartas ni lo incluyas en un commit.
> Los tokens escritos en una línea de comandos pueden acabar en el historial del shell o en las
> listas de procesos, así que borra la variable cuando termines (consulta
> [Limpieza](#clean-up-when-you-finish)).

## Paso 2: Enumera herramientas con MCP Inspector

Ejecuta la versión fijada de la CLI de Inspector contra la caja de herramientas. Envía `tools/list` y
muestra el resultado.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Cada herramienta del resultado tiene un `name`, un `description`, un `inputSchema`y,
para las herramientas de la caja de herramientas, un valor `_meta.tool_configuration.require_approval` .
Inspector oculta las cabeceras sensibles cuando las muestra. Para más opciones de Inspector,
consulta [Inspeccionar y depurar un servidor](../13-mcp-inspector/README.md).

## Paso 3: Enumera herramientas con Python

El script [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) inicia sesión con
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
que reutiliza tu sesión de `az login` . Se conecta a la caja de herramientas, enumera todas las
herramientas y muestra el nombre, la configuración de aprobación y la descripción de cada una. Nunca
llama a una herramienta ni muestra el token.

Desde la carpeta `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

El script lee `TOOLBOX_ENDPOINT` del entorno. También puedes copiar
`.env.example` a `.env` y pegar allí el punto de conexión; `.env` es ignorado por
Git. Si falta la variable, el script se detiene antes de iniciar sesión.

La parte principal del script envía el token como cabecera y solicita las herramientas:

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

`mode="auto"` permite al cliente recurrir al protocolo de establecimiento de conexión anterior cuando
un servidor lo necesita. El script muestra la versión del protocolo que el cliente
negoció realmente, para que puedas ver cuál utilizó tu caja de herramientas.

Ejemplo de salida (solo ilustrativo; los nombres de tus herramientas, la versión y las descripciones
serán diferentes):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Si `send_email` fuera utilizada por un agente, el código del agente tendría que pedir
aprobación al usuario antes de llamarla.

## Otros lenguajes

Microsoft mantiene integraciones de cajas de herramientas solo para **Python y .NET** por lo que esta
lección no incluye ejemplos de TypeScript, Java ni Rust. Para llamar a una caja de herramientas desde
otro lenguaje, tendrías que usar un cliente MCP Streamable HTTP básico, obtener tu propio
token de Entra para `https://ai.azure.com/.default`e implementar tú mismo el contrato de ejecución
del agente hospedado
([Usar una caja de herramientas con un agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Se prevén ejemplos para otros lenguajes cuando se pueda mostrar cómo hacerlo sin
código de inicio de sesión personalizado.

## Solución de problemas

| Síntoma | Qué comprobar |
| --- | --- |
| HTTP 401 | El token caducó o usó un ámbito incorrecto. Obtén un nuevo token para `https://ai.azure.com/.default`. |
| HTTP 403 | Hay dos comprobaciones de acceso: la de tu identidad al llamar a la caja de herramientas y la de la caja de herramientas al llamar a cada herramienta subyacente. Comprueba primero el proyecto, la versión y tu rol; consulta [Autenticación de Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| No hay herramientas o hay menos de las esperadas | Comprueba el nombre de la caja de herramientas y que la versión predeterminada contenga las herramientas. Para las herramientas MCP, A2A u OpenAPI, comprueba sus conexiones y permisos. Es posible que las herramientas integradas aún se estén aprovisionando; espera unos segundos y vuelve a intentarlo. |
| Las herramientas de una versión nueva no aparecen | El punto de conexión de consumidor solo sirve la versión predeterminada. [Promociona la versión](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default) o pruébala con el punto de conexión de desarrollador. |
| Cualquier otra cosa | Sigue [Solucionar problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) y [Diagnosticar errores de detección](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nunca incluyas tokens en las solicitudes de soporte. |

## Comprueba lo que has aprendido

1. ¿Cuál es el punto de conexión MCP administrado: Foundry Toolkit o Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit es la extensión de VS Code.*
2. Una herramienta está marcada como `require_approval=always`. ¿Rechazará la caja de herramientas un
   `tools/call` que nadie haya aprobado? *No. El código de tu agente debe preguntarle primero
   al usuario.*
3. ¿Por qué usar el punto de conexión de consumidor en los agentes? *Siempre sirve la versión predeterminada,
   así que puedes promocionar una versión nueva sin cambiar el código del agente.*

## Resumen y siguiente paso

Una caja de herramientas de Foundry pone muchos tipos de herramientas detrás de un punto de conexión MCP, con inicio de sesión
mediante Microsoft Entra ID. Enumeraste sus herramientas con Inspector y Python
sin ejecutar ninguna. Recuerda [limpiar](#clean-up-when-you-finish),
y luego vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->