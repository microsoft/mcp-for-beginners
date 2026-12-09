# Ejemplo de calculadora en Rust

Esta lección está dirigida a la [especificación MCP del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ejemplo opcional acompaña a [tu primer servidor](../../01-first-server/README.md)
y utiliza el SDK oficial de Rust `rmcp` 3.12.1.

Usa Rust 1.100.1 (edición 2024).

## Lo que aprenderás

Ejecuta una calculadora local e identifica cómo informa de una división no válida.

## Requisitos previos

Repasa la lección sobre el primer servidor anterior y usa Rust 1.100.1. Inspector también
requiere Node.js.

Aquí está la parte de la calculadora de [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Instalación

Desde `03-GettingStarted/samples/rust`, ejecuta:

```bash
cargo build --locked
```

## Ejecución

```bash
cargo run --locked
```

El servidor espera un cliente en stdin y reserva stdout para los mensajes del protocolo.
Stdio es la conexión de entrada y salida estándar que utiliza el cliente.
Los clientes incluyen la versión del protocolo y las capacidades del cliente en cada solicitud,
por lo que no se necesita un protocolo de enlace de inicialización. Un cliente puede llamar primero a `server/discover`
para averiguar qué admite el servidor, o enviar primero una solicitud normal, como
`tools/list`; ambas opciones son válidas.

## Pruebas

```bash
cargo test --locked
```

Las pruebas cubren operaciones aritméticas, la división por cero y un cliente del SDK oficial que
descubre el servidor, enumera las herramientas en orden determinista y llama a todas ellas.
La división por cero es un error de herramienta (`isError: true`), no un resultado de texto satisfactorio.

Prepara la CLI de Inspector 2.17.0 compilada desde el código fuente siguiendo las
[instrucciones del primer servidor](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2170).
Para inspeccionar una llamada a herramienta, ejecútala en el modo de protocolo moderno:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

En PowerShell, usa `$env:INSPECTOR_CLI` en lugar de `"$INSPECTOR_CLI"` y
reemplaza el `\` final por un acento grave.
El resultado de la suma debería contener `5`.

## Lo que aprendiste

Expón varias herramientas tipadas mediante stdio e informa explícitamente de los errores de cálculo.

## Comprueba lo que sabes

¿Qué ocurre cuando el divisor es cero? La herramienta devuelve un resultado de error.

## Solución de problemas

Si el servidor no se compila, comprueba que Rust y Cargo estén instalados y que
hayas ejecutado el comando de compilación en este directorio.

## Resumen

El servidor local expone herramientas aritméticas y rechaza la división por cero.

## Qué sigue

Continúa con [tu primer cliente](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->