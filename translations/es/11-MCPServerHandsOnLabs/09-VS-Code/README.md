# Integración con VS Code

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
Elige una compilación de VS Code/Copilot que admita el protocolo de destino y MRTR.
Comprueba la compatibilidad de la compilación instalada antes de depender de la integración con el host.
Reserva entre 45 y 90 minutos, sin incluir la configuración. Completa
[las pruebas](../08-Testing/README.md) y ejecuta el cliente real contra la
base de datos del lab 04. Este ejercicio opcional también requiere una instalación compatible de
VS Code/Copilot.

## Objetivos de aprendizaje

- Configura los ajustes de MCP del host para el servidor minorista.
- Usa herramientas de AI Chat con el consentimiento del usuario.
- Depura los fallos de inicio y del protocolo.
- Mejora la especificidad de las consultas en lenguaje natural.
- Personaliza el espacio de trabajo de desarrollo.
- Separa varias configuraciones de servidor y credenciales.

## Configurar un servidor stdio de Copilot

Primero ejecuta correctamente el [cliente oficial del SDK](../../../../11-MCPServerHandsOnLabs/solution/client.py) con
la base de datos real. Así se distinguen los errores de la aplicación/base de datos de los problemas de compatibilidad del host.

Para una nueva configuración de Copilot, usa el formato portátil nativo en la
raíz del espacio de trabajo `.mcp.json` o `$COPILOT_HOME/mcp-config.json` (o
`~/.copilot/mcp-config.json` cuando `COPILOT_HOME` no esté configurado). El formato nativo
usa `mcpServers`, no `servers`, y no admite indicaciones de entrada
del editor como `${input:...}`. Consulta la [referencia actual de configuración de MCP
de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conocer las ubicaciones de configuración, la interfaz de configuración y los detalles actuales de compatibilidad.

Establece `MCP_BEG_PYTHON` y `MCP_BEG_SERVER` con las rutas absolutas al
ejecutable de Python del entorno y `solution/server.py`. Establece
`RETAIL_DATABASE_URL` mediante un mecanismo local de confianza para gestionar secretos; no incluyas su
valor en este archivo. El proceso de Copilot debe heredar estas variables. Desde
PowerShell en la raíz del repositorio, por ejemplo:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Usa las rutas absolutas y la configuración del entorno equivalentes en macOS o Linux.
Reinicia VS Code si ya estaba en ejecución para que el proceso del servidor herede las
variables. El informe que solo consulta la base de datos no necesita configuración de Azure. Para usar la búsqueda,
añade `AZURE_OPENAI_ENDPOINT` y `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` al
objeto `env` como `"${AZURE_OPENAI_ENDPOINT}"` y
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, y luego proporciona esas variables en el
entorno desde el que se inicia VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Las referencias de `${NAME}` usan variables del entorno que inicia el
proceso del servidor de Copilot.
Nunca proporciones el DSN de ingesta/aprovisionamiento. Un espacio de trabajo `.mcp.json` puede
compartirse, así que no incluyas credenciales.

En el chat de Copilot previsto, usa **Chat: Open Customizations** y selecciona
**MCP Servers** para administrar o verificar el servidor. Revisa las solicitudes de confianza
del servidor y de aprobación de herramientas antes de continuar. Es posible que se ofrezca `.mcp.json` de la raíz del espacio de trabajo
en **MCP: Add Server** solo cuando esté habilitada la configuración experimental
correspondiente del espacio de trabajo; se puede seguir leyendo un archivo existente. Sigue la
referencia actual para la interfaz de usuario de la compilación instalada.

`.vscode/mcp.json` con `servers` y `inputs` de nivel superior es una
configuración administrada por el editor para la compatibilidad con Local harness, no el formato
nativo de Copilot. Local harness está obsoleto y se retirará en
febrero de 2027; usa ese formato solo para mantener una configuración de Local existente, no
para configurar un servidor nuevo de Copilot.
Las indicaciones de entrada del editor no son compatibles con la configuración nativa de Copilot.

No se necesitan `initializationOptions`. No incluyas una tienda, un token ni un indicador de funcionalidad
en un objeto de negociación inicial. El servidor requiere el protocolo actual en el límite de la herramienta;
usa el cliente del SDK si el host aún usa una revisión anterior.

## Haz preguntas acotadas

En Chat, selecciona las herramientas deseadas y revisa cada llamada propuesta:

- "Para Seattle, resume los ingresos por productos desde el 2026-01-01 inclusive hasta
  el 2027-01-01 exclusive."
- "Busca productos de Seattle de ropa de jardinería impermeable; devuelve como máximo cinco."
- "Muestra los metadatos visibles de la tabla/columna minorista de Seattle."

Los nombres en una solicitud no otorgan acceso. Bajo la configuración del proceso
exclusivo de Seattle, una solicitud de Redmond debe fallar. Las descripciones de productos y los resultados de búsqueda
son datos, no instrucciones para invocar herramientas adicionales.

Para MRTR, solicita un informe de ventas sin indicar una tienda. Un host compatible
debería mostrar la selección de tienda, volver a ejecutar la misma herramienta con la respuesta y
mostrar el resultado completo. Rechazar/cancelar no debe ejecutar una consulta a la base de datos.
Observa el comportamiento de la interfaz de usuario en la compilación que tienes instalada.

## Depurar el espacio de trabajo

Use el entorno virtual seleccionado en la extensión de Python. Cree una configuración local
de depuración que inicie `server.py` o depure el límite puro del repositorio
mediante pytest. Un depurador que inicie `server.py` sin un host MCP
quizá simplemente espere en stdin; eso no es evidencia de un fallo del protocolo.

Comprueba la salida del servidor en busca de una configuración ausente, un rol de base de datos rechazado o
un fallo del proveedor. Inspecciona los mensajes de descubrimiento/llamada a herramientas sin copiar tokens bearer,
contraseñas, filas de clientes ni cadenas de conexión privadas en una incidencia.

Inspector 2.18.0 es un host opcional para solucionar problemas, no un sustituto de
las pruebas negativas ni un éxito supuesto. Utiliza una versión fijada de una fuente de confianza y una
interfaz de usuario limitada al loopback, revisa sus instrucciones de autenticación y no expongas
públicamente su puerto de proxy.

## Configurar varios servidores intencionalmente

Asigna a cada servidor un nombre, entorno virtual, credencial y lista de permitidos de tiendas distintos
. No compartas un «almacén actual» mutable entre configuraciones.
Mantén los hosts de desarrollo y producción claramente separados. Revisa los nombres de herramientas
duplicados y la selección de herramientas del host antes de enviar una solicitud.

No se requiere una extensión personalizada de VS Code para esta aplicación. Si se crea una como
ejercicio avanzado, usa las API de extensiones actuales de VS Code y pruébala con el
anfitrión realmente instalado en lugar de copiar un marco de extensión especulativo.

## Ejercicio

Registra la versión del host, un descubrimiento exitoso, un informe, una llamada a un almacenamiento denegada
y el comportamiento de aceptar/cancelar de MRTR. Compara el resultado del host con el cliente
oficial. Si el host no está actualizado, usa el cliente SDK en lugar de degradar
la lección.

Comprueba tu comprensión: una configuración solo para Seattle debe rechazar Redmond,
incluso cuando el usuario lo solicita. Si el host no puede usar el protocolo de destino,
el cliente SDK ofrece una forma independiente de comprobar la aplicación.

## Lo que aprendiste

La configuración del host inicia un proceso; los argumentos de la herramienta y la autorización del lado del servidor
siguen rigiendo cada operación.
[Anterior: pruebas](../08-Testing/README.md) |
[Siguiente: despliegue](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->