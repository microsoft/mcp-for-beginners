# Diseño de herramientas en Python

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Crea una mesa de pedidos con herramientas entre las que un modelo pueda elegir y que un cliente pueda
comprobar antes de confiar en ellas. Lee primero el [resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate`.
`requirements.txt` fija la versión 2.3.0 del SDK de MCP, además de las versiones de Pydantic y `jsonschema`
a las que se resuelve, para que los esquemas generados y los hashes en
`tool_pins.json` se mantengan estables.

## Ejecución

```powershell
python -W error demo.py
python pin_tools.py --check
```

La demostración se conecta a `server.py` y `untrusted_server.py` en el proceso e imprime
un informe JSON. Compáralo con la [salida esperada](../../README.md#run-the-lab).
La comprobación de versiones fijadas imprime `All 4 tool definitions match their pins.` y termina con
el código 0. Termina con el código 1 si cambia alguna definición de herramienta o el orden de las herramientas.

Para ejecutar la mesa de pedidos mediante stdio, por ejemplo con MCP Inspector, usa:

```powershell
python server.py
```

Si cambias intencionalmente el nombre, el título, la descripción, los esquemas o las anotaciones de una herramienta,
revisa la nueva definición y luego ejecuta `python pin_tools.py` para reescribir
`tool_pins.json`.

## Verificación

```powershell
python -W error -m unittest -v test_tool_design
```

Se esperan 37 pruebas aprobadas. La mayoría se conecta directamente a un servidor en el mismo proceso. Una
inicia `server.py` dos veces como subproceso de stdio para comprobar que la lista de herramientas es
la misma tras reiniciar. La prueba de red bloquea las búsquedas DNS, las conexiones de sockets que no sean de bucle invertido
y las solicitudes URL mientras comprueba los valores remotos de `$ref`.

Si tienes instalado `pytest`, ejecuta la misma suite:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->