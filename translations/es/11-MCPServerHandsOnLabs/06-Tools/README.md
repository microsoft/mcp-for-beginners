# Desarrollo de herramientas

Esta lección está dirigida a la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
Todas las herramientas están en [el servidor canónico](../../../../11-MCPServerHandsOnLabs/solution/server.py); no construyas
una segunda aplicación a partir de fragmentos parciales.
Dedica entre 45 y 90 minutos, sin incluir la configuración. Completa
[la implementación del servidor](../05-MCP-Server/README.md) e instala los
[requisitos de prueba](../solution/README.md#run-without-external-services).

## Objetivos de aprendizaje

- Diseñar herramientas con parámetros validados.
- Implementar acceso a bases de datos resistente a la inyección SQL.
- Exponer introspección útil del esquema.
- Crear análisis de ventas personalizados.
- Comunicar los errores explícitamente y degradar el servicio sin inventar datos.
- Limitar el trabajo de las herramientas y medir el rendimiento.

## Elegir un contrato acotado

| Herramienta | Argumentos empresariales obligatorios | Resultado |
| --- | --- | --- |
| `health` | `store_id` | Disponibilidad de la base de datos |
| `schema` | `store_id` | Metadatos visibles de tablas y columnas minoristas |
| `sales_summary` | `start`, `end`; `store_id` proporcionado o seleccionado mediante MRTR | Agregados de ingresos de los 50 productos principales |
| `search_products` | `store_id`, `query`; opcional `limit`, `mode` con límites | Coincidencias de productos semánticas o híbridas |
| `recommend_products` | `store_id`, `product_id` positivo; opcional `limit` con límites | Productos similares autorizados, excluido el producto semilla |

Las fechas describen un intervalo semiabierto `[start, end)` de un máximo de 366 días. El
texto de búsqueda tiene entre 1 y 1000 caracteres; los límites de resultados son de 1 a 50. Los identificadores de tienda tienen un
formato acotado, pero **la lista de permisos de la identidad principal**, no ese formato, concede acceso.

Las anotaciones de solo lectura de las herramientas ayudan a los hosts a tomar decisiones. No hacen cumplir
los permisos. Sí lo hacen la autorización, las transacciones de solo lectura, los permisos SELECT, RLS
y la parametrización.

## Sustituir SQL arbitrario por consultas con nombre

La aplicación admite la detección del esquema y el análisis de ingresos mediante
operaciones explícitas. El modelo no puede enviar SQL, elegir un rol de
conexión, establecer directamente el contexto de RLS ni proporcionar identificadores arbitrarios.

Revisa `SALES_SQL` y `SEARCH_SQL` en [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Los ID de tienda, las fechas, los vectores, el texto y los límites se enlazan como valores. Una lista de bloqueo de palabras clave
o una comprobación de cadenas «solo SELECT» no es un analizador SQL ni un límite de seguridad.

Para añadir un informe nuevo, especifica sus parámetros empresariales, escribe una consulta fija,
limita sus uniones por inquilino y prueba la autorización y el enlace SQL antes de registrar
la herramienta. Si los identificadores deben variar, asigna un enum explícito pequeño a fragmentos SQL fijos;
los marcadores de posición enlazan valores, no sintaxis SQL.

## Seguir el flujo de MRTR

Llama a `sales_summary` con fechas, pero sin una tienda:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Este es un objeto de parámetros de llamada a herramienta, no un sobre JSON-RPC sin procesar completo.
El SDK añade los metadatos de solicitud actuales.

El servidor devuelve `input_required` con una entrada `inputRequests.store` cuyo
método es `elicitation/create` y cuyo `params.requestedSchema` es un esquema
de objeto. Un cliente compatible recoge la opción y luego vuelve a llamar a la misma herramienta
y los mismos argumentos con `inputResponses`. Reenvía `requestState` opaco sin cambios si
el SDK lo devolvió.

El controlador usa `ctx.input_responses` y `types.ElicitResult` en Python,
no suposiciones sobre atributos camelCase al estilo del protocolo. Comprueba si se acepta, se rechaza o se cancela,
valida el valor seleccionado y vuelve a autorizar antes de consultar. No se realiza ningún trabajo en la base de datos
durante la ronda de consulta ni al cancelar.

El flujo actual no necesita un identificador de continuación de la aplicación: las fechas siguen siendo
explícitas y la respuesta sobre la tienda no es una capacidad. No confíes en respuestas de entrada reproducidas o
no solicitadas como autorización. Si un ejercicio posterior añade
trabajo que requiere aprobación, vincula la aprobación y el estado a la persona autenticada y a la
acción exacta; este ejemplo de selección de tienda no constituye una aprobación para efectos secundarios.

## Devolver datos y errores útiles

El informe usa un `CallToolResult` con contenido legible para las personas y
`structured_content`. Las demás herramientas devuelven diccionarios que el SDK envuelve en
resultados actuales. Una tienda denegada, un intervalo no válido, la ausencia de una incrustación o un error de dependencia
son errores, nunca un resultado vacío de respaldo presentado como satisfactorio.

La búsqueda no devuelve silenciosamente resultados por palabras clave si falla el servicio de incrustaciones.
Haz visible el fallo para que el host pueda explicarlo, reintentar según una política explícita y
acotada, o elegir otra herramienta. No divulgues al modelo las respuestas del proveedor ni
los detalles de conexión a la base de datos.

## Ejercicio

Desde `solution`, ejecuta las pruebas de MRTR y validación:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Compara las llamadas con tienda ausente, tienda cancelada y tienda no autorizada en
[el código fuente de las pruebas](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirma
que una selección de Redmond con una identidad principal que solo tiene acceso a Seattle no interactúe ni con el
repositorio ni con el proveedor.

Diseña un informe de inventario acotado usando la columna de existencias de productos existente.
Define el contrato de autorización y salida antes de añadirlo. Mide la
consulta con datos reales en lugar de considerar los tiempos de las pequeñas pruebas sin conexión como resultados de
pruebas de carga.

Comprueba lo que aprendiste: solicitar una tienda mediante MRTR proporciona datos de entrada,
no permisos. El servidor debe autorizar la tienda seleccionada antes de acceder al
repositorio o al proveedor.

## Lo que aprendiste

Las buenas herramientas exponen operaciones empresariales, no autoridad sin restricciones.
[Anterior: implementación del servidor](../05-MCP-Server/README.md) |
[Siguiente: búsqueda semántica](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->