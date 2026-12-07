# Primer servidor MCP en Python

Esta lección se basa en la [especificación MCP del 28-07-2026](https://modelcontextprotocol.io/specification/2026-07-28).

Crea un servidor local que ofrece herramientas aritméticas y un recurso de saludo.
El servidor usa la entrada y salida estándar (stdio) para intercambiar mensajes
JSON-RPC estructurados con un cliente.

## Qué aprenderás

Inicia un servidor stdio y conecta un cliente a sus herramientas y recurso.

## Requisitos previos

Usa CPython **3.13.17** y el SDK oficial de Python **mcp==2.3.0**.

## Configuración y ejecución

Desde este directorio, crea y activa un entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

En macOS o Linux, actívalo con `source .venv/bin/activate` en su lugar.
El servidor espera mensajes JSON-RPC en stdin; es normal que la terminal esté inactiva.
Pulsa Ctrl+C para detenerlo. Para probar el cliente de ejemplo, abre una segunda terminal,
activa el mismo entorno virtual y ejecuta desde este directorio:

```sh
python ../../../02-client/client_example_python.py
```

El cliente inicia su propio servidor, lo descubre, llama a `add` y `subtract`,
y lee `greeting://World`. Su salida incluye los resultados `8` y `6`, y el
saludo `Hello, World!`. Resuelve la ruta del servidor independientemente de tu
directorio actual. Cuando termines, detén el primer servidor por separado.

## Lo que aprenderás

`MCPServer` deriva los esquemas de las herramientas a partir de sugerencias de tipo y registra una
plantilla de recurso dinámica. Un esquema describe las entradas esperadas de una herramienta; una plantilla
de recurso incluye una variable, como `{name}` en `greeting://{name}`. Una sugerencia de
tipo, como `a: int`, declara el tipo de valor de Python esperado. El SDK se encarga del descubrimiento,
de los metadatos de las solicitudes (información que acompaña a una solicitud) y de los errores.
No se necesita ningún adaptador personalizado para el flujo del protocolo ni un intercambio de inicialización.

Desde la raíz del repositorio, sigue las
[instrucciones compartidas para las pruebas de Python](../../../tests/python/README.md).
Estas prueban el servidor stdio real, ambas herramientas, la plantilla de recurso,
los argumentos no válidos, las listas deterministas, las sugerencias de caché y las versiones no compatibles.

Patrón de referencia: [primeros pasos del SDK oficial](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Solución de problemas

Si el cliente no puede importar `mcp`, activa el entorno donde instalaste
los requisitos. Si el servidor parece inactivo, es normal hasta que un cliente
envíe una solicitud por stdio.

## Comprueba lo que sabes

¿Necesita el cliente de ejemplo el servidor que iniciaste en la primera terminal?
No. Inicia su propio proceso de servidor.

## Resumen

El servidor ofrece herramientas aritméticas y un recurso de saludo mediante stdio.

## Qué sigue

Continúa con [tu primer cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->