# Caso práctico: Exponer una API REST en API Management como servidor MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Duración:** 20–40 minutos, sin contar la configuración de la cuenta ni
el aprovisionamiento en la nube. Completa el [caso de documentación](./docs-mcp/README.md)
y revisa primero la [seguridad](../02-Security/README.md). El ejercicio gratuito
que aparece a continuación solo requiere el escenario de ejemplo; el recorrido opcional por el portal
requiere una suscripción de Azure, una instancia de API Management, una API REST
importada, VS Code y acceso a Copilot. Los recursos de Azure pueden generar cargos.

Un punto de conexión de API es una dirección para una operación. Una puerta de enlace se sitúa delante de una
API y aplica reglas configuradas a las solicitudes. Un token web JSON (JWT) puede incluir
notificaciones que se usan para la autorización; un límite de velocidad restringe las solicitudes dentro de un período.

## Objetivos de aprendizaje

- Explicar cómo una operación de API se convierte en una herramienta MCP a través de una puerta de enlace.
- Seleccionar una operación de solo lectura e identificar sus necesidades de acceso y de límite de velocidad.

Azure API Management coloca una puerta de enlace delante de las API. Según la
configuración, puede comprobar las credenciales, limitar la frecuencia de las solicitudes y enrutar
las solicitudes a puntos de conexión de backend. También ofrece
[capacidades de puerta de enlace de IA](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## ¿Por qué MCP + Azure API Management?

Una herramienta MCP puede usar una operación de API existente. API Management expone operaciones seleccionadas
a través de un servidor MCP mientras aplica las directivas de puerta de enlace que configures.

## Descripción general

Este caso explora cómo exponer operaciones de API seleccionadas como herramientas MCP.

El flujo de trabajo opcional del portal sigue las
[instrucciones de API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
La compatibilidad de tu implementación con la revisión de destino debe probarse por separado.
Para verificar la compatibilidad con MCP 2026-07-28 del punto de conexión Streamable HTTP,
usa un cliente SDK moderno estricto
para transmitir `server/discover`, inspeccionar `supportedVersions` y probar
`tools/list` y un `tools/call` de solo lectura. El
[cliente de documentación](./docs-mcp/solution/python/README.md) demuestra ese límite de
descubrimiento; una implementación de APIM también necesita su propia configuración de autenticación.

## Características principales

- Seleccionar qué operaciones se exponen como herramientas.
- Configurar directivas, como un límite de velocidad, para esas operaciones.

## Practicar sin implementar

Imagina una API con `GET /orders/{id}` y `DELETE /orders/{id}`. Elige la
operación `GET` de solo lectura como primera herramienta. Anota el ID de pedido obligatorio,
el permiso que necesita quien realiza la llamada y qué debería ocurrir si el pedido
no existe. Un límite de velocidad protege la capacidad, pero no autoriza el acceso; no
expongas la operación de eliminación sin una necesidad empresarial explícita y su aprobación.

## Opcional: Importar una API

Si tu instancia de API Management no contiene una API, sigue
[Importar y publicar una API de backend](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opcional: Exponer una API como servidor MCP

Para exponer los puntos de conexión de la API, sigamos estos pasos:

1. Ve a Azure Portal y a la siguiente dirección <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Ve a tu instancia de API Management.

1. En el menú de la izquierda, selecciona APIs > MCP Servers > + Create new MCP Server.

1. En API, selecciona una API REST para exponerla como servidor MCP.

1. Selecciona una o varias operaciones de API para exponerlas como herramientas. Puedes seleccionar todas las operaciones o solo algunas específicas.

    ![Seleccionar métodos para exponer](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Selecciona **Create**.

1. Ve a las opciones de menú **APIs** y **MCP Servers**; deberías ver lo siguiente:

    ![Ver el servidor MCP en el panel principal](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Se ha creado el servidor MCP y las operaciones de API se exponen como herramientas. El servidor MCP aparece en el panel MCP Servers. La columna URL muestra el punto de conexión del servidor MCP, al que puedes llamar para realizar pruebas o desde una aplicación cliente.

## Opcional: Configurar directivas

Las directivas son reglas XML que se aplican a las solicitudes. El siguiente ejemplo limita las llamadas
por dirección IP del cliente. Un límite de velocidad no sustituye a la autenticación ni a la autorización.

Así puedes configurar una directiva para limitar la frecuencia de las llamadas a tu servidor MCP:

1. En el portal, en APIs, selecciona **MCP Servers**.

1. Selecciona el servidor MCP que creaste.

1. En el menú de la izquierda, en MCP, selecciona **Policies**.

1. En el editor de directivas, agrega o edita las directivas que quieras aplicar a las herramientas del servidor MCP. Las directivas se definen en formato XML. Por ejemplo, puedes agregar una directiva para limitar las llamadas a las herramientas del servidor MCP (en este ejemplo, 5 llamadas cada 30 segundos por dirección IP del cliente). Este es el XML que limitará la frecuencia:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Esta es una imagen del editor de directivas:

    ![Editor de directivas](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Pruébalo

Asegurémonos de que nuestro servidor MCP funciona según lo previsto.

> [!NOTE]
> Azure API Management expone actualmente este servidor a través del punto de conexión
> Streamable HTTP `/mcp`. El transporte HTTP+SSE `/sse` antiguo está obsoleto y
> solo debería usarse con clientes heredados.

VS Code con GitHub Copilot es la aplicación host; crea un cliente MCP
para cada servidor configurado. Para la configuración nativa, usa **MCP: Add Server** y guarda
el servidor en **Copilot Global** o, si está disponible, en un `.mcp.json` en la raíz del espacio de trabajo.
Estos destinos nativos usan el esquema `mcpServers`:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

No uses `.vscode/mcp.json` para una nueva configuración de Copilot. Ese archivo,
administrado por el editor, usa el esquema `servers` para el arnés Local obsoleto. Consulta
[la guía de configuración MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conocer los destinos actuales y los detalles de compatibilidad.

Si tu producto de APIM requiere una clave de suscripción, configura
**Ocp-Apim-Subscription-Key**. Este mecanismo de acceso específico de APIM no es un
token de portador OAuth. Proporciona la clave sin el prefijo `Bearer` y no la almacenes
en un archivo de configuración compartido. La configuración nativa puede hacer referencia a una
variable de entorno:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Define `APIM_KEY` en el entorno disponible para el host de Copilot. Para una
implementación de MCP protegida con OAuth, sigue las
[instrucciones de seguridad de MCP de APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
y la [especificación de autorización MCP actual](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
una clave de suscripción no sustituye la autorización del usuario.

Las capturas de pantalla de APIM enlazadas muestran una configuración anterior administrada por el editor y quizá no
coincidan con la interfaz actual de Copilot. Los pasos de la interfaz de usuario de VS Code y el punto de conexión remoto no se
han probado en esta lección.

### Usar el modo Agent

Después de agregar el servidor a través de un destino nativo de Copilot, abre el modo Agent
y comprueba si aparecen sus herramientas. La interfaz actual puede diferir de las
capturas de pantalla enlazadas, que muestran un flujo de configuración anterior.

Debería aparecer un icono de herramientas como este, con las herramientas expuestas por tu servidor:

![Herramientas del servidor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Haz clic en el icono de herramientas y deberías ver una lista de herramientas como esta:

    ![Herramientas](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Escribe una instrucción en el chat para invocar la herramienta. Por ejemplo, si seleccionaste una herramienta para obtener información sobre un pedido, puedes preguntarle al agente sobre un pedido. Este es un ejemplo de instrucción:

    ```text
    get information from order 2
    ```

    Ahora aparecerá un icono de herramientas que te pedirá que continúes con la llamada a una herramienta. Selecciona la opción para seguir ejecutando la herramienta; entonces deberías ver un resultado como este:

    ![Resultado de la instrucción](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **lo que ves arriba depende de las herramientas que hayas configurado, pero la idea es obtener una respuesta de texto como la anterior**

## Comprobar y solucionar problemas

Para una herramienta de pedidos de solo lectura, espera una respuesta para un pedido que quien realiza la llamada
esté autorizado a consultar, o un error explícito si no existe. La respuesta exacta
depende del backend; no se garantiza que exista el ID de pedido del ejemplo.
Si el servidor no aparece en VS Code, comprueba la URL y la configuración según
[la guía de configuración MCP de VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Si se rechaza una solicitud, comprueba la suscripción de APIM y la directiva de autorización;
nunca pegues claves en archivos controlados por el código fuente. Si falla el descubrimiento, verifica la
versión del protocolo compatible con la puerta de enlace implementada, en lugar de asumir que un punto de conexión
HTTP está actualizado.

## Resumen

La puerta de enlace expone operaciones de API seleccionadas como herramientas y aplica las
directivas configuradas. La selección, la autorización y la limitación de velocidad son decisiones independientes.
Elimina los recursos creados para este ejercicio cuando ya no los necesites, de acuerdo con
las directivas de limpieza y retención de tu organización.


## Referencias

Así puedes obtener más información:

- [Tutorial sobre Azure API Management y MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Ejemplo en Python: Proteger servidores MCP remotos con Azure API Management (experimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Laboratorio de autorización de clientes MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Usar la extensión de Azure API Management para VS Code para importar y administrar API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Registrar y detectar servidores MCP remotos en Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Puerta de enlace de IA](https://github.com/Azure-Samples/AI-Gateway) Excelente repositorio que muestra muchas capacidades de IA con Azure API Management
- [Talleres sobre puertas de enlace de IA](https://azure-samples.github.io/AI-Gateway/)  Incluye talleres que usan Azure Portal, una excelente forma de empezar a evaluar las capacidades de IA.

## Qué sigue

- Caso opcional anterior: [Azure DevOps y YouTube](./UpdateADOItemsFromYT.md)
- Siguiente caso opcional: [Publicación en redes sociales](./publora-social-publishing.md)
- Volver a: [Resumen de casos prácticos](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->