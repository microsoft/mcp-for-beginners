# Comprobaciones del protocolo JavaScript y TypeScript

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Lo que aprenderás

Usa esta referencia opcional de nivel intermedio junto con
[Pruebas y depuración](../../08-testing/README.md).
Forma parte de la duración estimada de 45–90 minutos de esa lección, sin contar la configuración.
Ejecutarás las pruebas de ejemplo y luego comprobarás si los servidores responden correctamente
a un cliente MCP real.

## Requisitos previos

Completa [Primer servidor TypeScript](../../01-first-server/solution/typescript/README.md).
Para repasar las herramientas, los recursos y las indicaciones, consulta
[Conceptos básicos](../../../01-CoreConcepts/README.md).
Usa Node.js 26.14.0 LTS y npm. Los comandos de abajo usan Bash (Git Bash en
Windows) desde la raíz del repositorio. Lee [Módulo 02](../../../02-Security/README.md)
antes de trabajar con los ejemplos de autenticación. Las pruebas no necesitan credenciales reales.

## Cómo funcionan las comprobaciones

Cada ejemplo tiene sus propias dependencias. El ejecutor compartido importa SDK 2.4.0
del ejemplo del primer servidor, en lugar de instalar otra copia. El adaptador de Node
es 2.1.2; los ejemplos que usan la extensión MCP Apps fijan la versión 2.0.4.

## Paso 1: Instala y compila

Instala los paquetes exactos de cada archivo de bloqueo antes de compilar. El
iniciador principal de [MCP Apps](../../15-mcp-apps/README.md) también compila `my-app`, así que ambos
necesitan primero sus paquetes. Ejecuta este bloque en Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Paso 2: Prueba los ejemplos individuales

Ejecuta las pruebas propias de los ejemplos desde la raíz del repositorio:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Paso 3: Prueba los servidores juntos

Ejecuta una vez el conjunto de pruebas compartido del protocolo desde la raíz del repositorio:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Busca cero fallos en el resumen final de pruebas de Node. Si el ejecutor informa
que falta un paquete SDK o `build/index.js`, comprueba qué ejemplo menciona el error.
Completa ambos ciclos del paso 1 antes de volver a ejecutar el paso 3.

El ejecutor inicia nueve servidores que usan entrada y salida estándar (stdio),
tres destinos HTTP y un host de prueba para MCP Apps. Sus clientes usan la
revisión `2026-07-28` sin recurrir a una versión anterior. Detectan
funciones, enumeran e invocan herramientas y leen recursos, plantillas e indicaciones
cuando están disponibles. Otras comprobaciones inspeccionan directamente los mensajes: por ejemplo,
una versión no compatible devuelve `-32022` y un recurso inexistente devuelve `-32602`.

El mismo conjunto transpila y ejecuta el archivo independiente real
`02-client/client_example_typescript.ts`, además de ejecutar el cliente básico compilado.


Las comprobaciones HTTP abarcan los encabezados de enrutamiento, las comprobaciones locales de Host y Origin,
los fallos de autenticación y las comprobaciones de tokens de
[Autenticación simple](../../11-simple-auth/README.md):
ámbito, usuario, emisor, audiencia y vencimiento. También comprueban la
ausencia de encabezados de sesión del protocolo y verifican que no haya un flujo GET
independiente.
El ejercicio de JWT usa nombres de archivo proporcionados explícitamente, no el estado de conexión.
El laboratorio independiente de JWT es un ejercicio de firma de tokens, no un servidor MCP.

Las pruebas del cliente de modelos simulan el proveedor mientras ejecutan el servidor MCP
real. No se necesitan credenciales en la nube, implementaciones ni servicios facturables.
La representación en el navegador, las llamadas en vivo al proveedor, las integraciones con editores externos y
la implementación en contenedores o en la nube requieren una verificación aparte.

## Inspector

Usa Inspector 2.17.0 con `--protocol-era modern`. Si un registro devuelve 404
para esta versión, compila la
[versión oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)
en lugar de sustituirla por un paquete anterior. Las pruebas del SDK no son ejecuciones de Inspector.

Inspector simplifica la salida que muestra. Las pruebas compartidas también comprueban
los campos de los mensajes originales del protocolo.

## Comprueba lo que has entendido

¿Una prueba aprobada del cliente de modelos significa que tu proveedor en vivo está configurado?
No. La respuesta del modelo es simulada; el cliente sigue llamando a un servidor MCP
local real.

## Resumen y siguiente paso

Las pruebas específicas comprueban los ejemplos individuales. El conjunto compartido comprueba los
mensajes que intercambian clientes y servidores. Vuelve a
[Pruebas y depuración](../../08-testing/README.md) para planificar tu propia prueba.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->