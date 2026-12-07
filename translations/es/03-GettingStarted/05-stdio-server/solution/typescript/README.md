# Servidor stdio de TypeScript

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor MCP local que se comunica mediante la entrada y salida estándar.
El host inicia el servidor como un subproceso e intercambia solicitudes y respuestas
estructuradas de JSON-RPC a través de esos flujos.

## Qué aprenderás

Descubre y llama herramientas mediante el transporte stdio.

## Requisitos previos

Usa Node.js 26.14.0 LTS y el SDK modular 2.4.0.
Esta muestra acompaña la [lección de stdio](../../README.md).

## Configuración y ejecución

Desde este directorio:

```sh
npm ci
npm run build
npm run inspector
```

Selecciona la era de protocolo moderna en Inspector. Para una comprobación solo con la CLI:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

La lista de herramientas incluye `add`, `multiply`, `get_greeting` y `get_server_info`.
Por ejemplo, `add` con `a` establecido en `2` y `b` establecido en `3` devuelve
`2 + 3 = 5`.

Si el registro de paquetes no puede encontrar Inspector 2.17.0, usa las
[instrucciones para compilar desde el código fuente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa solo con la CLI.

Llama a `add(a,b)`, `multiply(a,b)`, `get_greeting(name)` y `get_server_info()`.
`serveStdio(createServer)` gestiona el descubrimiento y los sobres de solicitud modernos
(la información que acompaña a cada solicitud). El SDK agrega campos wire `resultType`
y de caché para describir la integridad y reutilización de las respuestas; quienes llaman no
inicializan una sesión MCP. Los diagnósticos de inicio se envían a stderr, nunca a stdout.

`npm start` espera la entrada JSON-RPC y no abre un puerto HTTP. Un host
normalmente inicia este proceso por sí mismo. Usa un host que admita el descubrimiento de `2026-07-28`
y fija esa versión en lugar de dar por sentado el valor predeterminado de un SDK.

## Solución de problemas

Si Inspector no puede iniciar el servidor, comprueba que `npm ci` y `npm run build`
se hayan completado en este directorio antes de volver a intentarlo.

## Comprueba lo que has aprendido

¿`npm start` abre un puerto HTTP? No. El servidor espera mensajes por stdio.

## Resumen

Un host MCP inicia el servidor como un subproceso e intercambia mensajes por stdio.

## Qué sigue

Continúa con [HTTP transmisible](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->