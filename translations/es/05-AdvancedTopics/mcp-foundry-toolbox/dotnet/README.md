# Ejemplo de .NET: agente alojado con Foundry Toolbox

**Opcional: requiere la nube.** Este ejemplo pertenece a
[lección 5.18](../README.md), que está fuera del itinerario gratuito para principiantes.

> [!WARNING]
> **Requiere Azure (recursos de pago).** Necesitas una suscripción de Azure, un
> proyecto de Microsoft Foundry con una caja de herramientas y un modelo implementado. Estos
> recursos pueden generar costos mientras existan. Sigue las instrucciones de
> [Limpieza](#clean-up) cuando termines.

<!-- Separate callouts. -->

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el punto de conexión alojado:** ese objetivo se aplica al código local
y las herramientas de este curso, no al punto de conexión alojado de Foundry Toolbox. Este ejemplo no
confirma qué revisión de MCP usa ese punto de conexión. Lee la advertencia en
[la lección 5.18](../README.md) antes de confiar en cualquier comportamiento de `2026-07-28`, y
sigue el progreso en [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Qué contiene

| Proyecto | Propósito |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agente alojado en `http://localhost:8088`. Obtiene sus herramientas de una caja de herramientas con `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Envía una pregunta al agente y te consulta antes de ejecutar cualquier herramienta que requiera aprobación. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | La comprobación de aprobación. No tiene dependencias de paquetes, así que es fácil de probar. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Pruebas de humo sin conexión para la comprobación de aprobación. No se necesita Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Plantilla para tu configuración. Cópiala en `.env`; nunca confirmes `.env`. |

`HostedAgent` usa `Microsoft.Agents.AI.Foundry` y
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, que son
paquetes preliminares.

## Requisitos previos

- [SDK de .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Una suscripción de Azure, un proyecto de Foundry, un modelo de chat implementado y una
  caja de herramientas. Para la demostración de aprobación, marca una herramienta de la caja de herramientas como
  `require_approval=always`. Consulta
  [Obtener el punto de conexión de la caja de herramientas](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- La [CLI de Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  con una sesión iniciada mediante `az login` y acceso al proyecto.

## Configuración

Ejecuta estos comandos desde esta carpeta `dotnet`:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edita `.env` y configura:

- `FOUNDRY_PROJECT_ENDPOINT`: el punto de conexión de tu proyecto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: el nombre de implementación de tu modelo.
- `TOOLBOX_NAME`: el nombre de tu caja de herramientas.

El agente se detiene y muestra un error si falta alguno de estos valores. `AddFoundryToolboxes`
se conecta al punto de conexión de consumidor de la caja de herramientas, por lo que este ejemplo siempre usa la
versión predeterminada de la caja de herramientas. Para usar una versión nueva, promuévela; consulta
[Fijar una versión de la caja de herramientas](../README.md#pin-a-toolbox-version).

## Ejecutar las pruebas sin conexión

```bash
dotnet run --project tests
```

La ejecución muestra `PASS` para cada comprobación y devuelve un código distinto de cero si alguna
comprobación falla.

## Ejecutar el agente y el cliente

1. Inicia el agente alojado en una terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. En una segunda terminal, haz una pregunta que requiera la herramienta de aprobación:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Cuando el agente quiera usar una herramienta que requiera aprobación, el cliente muestra el nombre
   y los argumentos de la herramienta, y te pregunta `Approve this MCP tool call? (y/N):`. Escribe `n`
   (o pulsa Intro) y confirma que la herramienta no se ejecuta. Vuelve a ejecutar el cliente
   y escribe `y` para permitir que se ejecute.

Si rediriges la entrada al cliente, este deniega todas las solicitudes de aprobación
sin preguntar. El cliente nunca envía `"store": false`, porque el host necesita
un estado almacenado para asociar tu respuesta con su solicitud. Consulta
[La aprobación es responsabilidad de tu código](../README.md#approval-is-your-codes-job).

## Limpieza

1. Detén el agente con Ctrl+C y elimina `.env`.
2. Elimina la caja de herramientas y cualquier otro recurso que hayas creado. Sigue las instrucciones de
   [Limpiar al terminar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->