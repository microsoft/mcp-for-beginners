# Tarea de la aplicación de piedra, papel o tijera

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este es un proyecto inicial de stdio, no un conjunto de archivos para copiar sobre otro proyecto.

## Qué aprenderás

Amplía la presentación del resultado de una herramienta en una aplicación MCP.

## Requisitos previos

Revisa la [lección de MCP Apps](../../README.md) y usa Node.js 26.14.0 LTS
con un clon completo del repositorio.

## Compilar y ejecutar

Desde este directorio:

```sh
cd my-app
npm ci
npm run build
```

Desde `my-app`, configura un host moderno compatible con MCP Apps para iniciar el servidor
con `node --import tsx main.ts`, o usa Inspector para iniciarlo e invocarlo:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

El resultado indica una victoria, una derrota o un empate; la elección del servidor es aleatoria.
El host o Inspector inicia el servidor mediante la entrada y salida estándar
(stdio), así que no ejecutes un `npm start` separado para esa conexión.

## Amplía la aplicación

La herramienta `play-rps` enlaza con el recurso `ui://get-time/mcp-app.html` incluido.
Amplía la presentación del resultado en `src/mcp-app.ts` y vuelve a compilar. Usa el
[ejemplo HTTP completo](../../code/typescript/README.md) para conectar el
host de navegador incluido en lugar de configurar un host stdio de escritorio.

## Solución de problemas

Si el recurso de la interfaz de usuario no se puede cargar, vuelve a compilar desde `my-app` para generar su HTML.
Si Inspector no se puede instalar desde tu registro, consulta la
[alternativa de compilación desde el código fuente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Comprueba tu comprensión

¿Este iniciador stdio incluye el host del navegador? No. Usa el ejemplo HTTP enlazado
y su host para probar en el navegador.

## Resumen

El host representa un recurso de aplicación vinculado a la herramienta `play-rps`.

## Qué sigue

Compara tus cambios con el [ejemplo HTTP completo](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->