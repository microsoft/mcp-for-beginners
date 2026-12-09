# Cliente de calculadora en Rust

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ejemplo usa el SDK oficial de Rust `rmcp` 3.12.1.

Ejecuta un cliente que inicia un servidor local de calculadora en Rust.

## Lo que aprenderás

Descubre el servidor y llama a su herramienta de suma mediante stdio.

## Requisitos previos

Usa Rust 1.100.1 (edición 2024). Este cliente inicia el
[primer servidor en Rust](../../../01-first-server/solution/rust/README.md) con
`cargo run --quiet --locked`; no se necesita instalar .NET.
Usa un clon completo del repositorio y ejecuta los comandos desde este directorio.
Revisa la [primera lección de cliente](../../README.md).

## -1- Instalar las dependencias y compilar el proyecto

```bash
cargo build --locked
```

## -2- Ejecutar el ejemplo

```bash
cargo run --locked
```

No necesitas iniciar el servidor por tu cuenta. El cliente enumera la herramienta `add`
y muestra `Result: 5`; los registros del servidor también aparecen en stderr. Otros detalles
de descubrimiento dependen del servidor.

El cliente selecciona explícitamente el modo de descubrimiento en lugar del modo de
inicialización heredado del SDK. Cada solicitud incluye su versión y las capacidades del cliente;
el servidor rechaza las versiones no compatibles.

## -3- Probar el ejemplo

```bash
cargo test --locked
```

La prueba de humo inicia este cliente, que descubre el servidor real en Rust, enumera
sus herramientas y llama a `add`.

## Lo que aprendiste

Iniciar un servidor como proceso hijo y usar el descubrimiento, la enumeración de herramientas y las llamadas a herramientas
mediante stdio.

## Solución de problemas

Si el cliente no puede iniciar el servidor, comprueba que Rust y Cargo estén disponibles
y que la solución del primer servidor enlazada exista en tu clon del repositorio.

## Comprueba lo que entendiste

¿Inicias el servidor por separado? No. El cliente lo inicia como un proceso
hijo.

## Resumen

El cliente inicia un servidor en Rust y llama a su herramienta de suma.

## Qué sigue

Continúa con la [lección del cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->