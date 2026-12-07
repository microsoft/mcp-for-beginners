# Conceptos fundamentales de arquitectura

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0** y, opcionalmente, Inspector **2.17.0**.
Esta es una lección de arquitectura para la [aplicación compartida](../solution/README.md),
no un segundo servidor independiente.
Dedica entre 45 y 90 minutos, sin contar la configuración ni las descargas. Lee primero la
[introducción](../00-Introduction/README.md); el ejercicio sin conexión
también requiere la [configuración de la solución](../solution/README.md#run-without-external-services).

## Objetivos de aprendizaje

- Analizar las capas de protocolo, negocio, datos e infraestructura.
- Explicar la responsabilidad de cada componente.
- Diseñar un esquema relacional multiinquilino.
- Implementar la agrupación de conexiones y la gestión de su ciclo de vida.
- Aplicar patrones de gestión de errores y registro.
- Evaluar las compensaciones arquitectónicas.

## Sigue el grafo de dependencias

| Archivo | Responsabilidad | Léelo para |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, herramientas, comprobaciones de principal, MRTR | Límites de solicitud |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Configuración, protocolos de repositorio e incrustador, adaptadores reales | Ciclo de vida de recursos y SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tablas de comercio minorista, claves, RLS e índices | Integridad de datos |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Cliente oficial, descubrimiento y llamadas explícitos | Flujo del protocolo del lado del host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingesta de incrustaciones solo para operadores | Separación de la autoridad de lectura y escritura |

`create_server(repository, embedder, principal)` compone el SDK oficial con
dependencias externas inyectadas. En producción se construyen adaptadores reales en
`dependencies`; las pruebas construyen objetos simulados en el paquete de pruebas. No hay ninguna variable
de entorno de producción que desactive la seguridad o sustituya la base de datos por datos simulados.

El ciclo de vida de producción abre un grupo de conexiones y un cliente HTTP una sola vez y los cierra al
apagarse. Cada operación de base de datos adquiere su propia conexión y transacción.
Nunca mantengas una conexión obtenida del grupo, una selección de tienda ni un token bearer en un
objeto global del proceso de «usuario actual».

## Separa el ciclo de vida del transporte de la autoridad

Las solicitudes de MCP 2026-07-28 son autocontenidas. Reutilizar una conexión HTTP o una
tubería stdio no autentica una operación nueva. El principal del proceso local está
fijado por su operador de confianza, mientras que cada llamada a una herramienta proporciona su tienda y
sus parámetros de consulta.

Para operar de forma remota con varios usuarios, deriva un principal de un token validado en
**cada solicitud HTTP** y luego usa ese principal con ámbito de solicitud en el mismo límite
de servicio. No permitas que el cliente controle `ALLOWED_STORES` ni uses un encabezado reenviado
como identidad sin un contrato de puerta de enlace protegida y autenticada.

Estas consultas acotadas no necesitan un identificador de aplicación compartido entre llamadas. Si
añades paginación o un trabajo de informe, haz que el identificador sea explícito, opaco, de corta duración,
revocable y vinculado a la persona que llama autenticada, al inquilino, a la operación y a los
argumentos normalizados. Vuelve a autorizar cada búsqueda. Un identificador no es una credencial
bearer ni un permiso para cambiar de tienda.

## Diseña la capa de base de datos

Todas las tablas propiedad de un inquilino incluyen `store_id`. Las claves foráneas compuestas impiden
que un artículo de línea de una tienda apunte a un producto o una venta de otra tienda.
Las consultas incluyen un predicado explícito de tienda **y** usan RLS como defensa en profundidad.

`PostgresRepository.connection` abre `transaction(readonly=True)` y llama a
`set_config('app.store_id', $1, true)`. El `true` final hace que el contexto
sea local a la transacción. La confirmación, la reversión y la cancelación deben liberar
la conexión sin dejar asociada la tienda de quien la use después.

El rol de ejecución no es propietario de tablas, superusuario ni un rol `BYPASSRLS`. Solo tiene
privilegios SELECT. El grupo de conexiones limita a cinco las conexiones simultáneas y
aplica un tiempo de espera de diez segundos para los comandos y las instrucciones. Estos son límites de ejemplo,
no recomendaciones universales de dimensionamiento.

## Elige errores y telemetría útiles

Los errores esperados de entrada, autorización y dependencias se convierten en errores de herramienta,
no en informes exitosos vacíos. Los detalles de la base de datos y del proveedor se mantienen solo en los diagnósticos
del operador, como tipos de fallo saneados. Los nombres de herramientas y el tiempo transcurrido son
etiquetas operativas seguras; las solicitudes sin procesar, los valores SQL, los tokens y las filas de clientes
no lo son.

La herramienta de informes escribe en stderr un recuento de filas saneado mediante el
módulo `logging` de Python. No envía notificaciones de registro MCP: el registro del protocolo
(`logging/setLevel`, `notifications/message`) está obsoleto en 2026-07-28, así que
el ejemplo no depende de la función auxiliar de registro obsoleta del SDK. Una solicitud que
proporciona la clave de metadatos `io.modelcontextprotocol/logLevel` tampoco recibe ninguna
notificación de registro del protocolo. Los registros del operador se mantienen en stderr para que stdout siga conteniendo
JSON-RPC de MCP.

## Ejercicio

Ejecuta [la suite sin conexión](../solution/README.md#run-without-external-services).
Rastrea en el código fuente y las pruebas un informe exitoso y un fallo de base de datos.
Luego, dibuja tu propio límite de capa para un principal remoto autenticado mediante token,
sin cambiar la interfaz del repositorio.

Compara un diseño RLS de esquema compartido con bases de datos separadas por inquilino. Analiza
el número de conexiones, las migraciones, la recuperación de copias de seguridad, los errores de los operadores y el radio de
impacto. Explica por qué forzar el uso de índices o ampliar un grupo de conexiones sin mediciones
puede empeorar el rendimiento.

Comprueba tu respuesta: una configuración de tienda local a la transacción termina con la transacción,
mientras que el grupo puede reutilizar la conexión. Una base de datos separada por inquilino proporciona
un límite de aislamiento distinto, pero añade trabajo de aprovisionamiento y migración.

## Lo que aprendiste

Comparte la infraestructura, no una autoridad de usuario implícita.
[Anterior: introducción](../00-Introduction/README.md) |
[Siguiente: seguridad y multiinquilinato](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->