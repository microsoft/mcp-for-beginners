# Ejecutar este ejemplo

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Lo que aprenderás

Inicia un servidor e inspecciona su herramienta, recurso y solicitud.

## Requisitos previos

Necesitas [Node.js](https://nodejs.org/) 26.14.0 LTS, que incluye `npm` y `npx`. Usa una versión LTS compatible.
Este ejemplo acompaña a [tu primer servidor](../../README.md). Proporciona una
herramienta de suma, un recurso de saludo y una solicitud de revisión de código. Ejecuta los comandos
siguientes desde este directorio.

## Conceptos

Una herramienta realiza una acción, un recurso proporciona datos y una solicitud ofrece un
mensaje reutilizable. El transporte stdio transmite mensajes MCP a través de la entrada y
salida estándar de un proceso.

## -1- Instalar las dependencias

```bash
npm ci
```

## -2- Compilar el ejemplo

```bash
npm run build
```

Esto compila `src/index.ts` en `build/index.js`.

## -3- Ejecutar el ejemplo

```bash
npm start
```

El servidor usa el transporte stdio, así que no imprime nada y espera a un cliente en stdin. Pulsa `Ctrl+C` para detenerlo.

## -4- Probar el ejemplo

No necesitas mantener en ejecución el servidor del paso 3: el inspector inicia su propia copia del servidor. Ejecuta el siguiente comando:

```bash
npm run inspector
```

Esto debería iniciar un servidor web con una interfaz visual que te permite probar el ejemplo.

Una vez conectado el servidor:

- prueba a enumerar las herramientas y ejecuta `add`, con los argumentos 2 y 4; deberías ver 6 en el resultado.
- ve a los recursos y las plantillas de recursos y selecciona `greeting`; escribe un nombre y deberías ver un saludo con el nombre que proporcionaste.
- ve a las solicitudes y selecciona `review-code`; escribe algo de código y deberías ver una solicitud que pide revisarlo.

### Pruebas en modo CLI

El inspector que ejecutaste es una aplicación de Node.js. También puedes iniciarlo en modo CLI ejecutando el siguiente comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Esto enumera las herramientas del servidor. El resultado incluye una herramienta `add` con entradas numéricas
`a` y `b`, como se muestra a continuación; pueden aparecer metadatos adicionales:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Para invocar una herramienta, escribe:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

El texto devuelto incluye `3`, como se muestra a continuación; pueden aparecer metadatos
adicionales:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Para leer el recurso de saludo, escribe:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

El contenido devuelto incluye un saludo, como se muestra a continuación; pueden aparecer
metadatos adicionales:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Lee más sobre el [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Solución de problemas

Si tu registro de npm no encuentra Inspector 2.18.0, usa las
[instrucciones para compilar desde el código fuente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para compilar su CLI en su lugar. La CLI compilada desde el código fuente es independiente de la interfaz web.

## Comprueba lo que has aprendido

¿Inspector necesita que el servidor del paso 3 siga en ejecución? No. Inspector
inicia su propio servidor.

## Resumen

El servidor expone una herramienta, una plantilla de recurso y una solicitud a través de stdio.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->