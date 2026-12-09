# Cliente Rust de HTTP transmisible

Esta lección está dirigida a [la especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un cliente Rust contra un servidor de calculadora local independiente.

## Lo que aprenderás

Descubre y llama a una herramienta MCP mediante HTTP transmisible.

## Requisitos previos

Usa el SDK oficial de Rust `rmcp` 3.12.1 y un clon completo del repositorio que contenga
el servidor hermano.
Usa Rust 1.100.1 (edición 2024).
Revisa la [lección sobre HTTP transmisible](../../../README.md).

## -1- Ejecutar el servidor HTTP transmisible

Desde este directorio del cliente, abre una terminal y ejecuta:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Mantén abierta la terminal del servidor. Abre otra terminal en este directorio del cliente
para los siguientes pasos.

## -2- Instalar las dependencias y compilar el proyecto

```bash
cargo build --locked
```

## -3- Ejecutar el ejemplo

```bash
cargo run --locked
```

El cliente enumera la herramienta `add` e informa `Result: 5`. Otros detalles del descubrimiento
dependen del servidor.

El endpoint predeterminado es `http://127.0.0.1:8000/mcp`. Para elegir otro servidor local,
pasa su URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

El cliente selecciona explícitamente el modo de descubrimiento. El SDK envía la versión del protocolo
y las capacidades del cliente en `_meta` de cada solicitud, además de los encabezados estándar
`Mcp-Method` y `Mcp-Name`. No se usa ningún intercambio de inicialización ni ID de sesión.


## -4- Probar el ejemplo

```bash
cargo test --locked
```

La prueba ejecuta este cliente contra un dispositivo de prueba de loopback y verifica los metadatos y encabezados
reales de la solicitud, el descubrimiento, la enumeración y la suma.

## Lo que aprendiste

Descubre y llama a herramientas mediante HTTP transmisible sin estado.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor hermano se esté ejecutando en la
URL proporcionada al cliente y que otro proceso no esté ocupando el puerto.

## Comprueba lo que aprendiste

¿El cliente HTTP inicia el servidor? No. Inicia el servidor en una terminal independiente
antes de ejecutar el cliente.

## Resumen

El cliente descubre y llama a un servidor de calculadora mediante HTTP.

## Qué sigue

Continúa con [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->