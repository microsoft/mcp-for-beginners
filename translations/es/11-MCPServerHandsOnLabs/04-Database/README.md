# Diseño de base de datos y esquema

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, e Inspector opcional **2.18.0**.
El SQL de esta lección es configuración de la base de datos, no un servidor MCP independiente.
Dedica entre 45 y 90 minutos, sin contar la instalación ni el aprovisionamiento. Completa
[configuración](../03-Setup/README.md); el ejercicio práctico también requiere una
instalación desechable de PostgreSQL, pgvector, `psql`, y un rol de aprovisionamiento.

## Objetivos de aprendizaje

- Diseñar un esquema minorista multiinquilino.
- Usar PostgreSQL con pgvector.
- Configurar RLS para el aislamiento de datos.
- Generar datos de prueba sintéticos.
- Optimizar consultas minoristas a partir de planes medidos.
- Implementar y verificar procedimientos de copia de seguridad/recuperación.

## Crear un modelo minorista coherente

Lea [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) de arriba a abajo antes de aplicarlo.
Crea seis tablas con claves de inquilino:

| Tabla | Propósito | Relación importante |
| --- | --- | --- |
| `stores` | Registro de inquilinos | `store_id` clave primaria |
| `products` | Catálogo, precio e inventario | `(store_id, product_id)` |
| `customers` | Registros de clientes sintéticos | `(store_id, customer_id)` |
| `sales` | Compras de clientes fechadas | Clave foránea compuesta del cliente |
| `sale_items` | Cantidad de producto y precio en el momento de la venta | Claves foráneas compuestas de venta y producto |
| `product_embeddings` | Vectores de búsqueda | Clave foránea compuesta de producto |

El precio en el momento de la venta debe estar en la línea del artículo, de modo que los cambios posteriores en el precio del catálogo no
reescriban los ingresos históricos. Las restricciones numéricas impiden precios y
existencias y cantidades de venta no positivas. Las claves compuestas evitan referencias entre tiendas
incluso cuando las tiendas reutilizan los mismos IDs numéricos de producto/cliente.

Las seis tablas habilitan y fuerzan RLS. La política SELECT compara `store_id`
con una configuración local de la transacción y no devuelve filas si esa configuración está
ausente/vacío. El rol `mcp_reader` recibe únicamente SELECT.

## Aprovisionar una base de datos de laboratorio desechable

Utilice una instalación aislada de PostgreSQL con pgvector disponible y un
listener de loopback protegido por contraseña o un servicio privado aprobado. No habilite
la autenticación 'trust', exponga un host compartido o reutilice una base de datos de producción.

Como operador, cree una **nueva base de datos dedicada y vacía** usando sus
herramientas de base de datos. Por ejemplo, con las herramientas `createdb` y `psql` de PostgreSQL
instaladas, primero seleccione el host previsto y el usuario de aprovisionamiento mediante
configuración libpq protegida. La identidad de aprovisionamiento necesita permiso para
crear la base de datos, roles y extensión. En un clúster compartido, verifique primero que
los nombres de rol `mcp_reader` y `mcp_ingest` no estén ya en uso: los roles son
a nivel de clúster.

Los siguientes comandos se ejecutan desde `solution`. Use un aviso de contraseña o un archivo de credenciales protegido
en lugar de incrustar una contraseña en un comando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` normalmente no imprime nada si tiene éxito; cada comando `psql` termina con
`COMMIT`. Deténgase si algún comando falla. Los archivos crean objetos; no eliminan
bases de datos existentes o sobrescribir silenciosamente un laboratorio anterior. El archivo seed requiere un
superusuario de aprovisionamiento porque la RLS forzada se aplica a los propietarios ordinarios.

En ese clúster dedicado, provisiona un inicio de sesión que no sea propietario que herede
`mcp_reader`. Usa un aviso de contraseña interactivo, no una contraseña SQL comprometida:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

En psql, ejecuta `\password zava_app`, luego concede CONNECT en la base de datos de laboratorio dedicada
según lo requiera tu política de acceso a la base de datos.
y el rol de ingestión separados de `zava_app`. Verifica que el inicio de sesión en tiempo de ejecución no pueda
crear objetos en `public` o `retail`; revoca los privilegios de creación de esquemas públicos
si los valores predeterminados de tu clúster aún los conceden.

Para la etapa de embeddings, crea un inicio de sesión **diferente** que herede `mcp_ingest`
y establece su contraseña de forma interactiva:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

El esquema concede a este grupo acceso de lectura además de INSERT/UPDATE únicamente en embeddings,
con políticas de escritura con alcance por tienda. No concede escrituras en sales/customers ni
membresía al inicio de sesión en tiempo de ejecución. Usa este inicio de sesión solo para `INGEST_DATABASE_URL`.

El archivo seed contiene dos tiendas, tres productos, clientes sintéticos y
ventas con totales conocidos. Contiene **no embeddings fabricados**. Ejecútalo como
el superusuario de aprovisionamiento dedicado; la RLS forzada no es intencionalmente una excusa
para otorgar permisos de escritura al rol en tiempo de ejecución.

## Verificar el aislamiento real

Configura `TEST_DATABASE_URL` con el inicio de sesión restringido en tiempo de ejecución y ejecuta la
[prueba RLS en vivo](../solution/README.md#verify-real-postgresql-isolation).
Comprueba la falta de contexto, ambas tiendas en un pool de una sola conexión, concurrente
solicitudes, limpieza tras rollback y escrituras denegadas.

Los mocks de transacciones fuera de línea no prueban la RLS. Un parser de PostgreSQL no prueba
que la extensión pgvector exista o que las concesiones de roles y las políticas funcionen. Ejecuta la
prueba en vivo contra tu propia base de datos para comprobar esas propiedades.

## Entender el almacenamiento vectorial y los índices

El ejemplo usa `vector(1536)`, distancia coseno y un índice HNSW. Esta es una
elección explícita de esquema, no una afirmación sobre la salida de cada modelo. Las incrustaciones de ingestión y
de consulta deben usar la misma configuración de despliegue/modelo y dimensión.
Revisa [búsqueda semántica](../07-Semantic-Search/README.md) antes de generar vectores.
La distancia coseno compara las direcciones de los vectores. Hierarchical Navigable Small World
(HNSW) es un índice para encontrar vectores cercanos de manera eficiente.

La consulta de ventas acotada tiene un índice `(store_id, sold_on)`. Las descripciones de producto
tienen un Generalized Inverted Index (GIN) para búsqueda de texto completo. La consulta
combinada de clasificación híbrida puede no
usar de forma óptima ninguno de los índices de texto o vectores; mantén la clasificación exacta para laboratorios pequeños,
luego evalúa la recuperación/fusión de candidatos y los planes selectivos por inquilino con datos reales.

Usa `EXPLAIN (ANALYZE, BUFFERS)` en consultas de solo lectura representativas en una base de prueba
de prueba. Compara planes y resultados antes y después del indexado. No fuerces
`enable_seqscan=off`, establezcas configuraciones privilegiadas del servidor en conexiones de pool ordinarias
conexiones, o afirmes cifras de rendimiento sin mediciones.

## Ejercicio de respaldo y recuperación

Usando `pg_dump` aprobado, realiza una copia de seguridad solo de tu base de datos de laboratorio dedicada en formato personalizado
formato personalizado. Restaura a una **base de datos desechable vacía diferente** con `pg_restore`
y detente ante errores. Los roles son objetos a nivel de clúster; recrea deliberadamente la
membresía del rol restringido y revisa las concesiones después de la restauración.

Verifique los recuentos de filas, los totales de ingresos conocidos, las dimensiones de vectores, la denegación de RLS sin
contexto, y los resultados de tienda autorizada contra la base de datos restaurada. Un archivo
existente en disco no es una prueba de recuperación exitosa. Proteja los archivos de respaldo como
datos sensibles y aplique la política de retención de su organización.

Compruebe su comprensión: el inicio de sesión en tiempo de ejecución no debe poseer las tablas ni eludir
RLS. La semilla incluye ingresos de Seattle de `"160.00"` por dos chaquetas impermeables;
la prueba en vivo lo verifica contra la base de datos real.

## Lo que aprendió

La integridad del esquema, el principio de menor privilegio, RLS, y el ámbito de la transacción refuerzan cada
otro. [Anterior: configuración](../03-Setup/README.md) |
[Siguiente: implementación del servidor](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->