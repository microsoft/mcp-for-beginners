# Conectar un modelo a herramientas MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conecta un modelo a una calculadora MCP local mediante un cliente de Python.

## Qué aprenderás

Deja que el modelo seleccione una herramienta y devuelva su resultado para una respuesta final.

## Requisitos previos

Usa CPython **3.13.17**, **mcp==2.3.0** y **openai==3.44.0**.
Necesitas un proveedor compatible con OpenAI y un modelo configurado.
Consulta el [ejemplo de cliente de Python](../../../02-client/solution/python/README.md)
para la detección y stdio (entrada y salida estándar).

## Configurar y ejecutar

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

En macOS o Linux, usa `source .venv/bin/activate` y
`[ -e .env ] || cp .env.example .env`. El paso de copia conserva cualquier archivo
`.env` existente.
Completa `OPENAI_BASE_URL`, `OPENAI_API_KEY` y `OPENAI_MODEL` en `.env`.
Usa un endpoint compatible con OpenAI, como el
`https://<resource>.openai.azure.com/openai/v1/` de tu recurso de Azure OpenAI, y el nombre de tu modelo implementado.
Nunca confirmes `.env` en el repositorio ni envíes la credencial del proveedor al servidor MCP.
Mantén el archivo privado; las solicitudes al proveedor pueden generar cargos.
El proveedor recibe el prompt, las descripciones de las herramientas y sus resultados. Usa
ejemplos no confidenciales y revisa las políticas de gestión de datos de tu proveedor.

```powershell
python client.py
```

Revisa el nombre y los argumentos propuestos para la herramienta y, a continuación, escribe `y` para aprobar la
llamada. Una denegación o una entrada no interactiva falla de forma segura sin llamar a la
herramienta. El cliente imprime la respuesta final del modelo en `Add 2 to 20`. El resultado
aritmético correcto es `22`, pero la redacción y el comportamiento del modelo pueden variar.

El cliente inicia `server.py` mediante stdio, detecta explícitamente el
servidor moderno, anuncia sus esquemas de herramientas al modelo, solicita confirmación antes de ejecutar la herramienta MCP seleccionada
y devuelve el resultado de la herramienta al proveedor para obtener una respuesta final.
Los nombres de herramientas desconocidos y los argumentos JSON mal formados producen errores explícitos.

## Solución de problemas

Si falta una variable `OPENAI_` obligatoria, comprueba que `.env` esté en este
directorio y contenga el endpoint, la clave de API y el nombre del modelo implementado. Si
el proveedor rechaza una solicitud, comprueba esos valores y la
disponibilidad de la implementación sin compartir tu clave.

## Qué aprendes y verificas

El modelo selecciona la herramienta; el cliente MCP la ejecuta. Un esquema de herramienta describe
sus parámetros de entrada. Mantener la llamada original a la herramienta del asistente y su
`tool_call_id` (el identificador que vincula un resultado con la llamada) en la conversación
con el proveedor permite que el modelo use el resultado en vez de adivinarlo.

Ejecuta las [pruebas compartidas de Python](../../../tests/python/README.md) desde la
raíz del repositorio. El simulacro sin conexión del proveedor solicita `add(2, 20)` mediante un
cliente SDK real y verifica que `22` se devuelva al proveedor.
La ejecución en la nube en vivo requiere credenciales del proveedor y un modelo implementado.

Patrón de referencia: [cliente oficial del SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Comprueba lo que sabes

¿Quién ejecuta la herramienta que selecciona el modelo? El cliente MCP llama al servidor MCP
y luego devuelve el resultado al modelo.

## Resumen

El cliente ejecuta la herramienta seleccionada por el modelo y devuelve su resultado al modelo.

## Qué sigue

Continúa con [usar un servidor en VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->