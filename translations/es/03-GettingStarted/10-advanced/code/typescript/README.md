# Manejadores de herramientas de bajo nivel

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor local con un registro de herramientas tipado y manejadores de solicitudes de bajo nivel.

## Qué aprenderás

Enumera las herramientas y valida sus argumentos antes de invocar un manejador.

## Requisitos previos

Usa Node.js 26.14.0 LTS y el SDK modular 2.4.0. Este ejemplo mantiene un registro de herramientas tipado
e instala manejadores de métodos de cadena de bajo nivel para `tools/list`
y `tools/call` mediante `McpServer.server`. Zod valida los argumentos antes de que se ejecuten
las devoluciones de llamada; el SDK añade el sobre moderno de solicitud y respuesta.
Revisa primero [la lección sobre servidores avanzados](../../README.md).

## Instalar, compilar y ejecutar

Desde este directorio:

```sh
npm ci
npm run build
npm start
```

El servidor escribe diagnósticos de inicio en stderr y espera JSON-RPC en
stdin. Que no haya salida en stdout no significa que haya fallado. Deténlo con **Ctrl+C**.

## Probar

```sh
npm test
```

La prueba compila el ejemplo, comprueba las devoluciones de llamada aritméticas y los esquemas JSON,
y llama a ambas herramientas mediante el cliente oficial del SDK fijado en `2026-07-28`.

Con Inspector 2.17.0:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

La lista contiene `add` y `subtract`, que requieren `a` y `b` numéricos.
La llamada devuelve un resultado de texto que contiene la respuesta de la devolución de llamada `3`.
El resultado de la herramienta también incluye los argumentos proporcionados; usa valores
no confidenciales al probar el ejemplo.

Usa `--tool-name add2` para probar una herramienta desconocida, o `--tool-arg a=1 c=2`
para omitir `b` obligatorio. Inspector puede rechazar nombres desconocidos antes del envío;
una llamada directa llega al resultado `isError: true` del servidor. Los argumentos no válidos
devuelven un error de herramienta con el diagnóstico de Zod, no un resultado aritmético
correcto.

Consulta [el conjunto de pruebas de protocolo compartido](../../../tests/javascript/README.md) para
ver las comprobaciones de la comunicación sin procesar y la alternativa de Inspector basada en la fuente oficial cuando un registro
no contiene la versión fijada.

## Solución de problemas

Si un comando no encuentra un archivo compilado o un paquete, ejecuta `npm ci` y
`npm run build` en este directorio antes de volver a intentarlo.

## Comprueba lo que has aprendido

¿Qué ocurre cuando quien llama omite un argumento obligatorio? El validador informa
de un error de herramienta en lugar de devolver un resultado aritmético.

## Resumen

El registro describe las herramientas y valida sus argumentos antes del envío.

## Qué sigue

Vuelve a [la lección sobre servidores avanzados](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->