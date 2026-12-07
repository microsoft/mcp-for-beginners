# Ejecutar los escenarios ilustrativos

Esta aplicación local pone a prueba la recuperación de referencias de atención al cliente,
la recuperación de casos de capacitación en salud y la aritmética financiera mediante el
SDK oficial de MCP para Python. Todos los datos de ejemplo son inventados. No llama a un modelo,
envía un ticket, accede a un registro electrónico de salud (EHR), toma una decisión financiera
ni utiliza un servicio externo.

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este es el ejercicio local de [Lecciones de la adopción temprana](../../README.md).
Dedica entre 10 y 15 minutos a ejecutarlo y examinarlo, sin contar la instalación de Python ni
la descarga de dependencias.

La lección principal explica stdio, JSON-RPC, los esquemas y otros términos de MCP.
En Python, un decorador registra una función en el servidor, y un modelo de Pydantic
describe y valida datos estructurados.

## Objetivos de aprendizaje

- Ejecutar el cliente e identificar los resultados de sus tres herramientas sintéticas.
- Explicar por qué el prompt recuperado no impone por sí mismo la revisión humana.

## Requisitos

- Python 3.10 o posterior; la versión de referencia del ejemplo es CPython `3.13.17`.
- `mcp==2.3.0`, fijado en `requirements.txt`.
- `pytest==9.2.0` para las pruebas, fijado en `requirements-test.txt`.

Las versiones del SDK y del protocolo son independientes.

## Instalación y ejecución

Abre una terminal en la raíz del repositorio y luego ve al directorio de ejemplo:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

En PowerShell en Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

En macOS o Linux, cambia a `07-LessonsfromEarlyAdoption/samples/python`,
usa `python3` para crear el entorno, ejecuta `export PYTHONUNBUFFERED=1` y
reemplaza `.\.venv\Scripts\python.exe` por `./.venv/bin/python`.
No se necesitan credenciales. El cliente inicia y cierra un subproceso stdio;
no deja un servicio de red a la escucha.

Si la ejecución se completa correctamente, el cliente emite JSON con estos valores, entre
otros campos:

| Campo | Valor esperado |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

El comando de prueba debería terminar con un número distinto de cero de pruebas superadas y sin
fallos. El cliente llama a las tres herramientas, lee el recurso y recupera
el prompt de revisión en una sola ejecución; no invoca ningún modelo.

Ejecuta `server.py` directamente solo cuando conectes un cliente MCP stdio. Espera
JSON-RPC por stdin; no es una aplicación de terminal interactiva. Nunca imprimas
diagnósticos en stdout, porque ese flujo transporta mensajes del protocolo.

## Solución de problemas

- **No se encuentra Python:** Instala Python y vuelve a abrir la terminal; usa
  `python --version` (o `python3 --version` en macOS/Linux) para comprobarlo.
- **No se puede instalar una dependencia:** Comprueba el acceso a la red y la
  disponibilidad del paquete; luego vuelve a ejecutar el comando de instalación en el directorio de ejemplo. Los
  archivos de requisitos fijan las dependencias directas, pero no todos los paquetes transitivos.
- **No se encuentra un módulo:** Ejecuta los comandos de instalación y del cliente con el
  Python del entorno virtual, no con el intérprete del sistema.
- **El servidor parece estar esperando:** Detén un `server.py` iniciado directamente con
  Ctrl+C y ejecuta `client.py` en su lugar. El servidor espera mensajes del protocolo en
  stdin, no comandos escritos.
- **Se agota el tiempo de espera de `server/discover`:** Confirma que `PYTHONUNBUFFERED=1` esté configurado en la
  terminal y vuelve a intentar con el cliente. Se desconoce si esto sirve: el SDK no
  pasa esa variable al subproceso del servidor, y se han producido tiempos de espera incluso
  cuando está configurada. Si el problema persiste, registra el error completo, la versión de Python
  y las versiones de los paquetes instalados. Las dependencias transitivas sin fijar pueden variar
  entre instalaciones.
- **Falla una prueba o la salida es diferente:** Comprueba las versiones de Python y del SDK
  instalado y lee el error informado.

## Leer la implementación

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) registra herramientas, un recurso y un prompt con
decoradores de `MCPServer`. Los modelos de Pydantic generan esquemas de salida estructurada para las herramientas.
Los tipos de `Literal` de Python restringen las entradas de soporte y salud a valores específicos;
los esquemas de cadenas decimales limitan las entradas financieras. El servidor devuelve
errores explícitos de herramienta para entradas no válidas. Las anotaciones de herramientas describen el comportamiento,
pero no otorgan ni hacen cumplir permisos.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) usa el propio `sys.executable` del entorno para el
subproceso. En este SDK, solo el modo de cliente fijado proporciona detección sintética,
por lo que envía explícitamente `server/discover`, valida las versiones devueltas
y adopta el resultado real. No se acepta la detección en caché como evidencia.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) cubre ambos temas de soporte,
el caso de salud, todas las primitivas anunciadas, los límites exactos de pérdida y redondeo,
argumentos no válidos, `-32602` de recursos faltantes, el cliente documentado,
los metadatos sin procesar de resultados modernos y `-32022` de versiones no compatibles.

## Procedencia y limitaciones

El registro sigue el código fuente oficial en
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Ejemplo de herramienta y recurso](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Ejemplo de prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementación del cliente](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementación de detección y adopción](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Los datos de dominio y la aritmética son ejemplos didácticos originales, no copias de
implementaciones de clientes ni de modelos clínicos/financieros. Solo se probó stdio local.
No se probaron HTTP, autenticación, implementación, enrutamiento de modelos, cumplimiento normativo,
servidores externos ni ejecución en sistemas que no sean Windows. La compatibilidad heredada del SDK
no está deshabilitada ni cubierta por estas pruebas.

## Resumen y próximos pasos

Vuelve a los [tres escenarios](../../README.md#three-illustrative-scenarios)
y compara sus descripciones con la salida. El ejemplo recupera datos sintéticos
y un prompt de revisión; no impone la aprobación ni llama a un modelo. Luego
prueba la comprobación de conocimientos de la lección principal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->