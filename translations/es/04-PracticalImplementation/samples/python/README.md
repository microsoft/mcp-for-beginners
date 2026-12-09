# Servidor y cliente prácticos en Python

Esta lección está dirigida a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython `3.13.17`, el SDK oficial `mcp` `2.3.0`, y pytest `9.2.0`.
Esta es una de las opciones en la [lección de implementación práctica](../../README.md):
reserva 60–120 minutos para la lección, sin contar la configuración y las descargas. Debes
sentirte cómodo ejecutando Python y comprender las herramientas y los recursos.
Ejecutarás el cliente, trazarás una llamada a una herramienta y distinguirás un prompt de
una respuesta del modelo.
Un SDK es una biblioteca para construir una aplicación MCP. Una plantilla de recurso
describe una familia de direcciones de recurso, como `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) expone estas características:

| Tipo | Nombre o URI | Propósito |
| --- | --- | --- |
| Herramienta | `completion` | Devuelve una respuesta simulada de `demo-model` |
| Herramienta | `add` | Sumar dos enteros |
| Recurso | `models://` | Describe el modelo de demostración local |
| Plantilla de recurso | `greeting://{name}` | Devuelve un saludo personalizado |
| Prompt | `review_code` | Construir un prompt de revisión de código |

No se contacta a ningún proveedor de modelos. Los parámetros de temperatura y de tokens son
entradas ilustrativas, no evidencia de generación o uso real del modelo.
Los tokens son fragmentos de texto usados por un modelo; la temperatura normalmente influye en
qué tan variadas son las respuestas del modelo. Ninguna de estas configuraciones cambia esta simulación.

## Instalar y ejecutar

Desde este directorio, usando el intérprete de Python objetivo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) inicia y cierra su propio subproceso de servidor usando el
mismo intérprete de Python. No inicies otro servidor en una terminal separada.
Imprime JSON que contiene la versión descubierta, nombres de herramientas, suma `12`,
completado simulado, descripción del modelo, saludo y prompt de revisión.
Por ejemplo, encuentra `"sum": "12"` y `"greeting": "Hello, MCP Explorer!"`.

Si la activación está bloqueada, ejecuta
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
luego `.\.venv\Scripts\python.exe client.py` sin activar. Usa ese
mismo intérprete para las pruebas a continuación. Si una importación falla, verifica que la
instalación haya tenido éxito para el intérprete que ejecuta el cliente.

**Limitación en Windows:** El descubrimiento agotó el tiempo de espera durante las pruebas con Python
`3.13.14` y `mcp` `2.3.0`. La configuración anterior desactiva el almacenamiento en búfer del cliente, pero el
SDK no reenvía `PYTHONUNBUFFERED` al subproceso del servidor. Para quitar el almacenamiento en búfer
de ese proceso, configura explícitamente `env={"PYTHONUNBUFFERED": "1"}` en
`StdioServerParameters` o añade `-u` antes del script del servidor en sus
argumentos. Ninguno de los cambios es una solución verificada para los tiempos de espera de paginación.

Para permitir que otro cliente stdio inicie el servidor, configura `python server.py`.
Iniciar ese comando directamente espera mensajes MCP a través de la
entrada/salida estándar (stdio). Los registros del servidor van a error estándar (stderr), nunca
a la salida estándar (stdout), que transporta mensajes del protocolo. No hay
un receptor remoto ni OAuth en este ejemplo. OAuth es un marco para otorgar acceso a
servicios.

## Comprender el descubrimiento del protocolo actual

El descubrimiento permite a un cliente saber qué admite el servidor. El cliente selecciona
`mode="2026-07-28"` para que no pueda usar silenciosamente una versión anterior
de versión. En el SDK `2.3.0`, seleccionar una versión también rellena previamente un resultado de descubrimiento local.
resultado. Llamar a `session.discover()` solo puede devolver ese resultado guardado
sin preguntar al servidor. Para comprobar el servidor real, el cliente envía
`session.send_discover`, valida la respuesta, verifica la versión ofrecida,
y luego usa esa respuesta.

Las solicitudes subsiguientes llevan su versión de protocolo y metadatos del cliente,
información que identifica al cliente. No hay `initialize` /
`notifications/initialized` intercambio en este flujo moderno.

## Ejecutar las pruebas

```powershell
python -m pytest -q tests
```

Las cinco comprobaciones inician servidores SDK reales, ponen a prueba cada función, rechazan
modelos no compatibles y argumentos malformados, ejecutan ambos clientes documentados,
y verifican los metadatos de resultados stdio sin procesar y los errores de versión no compatible.
El conjunto también cubre el
[servidor y cliente de paginación](../../pagination/README.md), incluyendo todas
páginas, cursores obsoletos e inválidos, y recursos faltantes.

## Inspeccionar el servidor

Sigue la [configuración del Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mantén el entorno virtual activo para que Inspector inicie el mismo intérprete
y el SDK instalado.

## Comprobar y continuar

Busca `add` en [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) y su llamada en [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
¿Por qué `review_code` no es en sí una revisión de código? Devuelve un prompt; no
llama a un modelo.

El cliente descubre el servidor y usa sus herramientas, recursos y prompt.
La respuesta de completado es simulada, no generada por un modelo. Vuelve a
el [ejercicio de la lección](../../README.md#exercise) o prueba
[paginación](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->