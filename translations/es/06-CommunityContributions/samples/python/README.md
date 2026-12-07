# Ejemplo de contribución local con CSV

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo estimado:** 45–90 minutos, sin contar la configuración ni
las descargas de dependencias.

Este servidor creado para el currículo usa el SDK oficial de Python para mostrar
una contribución útil sin base de datos, modelo, clave de API ni servicio de red.
Usa `mcp==2.3.0` y CPython `3.13.17`. La versión mínima de Python del SDK
es 3.10; los demás entornos de ejecución no se han validado completamente para este ejemplo.

## Qué harás

Ejecuta un cliente que inicia un servidor local, descubre su herramienta y le pide que
resuma, filtre y convierta texto CSV (valores separados por comas). Después cambia
el filtro del cliente y predice el resultado. Necesitarás conocimientos básicos de Python, JSON,
terminal y llamadas a herramientas MCP de la
[lección de la comunidad](../../README.md).

Necesitarás una copia local de este repositorio, CPython `3.13.17`, una terminal
y acceso a la red para instalar los paquetes fijados. No se necesita ninguna cuenta ni clave de API.
Usa datos sintéticos: no pongas datos CSV personales o confidenciales en
el código de ejemplo, incidencias públicas ni registros.

## Configuración y ejecución

Desde la raíz del repositorio, entra en el directorio del ejemplo y crea un entorno
Python aislado. La instalación de paquetes requiere acceso a la red; la ejecución del
ejemplo no.

En Windows PowerShell, con la versión seleccionada de CPython en `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

En macOS o Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Comprueba la salida de la versión antes de continuar. Las pruebas y el cliente se han ejecutado en
Linux con CPython `3.13.17`. Los pasos exactos para crear un entorno virtual nuevo y
CPython `3.13.17` en macOS y Windows están **SIN VERIFICAR**, porque no se han
ejecutado. En Windows con CPython `3.13.14`, se produjeron tiempos de espera
intermitentes durante el descubrimiento y el cierre; esto no necesariamente indica un error de configuración.
Para usar solo el entorno de ejecución, instala `requirements.txt`; el comando de pruebas
necesita `requirements-test.txt`.

El cliente inicia `csv_server.py` con el mismo intérprete, envía un
`server/discover` real, comprueba y adopta su resultado, enumera la herramienta y llama a las
tres operaciones. Fija la revisión moderna; no recurre a un protocolo de enlace
de inicialización heredado. Los errores se propagan en lugar de imprimirse
como resultados exitosos. El servidor escribe mensajes del protocolo solo en stdout;
los diagnósticos del SDK van a stderr.

La salida JSON incluye `protocol: "2026-07-28"`, una herramienta llamada
`csv_processor`, un resumen con `rowCount: 2`, un filtro que devuelve a Grace en
Nueva York y dos registros convertidos. `supported_versions` es la lista anunciada por el
servidor real, no una expectativa codificada de forma fija de que solo admita
una revisión.

## Prueba un filtro diferente

1. Abre `client.py` en un editor de texto. Busca `filter_value="York"` y cambia
   `York` por `London`. Guarda el archivo.
2. Desde el directorio del ejemplo, vuelve a ejecutar el cliente con el mismo intérprete:
   `.\.venv\Scripts\python.exe client.py` en PowerShell, o
   `.venv/bin/python client.py` en macOS/Linux.
3. En `results.filter`, espera que `filteredRowCount` sea `1` y que `data`
   contenga a Ada en Londres en lugar de a Grace en Nueva York. El resumen y
   la conversión seguirán incluyendo ambos registros.
4. Cambia `London` de nuevo a `York` y guarda. Vuelve a ejecutar el cliente y las pruebas para
   restaurar y verificar el ejemplo original.

¿Por qué coincidió el filtro con Londres? Comprueba si el valor del filtro aparece
como subcadena literal que distingue mayúsculas de minúsculas en el campo `city`.

## Solución de problemas

- **La versión de Python es distinta o no se encuentra el comando:** instala CPython
  `3.13.17` y asegúrate de que el intérprete con versión explícita esté en la ruta de la terminal.
  Vuelve a crear el entorno virtual con ese intérprete.
- **Falla la instalación de paquetes:** comprueba el acceso a la red y vuelve a ejecutar el comando de
  instalación desde este directorio. Los requisitos de las pruebas también instalan el SDK.
- **`No module named mcp` o `pytest`:** usa el Python del entorno virtual
  que se muestra arriba e instala `requirements-test.txt` en ese entorno.
- **Se agota el tiempo de espera de `server/discover`:** confirma que el entorno virtual use la versión de Python
  y las dependencias documentadas; después, vuelve a intentarlo. El cliente espera
  diez segundos por una respuesta; el inicio lento del servidor puede superar ese límite.
- **Un error sobre los encabezados CSV o el número de campos de una fila:** proporciona encabezados únicos y no vacíos
  y el mismo número de campos en cada fila. Consulta los límites a continuación.
- **El cliente o las pruebas fallan después del experimento con el filtro:** restaura `York` en
  `client.py`; la prueba del cliente documentado espera el ejemplo original.

## Contrato de la herramienta

Todas las llamadas requieren `csv_data` (texto CSV) y `operation`.

| Operación | Argumentos adicionales | Resultado estructurado |
| --- | --- | --- |
| `summary` | Ninguno | Columnas, recuentos, primeras cinco filas de muestra |
| `filter` | `filter_column`, `filter_value` | Recuentos y registros coincidentes |
| `convert` | Ninguno | `columns`, `rowCount`, todas las filas en `data` |

Los campos del resumen son `columns`, `columnCount`, `rowCount` y `sampleRows`.
Los campos del filtro son `originalRowCount`, `filteredRowCount` y `data`.

El filtrado es una coincidencia de **subcadena literal** que distingue mayúsculas de minúsculas, no una expresión
regular. Un valor de filtro vacío coincide con todas las filas. Los argumentos de filtro en
otra operación generan errores. La conversión conserva los valores como cadenas,
incluidos identificadores como `"001"`. Un CSV que solo contiene encabezados es válido y no devuelve
filas de datos.

El servidor acepta como máximo 16 384 bytes UTF-8, 100 filas de datos y 32 columnas.
Los encabezados deben ser únicos y no estar vacíos, y todos los registros deben tener el mismo ancho
que los encabezados. Se admiten comas y saltos de línea entrecomillados. Se rechazan los registros vacíos sin campos
por no coincidir el ancho. Las entradas faltantes, las operaciones no admitidas,
el CSV mal formado y los límites excedidos generan resultados de error visibles de la herramienta.

El servidor no acepta URL, no abre archivos, no evalúa fórmulas ni infiere
tipos de datos numéricos. La conversión devuelve registros compatibles con JSON; no
exporta una hoja de cálculo. Estos son límites de nivel de aplicación, no límites de tamaño de mensajes
ni de frecuencia del nivel de transporte. Aun así, un host debe limitar los mensajes entrantes,
la concurrencia y los recursos totales del proceso. Este ejercicio local no
muestra el despliegue HTTP remoto, la autenticación, la publicación en registros
ni la integración con la interfaz de usuario del host.

## Pruebas

`python -m pytest -q` ejercita el SDK oficial instalado con E/S estándar de subprocesos
reales, no con un transporte simulado. Cubre el descubrimiento, el esquema de entrada generado,
las tres operaciones, el filtrado literal, los campos entrecomillados, la conservación de
valores de cadena, los resultados vacíos, las entradas mal formadas, los límites exactos y sus
infracciones, y el cliente documentado. Una prueba de comunicación directa verifica los metadatos
modernos, los sobres de resultados completos y el rechazo de versiones no admitidas
sin enviar `initialize`.

No hay ningún paso de compilación/construcción para estos archivos fuente de Python. La instalación,
las importaciones, las pruebas y una ejecución integral del cliente son las comprobaciones ejecutables
pertinentes; esto no es una compilación de una distribución empaquetada.

## Referencias

El comportamiento de CSV es código del currículo, no una biblioteca estándar integrada de MCP.
Para explorar las API del SDK utilizadas aquí, consulta:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, esquemas derivados de tipos y nombre oficial del paquete.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  registro de herramientas y servicio stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` para errores visibles de la aplicación.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  modo de cliente fijado y resultados tipados de descubrimiento, enumeración y llamadas.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` y `adopt`.

Referencia del protocolo:
[Versionado y compatibilidad de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Conclusiones clave

El cliente descubre una herramienta local y la invoca con texto CSV. El servidor
devuelve resultados estructurados, conserva las cadenas y rechaza las entradas no válidas.

## Qué sigue

Vuelve a la [lección de la comunidad](../../README.md) o continúa con
[Lecciones de la adopción temprana](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->