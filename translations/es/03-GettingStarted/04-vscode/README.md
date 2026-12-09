# Consumir un servidor desde el modo Agent de GitHub Copilot

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Principiante. **Estimación de planificación:** 45–90 minutos, sin contar la configuración.
**Requisito previo:** [Crear un cliente](../02-client/README.md), un servidor MCP
local, Visual Studio Code y la extensión GitHub Copilot.
El ejercicio usa Node.js 26.14.0 LTS y un clon completo del repositorio.

**Recorrido:** [Anterior: Cliente con un LLM](../03-llm-client/README.md) |
[Siguiente: Transporte stdio](../05-stdio-server/README.md).

Visual Studio Code con GitHub Copilot es un host MCP. El host crea un
cliente MCP para cada servidor, lo que pone a disposición las herramientas de ese servidor en
tu editor. Por ejemplo, un servidor MCP de GitHub puede permitirte trabajar con GitHub mediante
indicaciones, en lugar de escribir cada comando en una terminal.

## Descripción general

Esta lección explica cómo conectar un servidor MCP a una sesión de Copilot en
Visual Studio Code.

## Objetivos de aprendizaje

Al final de esta lección, podrás:

- Consumir un servidor MCP mediante Visual Studio Code.
- Ejecutar capacidades como herramientas mediante GitHub Copilot.
- Configurar Visual Studio Code para encontrar y administrar tu servidor MCP.

## Uso

Usa la interfaz de VS Code para añadir el servidor a una sesión de Copilot. Revisa el
comando y los permisos de un servidor antes de iniciarlo.

### Ejemplos de la interfaz anterior

Estas capturas de pantalla ilustran una interfaz anterior. Sigue los pasos actuales
que se indican a continuación para las sesiones de Copilot.

![Menú anterior del modo de chat con Agent seleccionado.](../../../../translated_images/es/chat-mode-agent.729a22473f822216.webp)
![Selector de herramientas anterior con una lista de herramientas de los servidores fetch y memory.](../../../../translated_images/es/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Lista anterior de servidores que muestra los servidores fetch y memory detenidos.](../../../../translated_images/es/mcp-list-servers.fce89eefe3f30032.webp)

Hablemos más sobre cómo usar la interfaz visual en las siguientes secciones.

## Enfoque

Este es el enfoque general que debemos seguir:

- Configurar un archivo para encontrar nuestro servidor MCP.
- Iniciar/conectar con dicho servidor para que muestre sus capacidades.
- Usar dichas capacidades a través de la interfaz de GitHub Copilot Chat.

Bien, ahora que entendemos el flujo, probemos a usar un servidor MCP desde Visual Studio Code mediante un ejercicio.

## Ejercicio: Consumir un servidor

En este ejercicio, configuraremos Visual Studio Code para que encuentre tu servidor MCP y puedas usarlo desde la interfaz de GitHub Copilot Chat.

### -1- Compilar el servidor

Este ejemplo supone que abriste este repositorio en VS Code e inicia el
[primer servidor de TypeScript](../01-first-server/solution/typescript/README.md).
Primero, compila ese servidor en su propia carpeta de proyecto:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Añadir el servidor a Copilot

1. En una sesión de chat de VS Code, selecciona **Copilot** como destino de la sesión.
1. Abre la paleta de comandos, ejecuta **MCP: Add Server** y elige **Command
   (stdio)**.
1. Introduce `node` seguido de la ruta absoluta al archivo
   `01-first-server/solution/typescript/build/index.js` compilado en tu copia del repositorio.
   Pon la ruta entre comillas si contiene espacios.
1. Asigna al servidor el nombre `hello-mcp` y elige **Global** > **Copilot Global**.
   Revisa el aviso de confianza del servidor antes de aceptarlo.

La configuración guiada utiliza la configuración nativa de Copilot. El formato anterior
`.vscode/mcp.json` `servers` lo administra el editor y pertenece al
arnés local obsoleto; se pueden reenviar las entradas existentes que cumplan los requisitos, pero
no debería usarse como opción predeterminada para una nueva configuración de Copilot. Consulta la
[referencia de configuración](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para obtener información sobre cómo compartir el espacio de trabajo y la compatibilidad.

### -3- Ejecutar una herramienta

1. Pídele a Copilot que use la herramienta de suma `hello-mcp` para sumar 22 y 1.
1. Revisa y aprueba la llamada a la herramienta si se te solicita. Comprueba los detalles de la llamada
   para confirmar que usó la herramienta `add` y devolvió 23.

Si el servidor no se inicia, comprueba la ruta absoluta, confirma que `node` está en
tu PATH y revisa la salida del servidor mediante **MCP: List Servers**. Para
obtener más ayuda, consulta [Solución de problemas de MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tarea

Añade el servidor a Copilot, llama a su herramienta `add` y examina el resultado.
Después, desactiva el servidor cuando ya no lo necesites.

## Solución

[Solución](./solution/README.md)

## Conclusiones clave

Las conclusiones de este capítulo son las siguientes:

- Visual Studio Code con GitHub Copilot es un host que crea un cliente para
  cada servidor MCP al que se conecta.
- La interfaz de GitHub Copilot Chat es la forma de interactuar con los servidores.
- La configuración nativa de Copilot es distinta del formato anterior administrado por el editor.
  No incluyas claves de API en archivos de configuración compartidos.

## Comprueba lo que has aprendido

¿Por qué revisar la llamada a la herramienta además de la respuesta del chat? Los detalles de la llamada
muestran qué herramienta MCP se invocó y qué devolvió.

## Ejemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../samples/csharp/README.md)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../samples/python/README.md)

## Recursos adicionales

- [Documentación de Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Qué sigue

- Siguiente: [Crear un servidor stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->