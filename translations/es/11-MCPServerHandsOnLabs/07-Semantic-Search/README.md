# Integración de búsqueda semántica

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
Los [adaptadores de proveedor y repositorio](../../../../11-MCPServerHandsOnLabs/solution/retail.py) y
[comando de ingesta](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) son el código fuente ejecutable para esta etapa.
Dedica entre 45 y 90 minutos, sin contar la configuración ni el aprovisionamiento en la nube. Completa
[el desarrollo de herramientas](../06-Tools/README.md). La ingesta y la búsqueda en vivo requieren
la base de datos del laboratorio 04 y la configuración opcional del proveedor del laboratorio 03;
las pruebas del adaptador no requieren ninguno de los dos servicios.

## Objetivos de aprendizaje

- Integrar incrustaciones de Azure OpenAI en Microsoft Foundry.
- Usar la similitud coseno de pgvector.
- Crear búsquedas de productos en lenguaje natural.
- Combinar señales de búsqueda de texto completo y de vectores.
- Medir y optimizar consultas vectoriales.
- Generar recomendaciones basadas en la similitud entre productos.

## Mantener la compatibilidad entre la ingesta y la recuperación

Una incrustación es una representación numérica, no un identificador de documento ni un
permiso. Compara vectores solo cuando se hayan generado con configuraciones compatibles de
modelo/implementación y dimensiones. Este ejemplo solicita 1536 dimensiones
y almacena `vector(1536)`. Selecciona una implementación que admita esa solicitud;
no infieras la compatibilidad a partir del nombre de implementación elegido por el usuario.

El adaptador de proveedor de la aplicación usa el punto de conexión del recurso junto con
`/openai/v1/embeddings`. El `model` de la solicitud es el nombre real de la implementación.
Obtiene un token de acceso de Entra independiente para el proveedor y no reenvía
un token MCP. Consulta la [guía oficial de incrustaciones](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

No hay alternativa que use vectores aleatorios ni clasificaciones inventadas. Los errores HTTP se
muestran claramente; los vectores mal formados, no finitos, nulos o de longitud incorrecta se rechazan.
La prueba con proveedor inyectado verifica la solicitud saliente y la forma de la respuesta,
pero comprobar una implementación e identidad reales requiere una llamada en vivo con
las credenciales adecuadas.

## Generar vectores de productos

Completa la [configuración de la base de datos](../04-Database/README.md) y la
[configuración del proveedor](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Revisa las descripciones antes de enviarlas a cualquier proveedor externo. Los
registros incluidos son sintéticos; los datos reales de catálogo/clientes pueden tener requisitos adicionales de
residencia de datos y confidencialidad.

Proporciona `INGEST_DATABASE_URL` únicamente al proceso de ingesta del operador, usando
el inicio de sesión restringido independiente que hereda `mcp_ingest` del laboratorio 04. Puede leer
descripciones de productos y actualizar las incrustaciones conforme a las políticas con ámbito de tienda, pero no
modificar datos de ventas ni de clientes. Este inicio de sesión es independiente del de ejecución. La ingesta
no recibe texto arbitrario de quien llama por MCP y no está expuesta como herramienta.

Desde `solution`, ejecuta:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Proporciona también `DATABASE_URL` y `ALLOWED_STORES` como se describe en la
[configuración de la solución](../solution/README.md#run-against-real-dependencies), y
la configuración del proveedor del laboratorio 03. El programa de ingesta no muestra ningún mensaje de éxito:
si termina con normalidad, significa que finalizó; si falla, se muestra un error. Borra el
DSN de ingesta del terminal después con `Remove-Item Env:INGEST_DATABASE_URL`.

La ingesta aplica el ámbito de tienda a cada transacción, llama al proveedor real fuera
de la transacción y luego enlaza el vector devuelto como un valor SQL. No
mantiene abierta una transacción de base de datos mientras espera una solicitud externa de incrustación.
Si se vuelve a ejecutar, se actualizan las incrustaciones `(store_id, product_id)` existentes.

El laboratorio pequeño usa una implementación configurada y no tiene caché de incrustaciones. Para
migrar un modelo, reconstruye el corpus de vectores en una tabla/índice con versión y
cambia las consultas de forma atómica; no mezcles vectores antiguos y nuevos. La clave de una caché de producción
debe incluir el inquilino/la clasificación de datos, la versión del modelo, las dimensiones y
el texto normalizado, con tamaño limitado, caducidad e invalidación.

## Comparar la recuperación semántica y la híbrida

Llama a `search_products` mediante un host compatible, como la
[configuración opcional de VS Code](../09-VS-Code/README.md), con:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Este es el objeto de argumentos de la herramienta. La herramienta comprueba la autorización **antes**
de llamar al proveedor, por lo que las tiendas denegadas no consumen trabajo del proveedor ni
lecturas de la base de datos. El `client.py` proporcionado solo demuestra `sales_summary`;
no ejecuta esta búsqueda. Si no tienes un host compatible, usa las pruebas sin conexión del
proveedor y del protocolo; no prueban la búsqueda en vivo.

El modo semántico clasifica según `1 - cosine_distance`. El modo híbrido combina esa puntuación
con la clasificación de texto completo de PostgreSQL usando ponderaciones de ejemplo explícitas: 0,7 y 0,3.
Esas puntuaciones no son probabilidades de relevancia calibradas, y las ponderaciones no
son óptimas según la evidencia. Un desempate determinista por ID de producto estabiliza
la clasificación en caso de puntuaciones iguales.

La consulta híbrida fija prioriza la claridad y una evaluación exacta en un conjunto de datos pequeño.
No pretende ofrecer una recuperación eficiente de candidatos HNSW. Para datos más grandes, compara
conjuntos de candidatos filtrados por inquilino, fusión por rango recíproco y referencias exactas
antes de cambiar el comportamiento de recuperación. La fusión por rango recíproco combina clasificaciones
usando la posición de cada elemento en las listas; la exhaustividad mide cuántos elementos relevantes
encuentra una búsqueda. Evalúa la exhaustividad después del filtrado RLS.

## Recomendar productos relacionados

`recommend_products(store_id, product_id, limit)` lee el vector del producto de referencia
en el mismo contexto de tienda, consulta productos similares y excluye el producto de referencia.
Un ID de producto de otra tienda no elude RLS ni la
comprobación de tienda de la aplicación. La ausencia de incrustaciones genera errores explícitos.

La búsqueda devuelve los ID, nombres y descripciones de los productos de origen, así como su similitud. Un host
puede usar esos datos como contexto de generación aumentada por recuperación, con citas
y separación entre instrucciones y datos. Este ejemplo no inventa una implementación de modelo de chat
ni envía silenciosamente los resultados de búsqueda a un segundo proveedor.

## Ejercicio

Prepara un pequeño conjunto de relevancia: texto de consulta, tienda autorizada, productos esperados
y elementos deliberadamente irrelevantes. Compara la exhaustividad semántica y la híbrida con un
límite fijo, la latencia y el costo del proveedor. Incluye resultados vacíos y una tienda sin
vectores. Nunca afirmes que estas mediciones se obtuvieron a partir de respuestas simuladas del proveedor.

Ejecuta primero las pruebas del adaptador de proveedor desde `solution`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Las pruebas deberían terminar sin errores; usan un proveedor inyectado.
Después de la ingesta en vivo, verifica el recuento y las dimensiones de los vectores por tienda y ejecuta la búsqueda
con el rol de ejecución. Registra el modelo/la implementación/la versión reales y las fechas junto con
tus mediciones.

Comprueba lo aprendido: si fallan las incrustaciones del proveedor, la búsqueda devuelve un
error en lugar de resultados inventados. Una comparación de relevancia en vivo requiere
vectores reales generados con configuraciones compatibles de modelo y dimensiones.

## Lo que aprendiste

Una recuperación útil requiere vectores compatibles, aislamiento de inquilinos y relevancia
medida. [Anterior: desarrollo de herramientas](../06-Tools/README.md) |
[Siguiente: pruebas y depuración](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->