# Ejecutar este ejemplo

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ejemplo usa el SDK oficial de Rust `rmcp` 3.12.1.

Ejecuta un cliente que conecta un modelo a un servidor de calculadora local.

## Qué aprenderás

Permite que un modelo seleccione una herramienta y devuelva el resultado de la herramienta para una respuesta final.

## Requisitos previos

Usa Rust 1.100.1 (edición 2024); consulta la [guía oficial de instalación](https://www.rust-lang.org/tools/install).
Usa un clon completo del repositorio que incluya el servidor Rust hermano y una implementación
de modelo de Microsoft Foundry. Ejecuta los comandos desde este directorio. Las solicitudes al proveedor
pueden generar cargos.
El mensaje fijo de aritmética y las definiciones de herramientas se envían al proveedor, al igual
que el resultado de la herramienta cuando el modelo selecciona una. Usa ejemplos que no sean confidenciales
si cambias el mensaje.

El cliente llama a un modelo implementado de Microsoft Foundry a través del punto de conexión
Azure OpenAI v1.

> [!NOTE]
> El valor que se pasa como `model` es el nombre de implementación de Foundry, no necesariamente
> el nombre del modelo subyacente.

## -0- Configurar Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Compilar el ejemplo

```bash
cargo build --locked
```

## -2- Ejecutar el ejemplo

```bash
cargo run --locked
```

El cliente inicia el servidor MCP de calculadora desde `01-first-server/solution/rust`
directamente (con `cargo run`), obtiene su lista de herramientas y pide al modelo implementado que
sume dos números. Si el modelo selecciona `add`, el cliente muestra el nombre y los argumentos propuestos
para su aprobación. Introduce `y` para ejecutarla;
cualquier otra respuesta, o ejecutar sin un terminal interactivo, deniega la
llamada. Aprobar no garantiza que una herramienta sea segura. Si se aprueba, el cliente
envía el resultado de vuelta al modelo e imprime la respuesta final. La redacción y el comportamiento del modelo
pueden variar. El resultado puede ser similar a:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

La conexión MCP usa `server/discover` sin un protocolo de enlace de inicialización.
El SDK adjunta la versión y las capacidades del cliente a cada solicitud.

## -3- Probar sin credenciales de la nube

```bash
cargo test --locked
```

La prueba usa una simulación local del punto de conexión del modelo y el servidor MCP real de Rust.
Comprueba que se deniegue una herramienta seleccionada por el modelo cuando la entrada no es interactiva.
También se prueba el asistente de aprobación con respuestas de aprobación, rechazo y vacías.
No llama a Azure ni requiere una clave. Una ejecución real de Foundry
requiere tu propia implementación y tus credenciales.

## Lo que aprendiste

Convierte los esquemas de herramientas MCP en definiciones de funciones del modelo y devuelve los resultados de las herramientas al modelo.

## Solución de problemas

Si el servidor no puede iniciarse, comprueba que el clon completo incluya el servidor Rust
hermano. Si hay errores del proveedor, comprueba el punto de conexión, la implementación y la clave en el
mismo terminal, sin compartir la clave.

## Comprueba lo que sabes

¿`cargo test` se conecta al modelo en la nube? No. Usa una simulación local del modelo.

## Resumen

El cliente ejecuta la herramienta seleccionada por el modelo y devuelve el resultado al modelo.

## Qué sigue

Continúa con [usar un servidor en VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->