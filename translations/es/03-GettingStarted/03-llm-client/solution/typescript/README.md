# Ejecutar este ejemplo

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este cliente usa un modelo de lenguaje grande (LLM) de un proveedor: enumera las
herramientas del servidor MCP, se las pasa al modelo y llama a la herramienta que el modelo elige.

## Qué aprenderás

Pasar definiciones de herramientas MCP a un modelo y ejecutar la herramienta que seleccione.

## Requisitos previos

Necesitas [Node.js](https://nodejs.org/) 26.14.0 LTS y una implementación de modelo en
Microsoft Foundry (Azure OpenAI). Usa una versión LTS compatible de Node.js.
Ejecuta los comandos siguientes desde este directorio. Las solicitudes al proveedor pueden generar cargos.

## -1- Instalar las dependencias

```bash
npm ci
```

## -2- Configurar Microsoft Foundry

Para una comprobación sin conexión, ejecuta `npm test`. Compila el ejemplo, simula el
punto de conexión del modelo en localhost y prueba la aprobación y la denegación no interactiva. Esto
no verifica una implementación activa de Microsoft Foundry.

Implementa un modelo activo, como `gpt-5.1`, en Microsoft Foundry y, luego, configura:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

En PowerShell, configura los mismos valores con:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Reemplaza los marcadores de posición con tus propios valores. `AZURE_OPENAI_DEPLOYMENT` es
el nombre de la implementación, que puede ser distinto del nombre del modelo. No confirmes claves.
El proveedor recibe el prompt y las descripciones de las herramientas. Usa ejemplos
que no sean confidenciales y revisa las políticas de tratamiento de datos de tu proveedor.

## -3- Compilar el ejemplo

```bash
npm run build
```

## -4- Ejecutar el cliente

```sh
npm run client
```

El cliente inicia el servidor (`build/index.js`) mediante la entrada estándar y
la salida estándar (stdio), y se cierra cuando termina. Deberías ver un resultado similar a:
Si el modelo selecciona una herramienta, revisa su nombre y sus argumentos, y escribe `y` para
aprobarla. La denegación o la entrada no interactiva falla de forma segura. El modelo puede
responder sin seleccionar una herramienta.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Este ejemplo imprime el resultado de la herramienta; no envía ese resultado de vuelta al
modelo para obtener una respuesta final. Los registros incluyen los argumentos y los resultados de las herramientas, así que usa
entradas que no sean confidenciales y revisa los registros antes de compartirlos.

## Solución de problemas

Si el cliente informa que se requieren `AZURE_OPENAI_ENDPOINT` y
`AZURE_OPENAI_API_KEY`, configúralos en el terminal donde ejecutes
el cliente. Si no se encuentra la implementación, comprueba el punto de conexión y
`AZURE_OPENAI_DEPLOYMENT` con respecto a tu implementación de Foundry.

## Comprueba lo que has aprendido

¿La prueba sin conexión demuestra que tu implementación de Foundry funciona? No. Simula el
punto de conexión del modelo y no comprueba la autorización en la nube.

## Resumen

El modelo selecciona una herramienta y el cliente MCP la ejecuta.

## Qué sigue

Continúa con [usar un servidor en VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->