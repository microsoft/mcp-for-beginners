# Ejemplo de Python: agente alojado con Foundry Toolbox

**Opcional: se requiere la nube.** Este ejemplo pertenece a
[la lección 5.18](../README.md), que está fuera del itinerario gratuito para principiantes.

> [!WARNING]
> **Se requiere Azure (recursos de pago).** Necesitas una suscripción de Azure,
> un proyecto de Microsoft Foundry con una caja de herramientas y un modelo implementado. Estos
> recursos pueden generar costos mientras existan. Sigue los pasos de
> [Limpieza](#clean-up) cuando termines.

<!-- Separate callouts. -->

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Advertencia sobre el punto de conexión alojado:** Ese objetivo se aplica al código local
y las herramientas de este curso, no al punto de conexión alojado de Foundry Toolbox. Este ejemplo no
garantiza qué revisión de MCP usa ese punto de conexión. Lee la advertencia en
[la lección 5.18](../README.md) antes de confiar en cualquier comportamiento de `2026-07-28`, y
sigue el progreso en [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Qué incluye

| Archivo | Propósito |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agente alojado en `http://localhost:8088`. Obtiene sus herramientas de una caja de herramientas con `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Envía una pregunta al agente y te consulta antes de ejecutar cualquier herramienta que requiera aprobación. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | La comprobación de aprobación: solo usa la biblioteca estándar, así que es fácil de probar. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Pruebas sin conexión de la comprobación de aprobación. No se necesita Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Plantilla para tu configuración. Cópiala en `.env`; nunca confirmes `.env`. |

## Requisitos previos

- Python 3.13 o posterior.
- Una suscripción de Azure, un proyecto de Foundry, un modelo de chat implementado y una
  caja de herramientas. Para la demostración de aprobación, marca una herramienta de la caja de herramientas
  como `require_approval=always`. Consulta
  [Obtener el punto de conexión de la caja de herramientas](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- La [CLI de Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  con la sesión iniciada como `az login` y acceso al proyecto.

## Configuración

Ejecuta estos comandos desde esta carpeta `python`:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Edita `.env` y establece:

- `FOUNDRY_PROJECT_ENDPOINT`: el punto de conexión de tu proyecto,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: el nombre de implementación de tu modelo.
- `TOOLBOX_NAME`: el nombre de tu caja de herramientas. El agente sigue la versión predeterminada
  de la caja de herramientas.
- Opcional `TOOLBOX_ENDPOINT`: establécelo como un punto de conexión versionado
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) para fijar una
  versión. Tiene prioridad sobre `TOOLBOX_NAME`.

## Ejecutar las pruebas sin conexión

Estas pruebas comprueban las reglas de aprobación sin Azure:

```bash
python -m pytest -q
```

## Ejecutar el agente y el cliente

1. Inicia el agente alojado en una terminal:

   ```bash
   python main.py
   ```

2. En una segunda terminal (con el mismo entorno virtual activo), haz una
   pregunta que requiera tu herramienta de aprobación:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Cuando el agente quiera usar una herramienta que requiera aprobación, el cliente muestra el nombre
   y los argumentos de la herramienta, y pregunta `Approve this MCP tool call? (y/N):`. Escribe `n`
   (o pulsa Intro) y confirma que la herramienta no se ejecuta. Vuelve a ejecutar el cliente
   y escribe `y` para permitir que se ejecute.

Si canalizas la entrada al cliente o lo ejecutas sin una terminal, deniega todas las solicitudes de
aprobación sin preguntar. El cliente nunca envía `"store": false`,
porque el host necesita un estado almacenado para asociar tu respuesta con su solicitud. Consulta
[La aprobación es responsabilidad de tu código](../README.md#approval-is-your-codes-job).

## Limpieza

1. Detén el agente con Ctrl+C, elimina `.env` y
   desactiva y elimina `.venv` si no lo necesitas.
2. Elimina la caja de herramientas y cualquier otro recurso que hayas creado. Sigue los pasos de
   [Limpieza al terminar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->