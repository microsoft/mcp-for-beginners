# Crear un agente alojado con Foundry Toolbox

**Opcional: requiere la nube.** Esta lección queda fuera de la ruta gratuita para principiantes.

**Etapa 5 · Avanzado · Opcional.** **Tiempo estimado:** 60–90 minutos,
sin contar el aprovisionamiento en la nube. **Requisito previo:**
[¿Qué es Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lección 3.16) y
[Integrar MCP con agentes de Foundry](../mcp-foundry-agent-integration/README.md)
(lección 5.13).

> [!WARNING]
> **Requiere Azure (recursos de pago).** Necesitas una suscripción de Azure, un proyecto de
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> con una caja de herramientas y un modelo implementado. Estos recursos pueden generar costes
> mientras existan. Omite esta lección si sigues la ruta gratuita para
> principiantes; ninguna lección posterior del curso depende de ella. Cuando termines, sigue
> [Limpieza al terminar](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el punto de conexión alojado:** Ese objetivo se aplica al código local y a las
herramientas de este curso, no al servicio alojado de Microsoft. Esta lección no certifica qué
revisión de MCP utiliza el punto de conexión alojado de Foundry Toolbox, y el curso no ha
probado ese punto de conexión con `2026-07-28`. Los ejemplos de esta lección llaman a la caja de herramientas
mediante las bibliotecas de agentes de Microsoft, por lo que no muestran una versión del protocolo.
Antes de depender de cualquier `2026-07-28` comportamiento, consulta la
[documentación de Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
y ejecuta el
[script de listado de la lección 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
que muestra la versión que negocia tu caja de herramientas. Sigue el progreso en
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Qué aprenderás

Al finalizar esta lección, podrás:

- Ejecutar un agente alojado en Python o .NET que obtiene sus herramientas de una
  caja de herramientas de Foundry.
- Demostrar que `require_approval=always` no detiene una llamada a una herramienta por sí solo y
  añadir una comprobación de aprobación en el cliente que consulte primero al usuario.
- Fijar un agente a una versión de la caja de herramientas y explicar cómo funciona la promoción.
- Explicar cuándo activar la búsqueda de herramientas para una caja de herramientas grande.
- Describir cómo una caja de herramientas inicia sesión en una herramienta de destino en nombre de un usuario.

## Toolkit, Toolbox y el puente son cosas distintas

**Foundry Toolkit** es una extensión de VS Code que puede generar código inicial para una
caja de herramientas. **Foundry Toolbox** es el punto de conexión MCP administrado que utiliza esta lección. El
**puente MCP** de la [lección 5.13](../mcp-foundry-agent-integration/README.md) es
un patrón del curso en el que tu propio código pasa herramientas MCP a un agente. Consulta la
[tabla comparativa](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
y las entradas del glosario de
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) y
[puente MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Cómo encajan las partes del ejemplo

Cada ejemplo tiene dos programas:

- Un **agente alojado** que proporciona el protocolo Responses en
  `http://localhost:8088`. Se conecta a tu caja de herramientas mediante MCP con un
  token de Microsoft Entra y permite que el modelo elija herramientas.
- Un pequeño **cliente** que envía una pregunta al agente. Cuando el agente quiere
  ejecutar una herramienta que necesita aprobación, el cliente muestra el nombre de la herramienta y
  sus argumentos y te pide `y/N` antes de ejecutar nada.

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

*Alternativa textual:* haces una pregunta al cliente, y este se la envía
al agente alojado. El agente enumera las herramientas de la caja de herramientas. Cuando el modelo elige una
herramienta que necesita aprobación, el agente devuelve una solicitud de aprobación en lugar de
llamarla. El cliente te muestra el nombre de la herramienta y sus argumentos y te pide `y`.
Envía tu respuesta de vuelta en la misma conversación. El agente llama a la herramienta
solo si la aprobaste; de lo contrario, responde sin ella.

| Lenguaje | Agente alojado | Cliente | Comprobación de aprobación |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Los pasos de configuración y ejecución están en el [README de Python](python/README.md) y el
[README de .NET](dotnet/README.md).

## La aprobación es responsabilidad de tu código

En una caja de herramientas, puedes marcar una herramienta con `require_approval=always`
([Configurar require_approval en una herramienta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Esa configuración son **metadatos**. El punto de conexión MCP de la caja de herramientas **no bloquea**
`tools/call` para esa herramienta, por lo que un agente puede llamarla sin que se le
pregunte a nadie. Una frase en el prompt del sistema como «pregunta siempre primero» tampoco
impone nada. El código que ejecuta el agente tiene que detenerse, preguntar al
usuario y reanudar solo después de un sí. Consulta
[Exigir la aprobación de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Los frameworks de agentes ayudan, pero no son la comprobación:

- En Python, `FoundryToolbox` lee los metadatos `require_approval` de la herramienta
  cuando no estableces `approval_mode`, y convierte una llamada a esa herramienta en un
  `mcp_approval_request`.
- En .NET, `AddFoundryToolboxes` envuelve las herramientas `always` para que produzcan una
  solicitud de aprobación en lugar de ejecutarse.

Ambos solo **crean** la solicitud. Algo aún tiene que mostrársela a una persona
y devolver una respuesta. En estos ejemplos, eso lo hace el cliente, y la decisión
la toma una pequeña función que puedes probar:

- Solo aprueba cuando escribes `y` o `yes`.
- La función **deniega** cualquier otra entrada, incluida una línea vacía.
- La función **deniega** cuando no hay nadie a quien preguntar (por ejemplo, si la entrada se canaliza o el
  programa se ejecuta en CI).
- La función **deniega** una solicitud que no recibió, o una que no tenga nombre de herramienta o cuyos
  argumentos no sean un objeto JSON.
- Envía la respuesta como un `mcp_approval_response` con el correspondiente
  `approval_request_id`, en la misma conversación (`previous_response_id`).

Python (`approval.py`, abreviado; la versión completa también muestra por qué denegó la solicitud):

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

.NET (`ApprovalGate.cs`) sigue las mismas reglas en `ApprovalGate.Decide`.

> [!IMPORTANT]
> **No desactives el almacenamiento de respuestas.** El agente alojado conserva cada
> solicitud de aprobación pendiente para poder asociarla con tu respuesta. Si el cliente envía
> `"store": false`, el host de Python no guarda ese estado y tu
> `mcp_approval_response` no puede asociarse con la solicitud. Los ejemplos nunca establecen `store`.

Learn recomienda usar `require_approval: never` a menos que tu entorno de ejecución pueda detenerse,
recoger una respuesta y reanudarse. Estos ejemplos pueden hacerlo, por eso mantienen
`always`. Compara esto con el resto del material del curso sobre aprobación:

- Las indicaciones sobre aprobación en [Añadir un LLM a tu cliente](../../03-GettingStarted/03-llm-client/README.md).
- La aprobación mediante la entrada de`yes` en la [lección 5.13](../mcp-foundry-agent-integration/README.md).
- [La aprobación es responsabilidad de tu agente](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  en la lección 3.16.
- El [módulo de seguridad](../../02-Security/README.md).

## Fijar una versión de la caja de herramientas

Cada cambio en una caja de herramientas crea una nueva **versión inmutable**
([Administrar versiones de la caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
La primera versión se convierte en el `default_version`de la caja de herramientas. Las versiones posteriores no
llegan a los agentes hasta que
[promueves una como predeterminada](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Una caja de herramientas tiene dos puntos de conexión
([Obtener el punto de conexión MCP de la caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Función | Punto de conexión | Comportamiento |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Siempre proporciona el `default_version` |
| Desarrollador | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Proporciona exactamente esa versión |

Elige el que mejor se adapte
([Elegir el punto de conexión de la caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Seguir la versión predeterminada** (punto de conexión de consumidor). Promover una nueva versión cambia
  las herramientas de tu agente sin volver a implementarlo. Ambos ejemplos hacen esto de forma predeterminada.
- **Fijar una versión** (punto de conexión de desarrollador). Tu agente conserva las mismas herramientas
  hasta que cambies su configuración. Úsalo para probar una versión antes de
  promoverla o para desplegar cambios en un agente a la vez.

En el ejemplo de Python, fija una versión estableciendo `TOOLBOX_ENDPOINT` como el
punto de conexión de desarrollador; tiene prioridad sobre `TOOLBOX_NAME`. El ejemplo de .NET
usa `AddFoundryToolboxes` con un nombre de caja de herramientas, lo que conecta con el punto de conexión de
consumidor y sigue la versión predeterminada.

## Buscar herramientas en una caja de herramientas grande

Cuando una caja de herramientas contiene muchas herramientas, enviar todas sus descripciones al modelo
desperdicia contexto y aumenta la probabilidad de que elija incorrectamente.
[La búsqueda de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
resuelve esto. Añade `{"type": "toolbox_search"}` a la caja de herramientas, o selecciona **Tool
search** en Foundry Toolkit. Entonces `tools/list` oculta las herramientas de la caja de herramientas y
devuelve dos herramientas auxiliares en su lugar
([Cómo funciona la búsqueda de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` recibe una `query` en lenguaje natural y un `limit`
  (valor predeterminado 5, máximo 10) opcional, y devuelve las definiciones de herramientas que mejor coinciden,
  ordenadas con BM25.
- `call_tool` ejecuta por nombre una herramienta descubierta.

Learn sugiere usar la búsqueda de herramientas cuando una caja de herramientas tiene más de 10–15 herramientas. Para que
las herramientas importantes sean fáciles de encontrar, establece `pin` o `additional_search_text` en una herramienta
([Ajustar la detección de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

La aprobación sigue aplicándose: la comprobación del cliente ve el nombre **real** de la herramienta y
los argumentos en la solicitud de aprobación, así que léelos con cuidado antes de aprobar una
`call_tool` solicitud. Los ejemplos no necesitan cambios de código para usar la búsqueda de herramientas.

## Iniciar sesión en nombre del usuario

Tu agente siempre inicia sesión en la caja de herramientas con su propia identidad de Entra (tu
credencial de desarrollador cuando ejecutas localmente). Algunas herramientas de destino también necesitan
saber **qué usuario** hace la solicitud, por ejemplo, para leer solo el correo o
los archivos de ese usuario. Esto se configura en la **conexión del proyecto**, de la herramienta, no en el
código del agente ([Configurar la delegación de usuarios de Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Elige un tipo de autenticación para la conexión
([Elegir un tipo de autenticación](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Tipo de autenticación | Quién actúa | Notas |
| --- | --- | --- |
| `UserEntraToken` | Foundry o la identidad del agente, en nombre del usuario | Usa el contexto de usuario de la solicitud entrante al agente |
| `AgentOnBehalfOfUser` (**Vista previa**) | La identidad del agente, en nombre del usuario | Requiere el esquema de punto de conexión `AgentBlueprint` correspondiente |
| `OAuth2` | El usuario inicia sesión en la herramienta durante la conversación | El usuario completa un consentimiento de OAuth independiente |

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

*Alternativa textual:* el usuario inicia sesión en la aplicación cliente, que envía la
solicitud al agente alojado. El agente llama a la caja de herramientas con su propio token y
el ID de llamada de la solicitud. La caja de herramientas busca la conexión de la herramienta, obtiene un
token delegado para ese usuario y llama a la herramienta de destino. La herramienta devuelve
solo los datos que ese usuario puede ver.

Ten en cuenta estas reglas:

- Las integraciones del agente alojado pasan por ti el ID de llamada de la solicitud a la
  caja de herramientas (el encabezado `x-agent-foundry-call-id` correspondiente). Nunca lo codifiques de forma fija ni reutilices uno
  de otra solicitud.
- [Las herramientas OpenAPI no admiten el traspaso de identidad OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ni siquiera en una caja de herramientas. Para ellas, usa autenticación anónima, basada en claves o mediante identidad
  administrada.
- Prueba con dos usuarios distintos y confirma que cada uno solo ve sus propios datos.
  No registres tokens ni enlaces de consentimiento.

Para conocer los conceptos, consulta
[Opciones de delegación de usuarios](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
y
[Conectar el agente a la caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Características en vista previa

Estas características de la caja de herramientas están en **vista previa**. Pueden cambiar y es posible que no
estén disponibles en todas las regiones:

- **Habilidades** (**Vista previa**):
  [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Conectores administrados** (**Vista previa**): servidores MCP administrados con tecnología de
  [espacios de nombres de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tareas de larga duración** (**Vista previa**):
  [Operaciones de larga duración](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn vincula esta característica con la especificación MCP `2025-11-25`. Este curso
  no la ha probado con `2026-07-28`; consulta
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autenticación (**Vista previa**): consulta
  [Iniciar sesión en nombre del usuario](#sign-in-on-the-users-behalf).

Los ejemplos no dependen de ninguna característica en Vista previa.

## Ejecutar los ejemplos

1. Crea o reutiliza una caja de herramientas con al menos una herramienta. Para ver que la comprobación
   de aprobación funciona, marca una herramienta como `require_approval=always`. Sigue
   [Obtener el punto de conexión de la caja de herramientas](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   en la lección 3.16.
2. Sigue el [README de Python](python/README.md) o el
   [README de .NET](dotnet/README.md) para configurar `.env`, iniciar el agente y ejecutar
   el cliente.
3. Haz una pregunta que requiera la herramienta de aprobación. Responde `n` primero y confirma que la
   herramienta no se ejecuta. Luego vuelve a preguntar y responde `y`.
4. Ejecuta las pruebas sin conexión. Comprueban las reglas de aprobación sin Azure.

## Otros lenguajes

Microsoft mantiene integraciones de cajas de herramientas solo para **Python y .NET**, por lo que esta
lección no incluye ejemplos de TypeScript, Java ni Rust. Otro lenguaje
necesitaría un cliente MCP Streamable HTTP sin formato, su propio inicio de sesión de Entra para
`https://ai.azure.com/.default` y su propia implementación del contrato de tiempo de ejecución del
agente hospedado
([Usar una caja de herramientas con un agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Hay ejemplos para otros lenguajes en los planes. Están a la espera de pruebas con
la especificación MCP `2026-07-28`; sigue el progreso en
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpiar al terminar

Elimina lo que hayas creado para dejar de pagar por ello. Usa la
[CLI para desarrolladores de Azure](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 o posterior con la extensión `microsoft.foundry`):

1. Detén el agente local (Ctrl+C) y elimina tu archivo `.env`
   . Si ejecutaste el host de Python, también puedes eliminar su carpeta de estado local
   (`~/.agentserver/state_stores` o la carpeta en `AGENTSERVER_STATE_ROOT`).
2. Elimina la caja de herramientas. Su punto de conexión dejará de funcionar:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Si la caja de herramientas está declarada en tu `azure.yaml`, `azd deploy --all`
   la vuelve a crear; elimínala también de `azure.yaml`.
3. Elimina las conexiones que hayas creado solo para esta lección:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Si `azd` creó el proyecto de Foundry para esta lección, ejecuta `azd down` desde
   esa carpeta. Elimina permanentemente el grupo de recursos del proyecto y
   todo lo que contiene, así que no lo ejecutes en un proyecto compartido. Si seleccionaste
   un proyecto **existente**, `azd down` deja el proyecto, su grupo de recursos
   y cualquier agente hospedado que hayas implementado tal como están; elimina por separado los que ya no necesites
   (por ejemplo, en el portal de Foundry).
5. Si creaste un grupo de recursos solo para esta lección, puedes eliminarlo en
   su lugar desde el portal de Azure.

Consulta [Limpiar recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Solución de problemas

| Síntoma | Qué comprobar |
| --- | --- |
| El agente se cierra con un error de configuración ausente | Copia `.env.example` en `.env` y completa todos los valores. |
| HTTP 401 o 403 de la caja de herramientas | Vuelve a iniciar sesión con `az login` y comprueba tu rol en el proyecto. Consulta [Autenticar el agente en la caja de herramientas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| El agente se inicia, pero no tiene herramientas | Comprueba `TOOLBOX_NAME` y que la versión predeterminada tenga herramientas. Consulta [Solucionar problemas de la conexión](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| No aparece ninguna solicitud de aprobación | La herramienta no está marcada como `require_approval=always` en la versión que usa tu agente. Comprueba la versión o fíjala. |
| Se rechaza la respuesta de aprobación | El cliente envió la respuesta en una conversación nueva o el almacenamiento estaba desactivado. Envíala con `previous_response_id` y no establezcas `store` en `false`. |
| El cliente deniega sin preguntar | La entrada no es interactiva (redirigida o en CI). Ejecuta el cliente en un terminal. |
| Cualquier otro problema | Consulta [solución de problemas de la lección 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) y [Solucionar problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nunca incluyas tokens en las solicitudes de soporte. |

## Comprueba lo que has aprendido

1. Una herramienta está marcada como `require_approval=always`. ¿Qué impide una llamada no aprobada?
   *Tu código: el cliente pregunta al usuario y solo un sí explícito la aprueba.
   El punto de conexión de la caja de herramientas no bloquea la llamada.*
2. Tu cliente se ejecuta en CI sin terminal. ¿Qué debería hacer la comprobación de aprobación?
   *Denegar la llamada.*
3. Creaste la versión 3 de una caja de herramientas, pero los agentes siguen usando la versión 2. ¿Por qué?
   *La versión 3 no está establecida como predeterminada. Establécela como predeterminada o fija los agentes a la
   versión 3 del punto de conexión para desarrolladores.*
4. ¿Cuándo debes activar la búsqueda de herramientas? *Cuando una caja de herramientas tiene muchas herramientas (Learn
   sugiere más de 10–15).*

## Resumen y siguiente paso

Ejecutaste un agente hospedado que obtiene sus herramientas de una caja de herramientas de Foundry y
añadiste una comprobación de aprobación en tu propio código porque la caja de herramientas no aplica
`require_approval`. También viste cómo fijar versiones, buscar en cajas de herramientas grandes
e iniciar sesión en nombre de un usuario. Recuerda [limpiar](#clean-up-when-you-finish),
y luego vuelve a la [descripción general de temas avanzados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->