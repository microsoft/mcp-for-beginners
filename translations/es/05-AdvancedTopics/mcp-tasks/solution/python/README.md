# Tareas en Python

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Habilita la extensión `io.modelcontextprotocol/tasks`, guarda un identificador de tarea,
reinicia y consulta el mismo identificador hasta obtener el resultado. Lee primero
el [resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate` en su lugar.
La única versión fijada es MCP SDK 2.3.0. SQLite viene incluido con Python.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `server.py` | El servidor de informes. `TasksExtension` implementa el contrato de protocolo Tasks y almacena las tareas en SQLite. |
| `client.py` | Los modelos de Tasks, `TaskClient`, `TasksClientExtension` y una demostración por stdio que se reinicia a mitad de una tarea. |
| `wire_trace.py` | Ejecuta el servidor por HTTP Streamable en memoria con dos clientes de demostración y registra el protocolo. |
| `fixtures/wire-trace-2026-07-28.json` | El registro del protocolo guardado en el repositorio. |
| `test_tasks.py` | 21 pruebas, una por cada comportamiento de la [lección](../../README.md#verify-the-behavior). |

## Ejecutar

```powershell
python -W error client.py
```

El cliente inicia `server.py` tres veces por stdio. Cada proceso del servidor
comparte un archivo SQLite, así que el tercer proceso puede reanudar una tarea que creó el segundo
. El cliente imprime un informe JSON. Compáralo con la
[salida esperada](../../README.md#run-the-lab).

El cliente elimina su directorio de estado (`.task-state`) al salir. Para conservar
`tasks.db` y `handle.json` para poder inspeccionarlos, ejecuta
`python -W error client.py --keep-state`.

## Comprobar el registro del protocolo

```powershell
python -W error wire_trace.py --check
```

Espera una línea que empiece con `Checked 8 exchanges` y termine con
`every request sent 2026-07-28.` La comprobación también confirma que cada
solicitud `tasks/*` incluía el ID de su tarea en el encabezado `Mcp-Name`.

El archivo de datos registra el nombre y la versión del cliente propios del SDK. Después de actualizar
el SDK, vuelve a generarlo con `python -W error wire_trace.py` y revisa el
diff antes de confirmarlo.

## Verificar

```powershell
python -W error -m unittest -v test_tasks
```

Espera 21 pruebas superadas. La mayoría se ejecutan con un servidor HTTP Streamable en memoria
y un reloj simulado, así que no hay esperas ni se escucha en ningún puerto. La
prueba de reinicio cierra un servidor y un cliente, y luego abre un servidor y un cliente nuevos
con el mismo archivo SQLite. La prueba del cliente documentado ejecuta `client.py` como
subproceso.

También puedes ejecutar las mismas pruebas con pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Espera `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->