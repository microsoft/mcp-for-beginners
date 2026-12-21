# Rust Streamable HTTP server

Esta lección apunta a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecute un servidor local de calculadora en Rust sobre Streamable HTTP.

## Qué aprenderás

Servir y probar una herramienta de suma a través de HTTP.

## Requisitos previos

Utilice el SDK oficial de Rust `rmcp` 3.12.1 y Node.js para Inspector.
Utilice Rust 1.100.1 (edición 2024).
Ejecute los comandos siguientes desde este directorio.
Consulte la [lección Streamable HTTP](../../../README.md).

## -1- Instale las dependencias y compile el proyecto

```bash
cargo build --locked
```

## -2- Ejecute el ejemplo

```bash
cargo run --locked
```

El servidor escucha en `http://127.0.0.1:8000` y sirve MCP a través de HTTP de transmisión continua
en `/mcp`. Prepare la CLI de Inspector 2.18.0 compilada desde el código fuente como se describe en las
[primeras instrucciones del servidor](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
y luego pruébela en modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

La llamada a la herramienta devuelve texto `6` con `isError: false`. En PowerShell, use
`$env:INSPECTOR_CLI` en lugar de `"$INSPECTOR_CLI"` y reemplace cada
`\` con una comilla invertida.

Este es un ejemplo local sin autenticación para aprendizaje, no un despliegue de producción.
Se vincula únicamente al loopback y comprueba la cabecera `Host`. Las solicitudes del navegador con un
`Origin` encabezado son rechazadas; los clientes de línea de comandos sin `Origin` están permitidos.

Cada solicitud lleva su propio contexto de protocolo en `_meta` y la cabecera estándar
`Mcp-Method` encabezado (`Mcp-Name` para llamadas a herramientas). El servidor usa respuestas sin estado,
no un intercambio de inicialización, identificadores de sesión ni un flujo de eventos GET.

## -3- Pruebe el ejemplo

```bash
cargo test --locked
```

Las pruebas enlazan un puerto de loopback no usado y ejercitan descubrimiento, listado y suma
con el cliente oficial de Rust y solicitudes HTTP crudas. Verifican tipos de resultado,
muestran sugerencias de caché, versiones no compatibles, orígenes y hosts de navegador rechazados,
y la ausencia de un ID de sesión y de un endpoint GET.

## Lo que aprendiste

Servir una herramienta calculadora sobre Streamable HTTP sin estado con contexto por solicitud.

## Solución de problemas

Si Inspector no puede conectarse, verifique que el servidor esté en ejecución en el puerto 8000 y
que ningún otro proceso esté usando el puerto.

## Comprueba tu comprensión

¿Es el servidor loopback un despliegue de producción? No. No autentica
a los llamantes y está destinado al aprendizaje local.

## Resumen

El servidor expone una herramienta local de suma sin autenticación sobre HTTP.

## Qué sigue

Continúe con [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->