# Ejecutar este ejemplo

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un cliente que inicia y se comunica con un servidor MCP local.

## Qué aprenderás

Obtén un prompt, lee un recurso y llama a una herramienta.

## Requisitos previos

Necesitas [Node.js](https://nodejs.org/) 26.14.0 LTS. Usa una versión LTS compatible.
Este ejemplo acompaña a la [lección del cliente](../../README.md).
Ejecuta los comandos de abajo desde este directorio.

## -1- Instalar las dependencias

```bash
npm ci
```

## -2- Compilar el ejemplo

```bash
npm run build
```

Esto compila el servidor (`src/index.ts`) y el cliente (`src/client.ts`)
en `build/`.

## -3- Ejecutar el cliente

```sh
npm run client
```

El cliente inicia el servidor a través de la entrada y salida estándar (stdio), así que
no necesitas una terminal separada para el servidor. Obtiene un prompt (un mensaje reutilizable),
muestra las plantillas de recursos (patrones para las direcciones de los recursos), lee el
recurso `greeting://hello`, llama a la herramienta `add` y luego se cierra.

Deberías ver un resultado similar a:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

El resultado de la herramienta puede incluir metadatos adicionales.

## Solución de problemas

Si el cliente no encuentra el servidor, ejecuta primero `npm ci` y `npm run build` en este
directorio. El cliente inicia `build/index.js` por sí mismo.

## Comprueba lo que has aprendido

¿Necesitas una terminal separada para el servidor? No. El cliente inicia el servidor stdio.

## Resumen

El cliente inicia un servidor, usa su prompt, recurso y herramienta, y luego lo cierra.

## Qué sigue

Continúa con la [lección del cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->