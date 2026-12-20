# Primer servidor en Rust

Esta lección está dirigida a [la especificación MCP del 28-07-2026](https://modelcontextprotocol.io/specification/2026-07-28).

Este ejemplo usa el SDK oficial de Rust `rmcp` 3.12.1.

Ejecuta un servidor local de Rust que expone una herramienta de suma.

## Lo que aprenderás

Inicia el servidor mediante stdio e inspecciona su herramienta.

## Requisitos previos

Usa Rust 1.100.1 (edición 2024); consulta [rustup](https://rustup.rs/). Los
comandos de Inspector también requieren [Node.js](https://nodejs.org/).
Ejecuta los comandos siguientes desde este directorio.
Consulta la [lección del primer servidor](../../README.md).

## -1- Instala las dependencias y compila el proyecto

```bash
cargo build --locked
```

## -2- Ejecuta el ejemplo

```bash
cargo run --locked
```

El servidor usa el transporte stdio y espera a un cliente en stdin. Cargo puede
mostrar información de compilación. Pulsa `Ctrl+C` para detenerlo.

## -3- Prueba el ejemplo

Ejecuta las pruebas de aritmética, del cliente oficial del SDK y del protocolo sin procesar:

```bash
cargo test --locked
```

El cliente usa `server/discover` y luego envía la versión y las capacidades en cada
`_meta` de la solicitud. No se necesita un protocolo de enlace de inicialización. Las pruebas también verifican
`resultType`, las indicaciones de caché de la lista y el rechazo de una versión de protocolo no compatible.

### Preparar MCP Inspector 2.18.0

Los comandos siguientes usan la CLI compilada a partir del
[código fuente oficial de Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Si el paquete npm correspondiente no está disponible en tu registro, compílalo desde el código fuente.
En un directorio tools independiente, ejecuta:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

En PowerShell, usa la [guía de compilación desde el código fuente](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
y luego establece `$env:INSPECTOR_CLI = $inspector`. Usa `$env:INSPECTOR_CLI` en lugar
de `"$INSPECTOR_CLI"` más abajo y reemplaza cada `\` por una comilla invertida.
Vuelve al directorio de ejemplo de Rust antes de ejecutar los comandos de Inspector.
instalación, reenvía
Inspector filtra el entorno del servidor. Para una instalación de Rust limitada a la sesión, `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, y
`CARGO_TARGET_DIR` explícitamente con opciones `-e KEY=VALUE` repetidas antes de `--`.

Inspector inicia su propia copia del servidor, así que no es necesario mantener en ejecución
la del paso 2.

Para listar las herramientas, ejecuta:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Deberías ver la herramienta `add` con sus parámetros numéricos `a` y `b`.

Para invocar la herramienta, ejecuta:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

El contenido de la herramienta devuelto debería incluir `3` e indicar que no hubo ningún error de la herramienta.

Inspector muestra el contenido de la herramienta, no el sobre completo del mensaje en el cable. Las pruebas del
protocolo sin procesar verifican `resultType: "complete"` por separado. La opción
`--protocol-era modern` selecciona el protocolo basado en descubrimiento.

## Lo que aprendiste

Expón una herramienta de calculadora tipada mediante stdio y descúbrela con una
solicitud MCP autocontenida.

## Solución de problemas

Si Inspector no puede iniciar el servidor, comprueba que Rust y Cargo estén instalados
y que `cargo build --locked` se ejecute correctamente en este directorio.

## Comprueba lo que entendiste

¿Necesita Inspector que el servidor del paso 2 siga en ejecución? No. Los comandos de
Inspector mostrados inician su propio servidor.

## Resumen

Inspector inicia el servidor y llama a su herramienta de suma mediante stdio.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->