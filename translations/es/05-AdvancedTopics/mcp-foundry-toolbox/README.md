# Crear un agente hospedado con Foundry Toolbox

**Opcional: se requiere la nube.** Esta lección está fuera del itinerario gratuito para principiantes.

**Etapa 5 · Avanzado · Opcional.** **Tiempo estimado:** 60–90 minutos,
sin incluir el aprovisionamiento en la nube. **Requisito previo:**
[¿Qué es Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lección 3.16) e
[Integrar MCP con agentes de Foundry](../mcp-foundry-agent-integration/README.md)
(lección 5.13).

> [!WARNING]
> **Requiere recursos de Azure (de pago).** Necesitas una suscripción de Azure, un proyecto de
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> con un toolbox y un modelo implementado. Estos recursos pueden generar cargos
> mientras existan. Omite esta lección si sigues el itinerario gratuito para
> principiantes; ninguna lección posterior del curso depende de ella. Cuando termines, sigue
> [Limpiar al terminar](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el endpoint hospedado:** Ese objetivo se aplica al código local y las herramientas de
este curso, no al servicio hospedado de Microsoft. Esta lección no confirma qué revisión de MCP
utiliza el endpoint hospedado de Foundry Toolbox, y el curso no ha
probado ese endpoint con `2026-07-28`. Los ejemplos de aquí llaman al toolbox
mediante las bibliotecas de agentes de Microsoft, por lo que no muestran una versión del protocolo.
Antes de confiar en cualquier `2026-07-28` comportamiento, consulta la
[documentación de Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
y ejecuta el
[script de listado de la lección 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
que muestra la versión que negocia tu toolbox. Lleva un seguimiento del progreso en
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Qué aprenderás

Al terminar esta lección, podrás:

- Ejecutar un agente hospedado en Python o .NET que obtiene sus herramientas de un
  toolbox.
- Demostrar que `require_approval=always` no detiene por sí solo una llamada a una herramienta, y
  añadir una comprobación de aprobación del lado del llamador que pregunte primero al usuario.
- Fijar un agente a una versión del toolbox y explicar cómo funciona la promoción.
- Explicar cuándo activar la búsqueda de herramientas para un toolbox grande.
- Describir cómo un toolbox se autentica en una herramienta posterior en nombre de un usuario.

## Toolkit, Toolbox y bridge son cosas distintas

**Foundry Toolkit** es una extensión de VS Code que puede generar código inicial para un
toolbox. **Foundry Toolbox** es el endpoint MCP administrado que utiliza esta lección. El
**puente MCP** de la [lección 5.13](../mcp-foundry-agent-integration/README.md) es
un patrón del curso en el que tu propio código pasa herramientas MCP a un agente. Consulta la
[tabla comparativa](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
y las entradas del glosario para
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) y
[el puente MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Cómo encaja el ejemplo

Cada ejemplo tiene dos programas:

- Un **agente hospedado** que sirve el protocolo Responses en
  `http://localhost:8088`. Se conecta al toolbox mediante MCP con un token de
  Microsoft Entra y permite que el modelo elija herramientas.
- Un pequeño **cliente** que envía una pregunta al agente. Cuando el agente quiere
  ejecutar una herramienta que requiere aprobación, el cliente muestra el nombre y los
  argumentos de la herramienta y te pregunta `y/N` antes de que se ejecute nada.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Descripción textual:* le haces una pregunta al cliente, y este la envía al
agente hospedado. El agente enumera las herramientas del toolbox. Cuando el modelo elige una
herramienta que requiere aprobación, el agente devuelve una solicitud de aprobación en vez de
llamarla. El cliente te muestra el nombre y los argumentos de la herramienta y te pide `y`.
que envíes tu respuesta en la misma conversación. El agente llama a la herramienta
solo si la aprobaste; de lo contrario, responde sin usarla.

| Lenguaje | Agente hospedado | Cliente | Comprobación de aprobación |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Encontrarás los pasos de configuración y ejecución en el [README de Python](python/README.md) y en el
[README de .NET](dotnet/README.md).

## La aprobación es responsabilidad de tu código

En un toolbox, puedes marcar una herramienta como `require_approval=always`
([Configure require_approval en una herramienta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Esa opción es **metadatos**. El endpoint MCP del toolbox **no bloquea**
`tools/call` las llamadas a esa herramienta, así que un agente puede seguir llamándola sin que nadie reciba una
pregunta. Una frase en el mensaje del sistema, como «pregunta siempre primero», tampoco
hace cumplir nada. El código que ejecuta el agente debe detenerse, preguntar al
usuario y reanudar solo después de recibir un sí. Consulta
[Hacer cumplir la aprobación de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Los frameworks de agentes ayudan, pero no son la comprobación:

- En Python, `FoundryToolbox` lee los `require_approval` metadatos
  de la herramienta cuando no estableces `approval_mode`, y convierte una llamada a esa herramienta en una
  `mcp_approval_request`.
- En .NET, `AddFoundryToolboxes` envuelve `always` las herramientas para que generen una
  solicitud de aprobación en lugar de ejecutarse.

Ambos solo **crean** la solicitud. Aún hace falta que alguien se la muestre a una persona
y envíe una respuesta. En estos ejemplos, esa persona es el cliente, y la decisión
se toma mediante una pequeña función que puedes probar:

- Solo aprueba si escribes `y` o `yes`.
- Deniega **cualquier otra cosa, incluida una línea vacía.** Deniega
- si no hay nadie a quien preguntar **(por ejemplo, si la entrada se canaliza o el** programa se ejecuta en CI ().
  Deniega).
- una solicitud que no haya recibido, o una a la que le falte el nombre de la herramienta o **cuyos argumentos no sean un objeto JSON.** Envía la respuesta como un
  con el
- correspondiente, en la misma conversación `mcp_approval_response` Python
  `approval_request_id`, versión abreviada; la versión completa también indica por qué se denegó (`previous_response_id`).

.NET (`approval.py`sigue las mismas reglas en):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

No desactives el almacenamiento de respuestas (`ApprovalGate.cs`) El agente hospedado conserva cada solicitud de aprobación pendiente para poder asociarla con tu respuesta. Si el cliente envía `ApprovalGate.Decide`.

> [!IMPORTANT]
> **, el host de Python no guarda ese estado, y no se puede asociar tu.** . Los ejemplos nunca establecen
> Learn recomienda usar
> `"store": false`a menos que tu runtime pueda detenerse,
> `mcp_approval_response` recopilar una respuesta y reanudarse. Estos ejemplos pueden hacerlo, por eso mantienen `store`.

. Compáralo con el resto del material del curso sobre aprobaciones: `require_approval: never` Las pautas de aprobación de
Añadir un LLM a tu cliente
`always`La aprobación con tipos de

- la [lección 5.13](../../03-GettingStarted/03-llm-client/README.md).
- La aprobación es responsabilidad de tu agente`yes` en la lección 3.16. [El](../mcp-foundry-agent-integration/README.md).
- [módulo de seguridad](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Fijar una versión del toolbox
- Cada cambio en un toolbox crea una nueva versión inmutable [versión](../../02-Security/README.md).

## Administrar versiones del toolbox

La primera versión se convierte en la **del toolbox. Las versiones posteriores no**
([llegan a los agentes hasta que](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
promueves una a la versión predeterminada `default_version`Un toolbox tiene dos endpoints
Obtener el endpoint MCP del toolbox
[Rol](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Endpoint
([Comportamiento](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Consumidor | Siempre sirve la versión actual | Desarrollador |
| --- | --- | --- |
| Sirve exactamente esa versión | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Elige el endpoint que mejor se adapte `default_version` |
| Usar la versión predeterminada | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | endpoint de consumidor |

. Al promover una nueva versión, cambian
([las herramientas del agente sin volver a implementarlo. Ambos ejemplos lo hacen de forma predeterminada.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Fijar una versión** (endpoint de desarrollador). El agente conserva las mismas herramientas
  hasta que cambies su configuración. Úsalo para probar una versión antes de
- **promoverla, o para implementar cambios en los agentes de uno en uno.** (En el ejemplo de Python, fija una versión estableciendo)en el
  endpoint de desarrollador; tiene prioridad sobre
  . El ejemplo de .NET

usa `TOOLBOX_ENDPOINT` con un nombre de toolbox, que se conecta al endpoint de consumidor
y sigue la versión predeterminada. `TOOLBOX_NAME`Buscar herramientas en un toolbox grande
Cuando un toolbox contiene muchas herramientas, enviar todas sus descripciones al modelo `AddFoundryToolboxes` desperdicia contexto y aumenta la probabilidad de que elija mal.
La búsqueda de herramientas

## lo resuelve. Añade

al toolbox, o selecciona
Búsqueda de
[herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
en Foundry Toolkit. Entonces `{"type": "toolbox_search"}` oculta las herramientas del toolbox y **devuelve dos herramientas auxiliares
en su lugar** Cómo funciona la búsqueda de herramientas `tools/list` recibe texto en lenguaje natural
y un
([opcional](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` (5 de forma predeterminada, 10 como máximo) `query` y devuelve las definiciones de herramientas que mejor coinciden, `limit`
  (clasificadas con BM25.) ejecuta una herramienta descubierta por nombre.
  Learn recomienda la búsqueda de herramientas cuando un toolbox tiene más de 10–15 herramientas. Para que
- `call_tool` las herramientas importantes sean fáciles de encontrar, establece

o
en una herramienta `pin` Ajustar la detección de herramientas `additional_search_text` La aprobación sigue aplicándose: la comprobación del cliente ve el nombre
([real](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

de la herramienta y sus **argumentos en la solicitud de aprobación, así que léelos con atención antes de aprobar una** solicitud. Los ejemplos no requieren cambios en el código para usar la búsqueda de herramientas.
Autenticarse en nombre del usuario
`call_tool` Tu agente siempre se autentica en el toolbox con su propia identidad de Entra

## (tu

credencial de desarrollador cuando lo ejecutas localmente (). Algunas herramientas posteriores también necesitan
saber)qué usuario
está realizando la solicitud; por ejemplo, para leer solo el correo o los **archivos de ese usuario. Configúralo en la** conexión del proyecto
de la herramienta, no en el **código del agente**, Configurar la delegación de usuarios de Microsoft Entra
Elige un tipo de autenticación para la conexión ([Elegir un tipo de autenticación](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Tipo de autenticación
([Quién actúa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Notas | Foundry o la identidad del agente, en nombre del usuario | Usa el contexto del usuario de la solicitud entrante al agente |
| --- | --- | --- |
| `UserEntraToken` | Vista previa | La identidad del agente, en nombre del usuario |
| `AgentOnBehalfOfUser` (**Requiere el**) | esquema del endpoint | El usuario inicia sesión en la herramienta durante la conversación `AgentBlueprint` El usuario completa una autorización OAuth independiente |
| `OAuth2` | Descripción textual | el usuario inicia sesión en la aplicación cliente, que envía la |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*solicitud al agente hospedado. El agente llama al toolbox con su propio token y:* el ID de llamada de la solicitud. El toolbox busca la conexión de la herramienta, obtiene un
token delegado para ese usuario y llama a la herramienta posterior. La herramienta devuelve
solo los datos que ese usuario puede ver.
Ten presentes estas reglas:
Las integraciones de agentes hospedados pasan al toolbox el ID de llamada de la solicitud para

ti

- en el encabezado
  . Nunca lo codifiques de forma fija ni reutilices uno (de otra solicitud. `x-agent-foundry-call-id` Las herramientas de OpenAPI no admiten la propagación de identidad OAuth)ni siquiera en un toolbox. Para ellas, usa autenticación anónima, basada en clave o con identidad administrada.
  Prueba con dos usuarios distintos y confirma que cada uno solo vea sus propios datos.
- [No registres tokens ni enlaces de autorización.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Para conocer los conceptos, consulta
  Opciones de delegación de usuarios
- y
  Conectar el agente al toolbox

Funciones en versión preliminar
[Estas funciones del toolbox están en](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
versión preliminar
[Pueden cambiar y quizá no](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## estén disponibles en todas las regiones:

Crear un agente hospedado con Foundry Toolbox **Opcional: se requiere la nube**. Esta lección está fuera del itinerario gratuito para principiantes.
Etapa 5 · Avanzado · Opcional

- **Habilidades** (**Vista previa**):
  [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Conectores administrados** (**Vista previa**): servidores MCP administrados con tecnología de
  [espacios de nombres de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tareas de larga duración** (**Vista previa**):
  [Operaciones de larga duración](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn vincula esta función con la especificación MCP `2025-11-25`Este curso
  no lo ha probado con `2026-07-28`; consulta
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autenticación (**Vista previa**): consulta
  [Iniciar sesión en nombre del usuario](#sign-in-on-the-users-behalf).

Los ejemplos no dependen de ninguna función en vista previa.

## Ejecutar los ejemplos

1. Crea o reutiliza una caja de herramientas con al menos una herramienta. Para que la comprobación de aprobación
   funcione, marca una herramienta `require_approval=always`. Sigue
   [Obtener el punto de conexión de la caja de herramientas](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   en la lección 3.16.
2. Sigue el [README de Python](python/README.md) o el
   [README de .NET](dotnet/README.md) para configurarlo `.env`, inicia el agente y ejecuta
   el cliente.
3. Haz una pregunta que requiera la herramienta de aprobación. Responde `n` primero y confirma que la
   herramienta no se ejecuta. Luego vuelve a preguntar y responde `y`.
4. Ejecuta las pruebas sin conexión. Comprueban las reglas de aprobación sin Azure.

## Otros lenguajes

Microsoft mantiene integraciones de cajas de herramientas solo para **Python y .NET** , así que esta
lección no incluye ejemplos de TypeScript, Java ni Rust. Otro lenguaje
necesitaría un cliente MCP Streamable HTTP sencillo, su propio inicio de sesión de Entra para
`https://ai.azure.com/.default`y su propia implementación del contrato de tiempo de ejecución del agente hospedado
Usar una caja de herramientas con un agente hospedado
([Hay planes para crear ejemplos en otros lenguajes. Están a la espera de pruebas con la](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
especificación MCP
; sigue el progreso en `2026-07-28`Limpiar al terminar
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Elimina lo que hayas creado para dejar de pagar por ello. Usa la

CLI para desarrolladores de Azure
[1.25 o posterior con la](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` extensión `microsoft.foundry` Detén el agente local):

1. Ctrl+C (y elimina tu) archivo. Si ejecutaste el host de Python, también puedes eliminar su carpeta de estado local `.env`
   , o la carpeta en
   (`~/.agentserver/state_stores`Elimina la caja de herramientas. Después, su punto de conexión dejará de funcionar: `AGENTSERVER_STATE_ROOT`).
2. Si la caja de herramientas está declarada en tu

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   la vuelve a crear; elimínala también de `azure.yaml`, `azd deploy --all`
   . `azure.yaml` Elimina las conexiones que hayas creado únicamente para esta lección:
3. Si

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. creó el proyecto de Foundry para esta lección, ejecuta `azd` desde `azd down` esa carpeta. Elimina de forma permanente el grupo de recursos del proyecto y
   todo lo que contiene, así que no lo ejecutes en un proyecto compartido. Si seleccionaste
   un
   proyecto **existente,** deja el proyecto, su grupo de recursos `azd down` y cualquier agente hospedado que hayas implementado tal como están; elimina por separado
   los que ya no necesites
   por ejemplo, en el portal de Foundry (Si creaste un grupo de recursos solo para esta lección, puedes eliminarlo desde).
5. el portal de Azure.
   Consulta

Limpiar los recursos [Solución de problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Síntoma

| Qué comprobar | El agente se cierra con un error de configuración ausente |
| --- | --- |
| Copia | en `.env.example` y completa todos los valores. `.env` HTTP 401 o 403 desde la caja de herramientas |
| Vuelve a iniciar sesión con | y comprueba tu rol en el proyecto. Consulta `az login`Autenticar el agente en la caja de herramientas [El agente se inicia, pero no tiene herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Comprueba | y que la versión predeterminada tenga herramientas. Consulta `TOOLBOX_NAME` Solucionar problemas de la conexión [No aparece ningún mensaje de aprobación](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| La herramienta no está marcada como | en la versión que usa tu agente. Comprueba la versión o fíjala. `require_approval=always` Se rechaza la respuesta de aprobación |
| El cliente envió la respuesta en una conversación nueva o el almacenamiento estaba desactivado. Envíala con | y no establezcas `previous_response_id` en `store` El cliente deniega la solicitud sin preguntar `false`. |
| La entrada no es interactiva | redirigida o en CI (. Ejecuta el cliente en un terminal.)Cualquier otro problema |
| Consulta | la solución de problemas de la lección 3.16 [y](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) Solucionar problemas [. Nunca incluyas tokens en las solicitudes de soporte.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)Comprueba lo que has aprendido |

## Una herramienta está marcada como

1. . ¿Qué impide una llamada sin aprobación? `require_approval=always`Tu código: el cliente pregunta al usuario y solo una respuesta afirmativa explícita la aprueba.
   *El punto de conexión de la caja de herramientas no bloquea la llamada
   Tu cliente se ejecuta en CI sin terminal. ¿Qué debería hacer la comprobación de aprobación?.*
2. Denegar la llamada
   *Creaste la versión 3 de una caja de herramientas, pero los agentes siguen usando la versión 2. ¿Por qué?.*
3. La versión 3 no está establecida como predeterminada. Promuévela o fija los agentes al
   *punto de conexión para desarrolladores de la versión 3
   ¿Cuándo deberías activar la búsqueda de herramientas?.*
4. Cuando una caja de herramientas tiene muchas herramientas *La guía (sugiere más de 10–15
   Resumen y siguiente paso).*

## Ejecutaste un agente hospedado que obtiene sus herramientas de una caja de herramientas de Foundry, y

añadiste una comprobación de aprobación en tu propio código porque la caja de herramientas no aplica
. También aprendiste a fijar versiones, buscar en cajas de herramientas grandes
`require_approval`e iniciar sesión en nombre de un usuario. Recuerda
limpiar [y luego volver a la](#clean-up-when-you-finish),
vista general de Temas avanzados [.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->