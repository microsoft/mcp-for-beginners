# MCP Apps

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Avanzado; opcional. **Estimación de planificación:** 60–120 minutos, sin incluir
la configuración. **Requisito previo:** Crear y probar un servidor en la
[ruta de aprendizaje básica](../README.md#your-learning-path).

**Ruta opcional:** Explora
[la obtención de datos de MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) o
vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

MCP Apps permite que un servidor proporcione una interfaz interactiva junto con el
resultado de una herramienta. Un host compatible puede mostrar esa interfaz, para que el alumno pueda trabajar
con el resultado sin crear un frontend independiente.

## Descripción general

Esta lección presenta la extensión MCP Apps y muestra cómo crear y
probar una aplicación sencilla en un host compatible.

## Objetivos de aprendizaje

Para obtener el ejemplo completo en TypeScript en `code/typescript/my-app`, ejecuta
`npm ci` seguido de `npm test` desde ese directorio. La prueba compila la interfaz de usuario
y usa un cliente oficial del SDK a través de stdio para llamar a todas las herramientas y leer todos los
recursos. Los ejemplos usan el SDK modular 2.4.0, la extensión MCP Apps 2.0.4,
y el protocolo `2026-07-28`.

Al final de esta lección, podrás:

- Explicar qué son MCP Apps.
- Cuándo usar MCP Apps.
- Crear e integrar tus propias MCP Apps.

## MCP Apps: cómo funciona

La idea de MCP Apps es proporcionar una respuesta que, en esencia, sea un componente que se pueda representar. Este componente puede tener tanto elementos visuales como interactividad, por ejemplo, clics en botones, entrada del usuario y mucho más. Empecemos por el lado del servidor y nuestro MCP Server. Para crear un componente de MCP App, debes crear una herramienta y también el recurso de la aplicación. Estas dos partes se conectan mediante un resourceUri. 
Los fragmentos siguientes ilustran las distintas partes; consulta el
[ejemplo completo](./code/typescript/README.md) para ver todas las importaciones, los registros de recursos
y las instrucciones de inicio.

Aquí tienes un ejemplo. Intentemos visualizar qué implica y qué hace cada parte:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Este diagrama describe la arquitectura para crear un componente y su lógica.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Ahora describamos las responsabilidades del backend y del frontend, respectivamente.

### El backend

Aquí tenemos que hacer dos cosas:

- Registrar las herramientas con las que queremos interactuar.
- Definir el componente. 

**Registrar la herramienta**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

El código anterior describe el comportamiento, en el que se expone una herramienta llamada `get-time`. No recibe ninguna entrada, pero termina generando la hora actual. Podemos definir un `inputSchema` para las herramientas en las que necesitamos aceptar datos del usuario. 

**Registrar el componente**

En el mismo archivo, también tenemos que registrar el componente:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Observa que mencionamos `resourceUri` para conectar el componente con sus herramientas. También es interesante la función de retorno de llamada, donde cargamos el archivo de interfaz de usuario y devolvemos el componente.

### El frontend del componente

Al igual que en el backend, aquí hay dos partes:

- Un frontend escrito en HTML puro.
- Código que gestiona los eventos y lo que debe hacerse, por ejemplo, llamar a herramientas o enviar mensajes a la ventana principal.

**Interfaz de usuario**

Echemos un vistazo a la interfaz de usuario.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Conexión de eventos**

La última parte es la conexión de eventos. Esto significa identificar qué partes de nuestra interfaz de usuario necesitan controladores de eventos y qué hacer cuando se producen eventos:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Como puedes ver arriba, este es código normal para conectar elementos del DOM a eventos. Cabe destacar la llamada a `callServerTool`, que termina llamando a una herramienta en el backend.

## Hosts con y sin compatibilidad con MCP Apps

MCP Apps es una extensión opcional y estable llamada `io.modelcontextprotocol/ui`.
Un host que la admite anuncia la extensión en
`io.modelcontextprotocol/clientCapabilities` en cada solicitud. La
[descripción general de las extensiones](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
indica que una extensión omitida debe considerarse no compatible, y que un servidor que ofrezca
herramientas con una interfaz de usuario mejorada debe seguir devolviendo contenido de texto significativo para los clientes que
no admitan la extensión de interfaz de usuario.

| Paso | Host que anuncia `io.modelcontextprotocol/ui` | Host sin la extensión |
| --- | --- | --- |
| Mostrar las herramientas | Lee `_meta.ui.resourceUri` y puede precargar el recurso `ui://`. | Ve una herramienta normal y no tiene uso para los metadatos de la interfaz de usuario. |
| Llamar a una herramienta | Representa el recurso de interfaz de usuario, normalmente en un iframe aislado que aplica `_meta.ui.csp`, y le pasa el resultado. | Muestra solo el `content` de la herramienta, como la cadena de hora de `get-time`. |
| Acciones de seguimiento | La aplicación llama a `callServerTool()` a través del host. | El modelo o el usuario llaman a las herramientas directamente. |
| Qué puede asumir el servidor | Solo que se anunció la extensión. El host puede decidir no representarla. | Nada sobre la representación. El resultado de texto debe ser suficiente por sí solo. |

Todas las herramientas del ejemplo de esta lección devuelven un resultado de texto, así que siguen funcionando en
un host que no puede representar la interfaz. La
[prueba del servidor](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) del ejemplo usa un cliente sencillo del SDK
que no anuncia la extensión de interfaz de usuario, llama a todas las herramientas y comprueba el texto
de cada resultado. Como práctica recomendada, no incluyas información solo en la interfaz y
no consideres que la compatibilidad con el protocolo `2026-07-28` implica compatibilidad con MCP Apps; comprueba la
extensión anunciada.

## Gestión de la entrada del usuario

Hasta ahora, hemos visto un componente con un botón que, al hacer clic en él, llama a una herramienta. Veamos si podemos añadir más elementos de interfaz, como un campo de entrada, y enviar argumentos a una herramienta. Implementemos una función de preguntas frecuentes. Así es como debería funcionar:

- Debe haber un botón y un elemento de entrada donde el usuario escriba una palabra clave para buscar, por ejemplo, «Envío». Esto debe llamar a una herramienta en el backend que busque en los datos de las preguntas frecuentes.
- Una herramienta que admita la búsqueda mencionada en las preguntas frecuentes.

Primero, añadamos la compatibilidad necesaria al backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Aquí vemos cómo rellenamos `inputSchema` y le damos un esquema `zod`, así:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

En el esquema anterior declaramos que tenemos un parámetro de entrada llamado `query` y que es opcional, con un valor predeterminado de «shipping». 

Bien, pasemos a *mcp-app.html* para ver qué interfaz debemos crear:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

La etiqueta visible identifica la entrada. A continuación, conecta los eventos en
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

En el código anterior:

- Creamos referencias a los elementos interactivos de la interfaz de usuario.
- Gestionamos el clic en un botón para extraer el valor del elemento de entrada y también llamamos a `app.callServerTool()` con `name` y `arguments`, donde este último pasa `query` como valor. 

Lo que ocurre en realidad cuando llamas a `callServerTool` es que se envía un mensaje a la ventana principal, y esa ventana termina llamando al MCP Server.

### Pruébalo

Si lo pruebas, ahora deberías ver lo siguiente:
Estas imágenes ilustran el ejemplo; las interfaces de los hosts pueden variar.

![Campo de consulta de preguntas frecuentes con una respuesta de carga y el botón Obtener respuesta de preguntas frecuentes](../../../../translated_images/es/faq.f78abe6b2cc68c83.webp)

y aquí probamos con una entrada como «warranty»

![Consulta sobre la garantía que muestra una respuesta de garantía de un año y la hora del servidor](../../../../translated_images/es/faq-input.3e276f1c3d7e061e.webp)

Para ejecutar este código, ve a la [sección de código](./code/README.md)

## Pruebas en Visual Studio Code

Con el servidor de ejemplo en ejecución, selecciona **Copilot** como destino
de la sesión de VS Code. Ejecuta **MCP: Add Server**, elige **HTTP** e introduce
`http://127.0.0.1:3001/mcp`. Nombra el servidor y luego elige **Global** >
**Copilot Global**. Revisa cualquier mensaje de confianza antes de aceptarlo. Consulta la
[referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para conocer otros destinos de configuración.

Pide al host que use `get-faq` e inspecciona los detalles de la llamada a la herramienta. La
elección del modelo y la interfaz del host pueden variar:

![VS Code solicita permiso para ejecutar la herramienta Search FAQ.](../../../../translated_images/es/vscode-run.16cbab9436499f32.webp)

Por ejemplo, el host puede mostrar la interfaz de preguntas frecuentes:

![Interfaz de preguntas frecuentes en VS Code que muestra una respuesta sobre la garantía.](../../../../translated_images/es/vscode-ui.f2771dcfce25ca0f.webp)

## Tarea

Crea un juego de piedra, papel o tijera. Debe constar de lo siguiente:

Interfaz de usuario:

- una lista desplegable con opciones
- un botón para enviar una elección
- una etiqueta que indique quién eligió qué y quién ganó

Servidor:

- debe tener una herramienta de piedra, papel o tijera que acepte "choice" como entrada. También debe generar una elección de la computadora y determinar al ganador

## Solución

[Solución](./assignment/README.md)

## Resumen

MCP Apps permite que un servidor ofrezca una interfaz junto con sus datos. Un host puede
mostrar la interfaz en un iframe y transmitir sus mensajes al servidor.
Las bibliotecas para JavaScript y React ayudan a gestionar esa comunicación.

## Conclusiones clave

Esto es lo que aprendiste:

- MCP Apps es un nuevo estándar que puede ser útil cuando quieres ofrecer tanto datos como funciones de interfaz de usuario.
- Los hosts pueden aislar las interfaces de las aplicaciones en un iframe. El aislamiento por sí solo no
  reemplaza la revisión de la aplicación, sus permisos y los controles de seguridad del host.

## Comprueba tu comprensión

¿Colocar una aplicación en un iframe basta por sí solo para que sea seguro confiar en ella? No. Revisa
también la aplicación, los permisos, el manejo de mensajes y los controles de seguridad del host.

## Qué sigue

Vuelve a [la ruta de aprendizaje](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->