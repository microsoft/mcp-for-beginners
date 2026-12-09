# Registrar herramientas de Python con esquemas

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor Python de bajo nivel que describe y valida los argumentos de una herramienta.
Un esquema describe los nombres y tipos de argumentos esperados.

## Lo que aprenderás

Registra una herramienta con un esquema y llámala desde un cliente MCP.

## Requisitos previos

Usa CPython **3.13.17** y **mcp==2.3.0**.

## Configuración y ejecución

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

En macOS o Linux, actívalo con `source .venv/bin/activate`.
El cliente inicia el servidor stdio de bajo nivel y llama a `add(5, 3)`.
La salida muestra la herramienta `add` y el contenido del resultado incluye `8.0`.

## Lo que aprenderás

`tools/schema.py` define el modelo de entrada con Pydantic, una biblioteca de validación
de datos para Python;
`tools/add.py` vincula el esquema con su controlador. El servidor anuncia el
`model_json_schema()` completo en lugar de reconstruir manualmente un esquema con pérdida de información.
Registra controladores del SDK `on_*` y devuelve errores de herramienta para entradas no válidas.

Ejecuta las [pruebas compartidas de Python](../../../tests/python/README.md) desde la
raíz del repositorio. Verifican el descubrimiento, las llamadas válidas y no válidas, la estabilidad
de la lista y la ejecución del cliente fuera de este directorio.

Patrón de referencia: [guía oficial del servidor de bajo nivel](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Solución de problemas

Si Python no puede importar `mcp` o `pydantic`, activa el entorno virtual y
vuelve a ejecutar `python -m pip install -r requirements.txt` desde este directorio.

## Comprueba lo que has aprendido

¿Por qué proporcionar un esquema de entrada completo? Indica a los clientes qué argumentos acepta
la herramienta y permite la validación.

## Resumen

El servidor valida los argumentos de la herramienta según un esquema y gestiona cada llamada.

## Próximos pasos

Vuelve a la [lección avanzada del servidor](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->