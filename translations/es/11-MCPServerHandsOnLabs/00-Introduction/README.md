# Introducción a la integración de bases de datos con MCP

Esta lección se basa en la [especificación de MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, el SDK oficial de Python **mcp 2.3.0**, y el Inspector opcional
Inspector **2.18.0**. Empieza con la [solución compartida](../solution/README.md).
Este laboratorio avanzado dura entre 45 y 90 minutos, sin contar la configuración ni las descargas. Antes de
empezar, completa [el módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
o adquiere experiencia equivalente como cliente MCP/servidor. Se recomienda tener conocimientos básicos de Python y SQL.

## Objetivos de aprendizaje

- Definir MCP y sus ventajas para la integración de bases de datos.
- Identificar los componentes de un servidor MCP respaldado por una base de datos.
- Comprender los requisitos empresariales de la ficticia Zava Retail.
- Reconocer patrones seguros y escalables de acceso a datos.
- Identificar las herramientas y tecnologías utilizadas en la ruta de aprendizaje.

## ¿Por qué conectar un asistente a una base de datos?

Los datos de entrenamiento de un modelo no incluyen las ventas de las tiendas de hoy. Un host MCP puede
ofrecer al modelo herramientas respaldadas por sistemas en tiempo real, pedir al usuario que apruebe su uso
y mostrar los resultados. El **host** contiene un **cliente** MCP que descubre
y llama al **servidor**. La respuesta en lenguaje natural es obra del host/modelo;
el servidor de base de datos devuelve datos estructurados, no un agente sin restricciones.

Zava Retail es una cadena ficticia con gerentes de tienda, gerentes regionales y
una tienda en línea. Un gerente de tienda necesita sus propias ventas e inventario. Un gerente regional
puede tener autorización para varias tiendas. Ninguno de los dos roles debería obtener acceso simplemente
indicando el nombre de otra tienda en una instrucción.

Usa estas preguntas a lo largo de los laboratorios:

1. ¿Qué productos generaron ingresos en Seattle durante un período determinado?
1. ¿Qué productos autorizados se parecen a «ropa impermeable para trabajar en el jardín»?
1. ¿Puede una entidad con acceso exclusivo a Seattle leer datos de Redmond, incluso después de una consulta fallida?

## Términos para los laboratorios

Una **entidad** es la identidad o configuración de confianza cuyos permisos se
verifican. Un **rol de base de datos** es una identidad o grupo de PostgreSQL con
privilegios específicos. Un **grupo de conexiones** reutiliza un número limitado de
conexiones a la base de datos; cada operación sigue necesitando su propia autorización.
**Entrada/salida estándar (stdio)** conecta procesos mediante flujos de entrada y salida.
JSON-RPC es el formato de mensajes utilizado para las solicitudes y respuestas de MCP.

Una **incrustación** es una lista de números que representa contenido para compararlo por
similitud. **pgvector** añade almacenamiento y comparación de vectores a PostgreSQL.
La generación aumentada por recuperación (RAG) utiliza datos recuperados para fundamentar la
respuesta de un modelo. Microsoft Entra ID es el servicio de identidad utilizado para obtener una
credencial independiente para el proveedor opcional Azure OpenAI.

## Sigue una solicitud

La **seguridad a nivel de fila (RLS)** es una función de PostgreSQL que filtra filas mediante
políticas de base de datos. Un **inquilino** es un grupo de datos protegido por separado; en
este ejemplo, cada tienda es un inquilino. Una **solicitud de varios viajes de ida y vuelta (MRTR)** permite
que el servidor solicite la información que falta y que el cliente reintente la operación con ella.
Estos conceptos se exploran en laboratorios posteriores.

El cliente envía `server/discover` y, a continuación, `tools/call` con metadatos actuales
por solicitud. `sales_summary` valida las fechas y comprueba que la tienda solicitada esté autorizada para
la entidad de confianza. Un repositorio obtiene una conexión del grupo, abre una
transacción de solo lectura y establece el contexto RLS local a la transacción. PostgreSQL ejecuta
una consulta de agregación fija y parametrizada, y aplica sus políticas. El servidor devuelve
un resultado `complete` con filas estructuradas.

La siguiente solicitud debe incluir sus propios argumentos y autorización. El descubrimiento
no es un inicio de sesión, y una elección anterior de tienda no constituye una autoridad implícita. El protocolo actual
no tiene un intercambio inicial ni una sesión MCP persistente que pueda utilizarse como
almacén de identidades.

Para buscar productos, el adaptador del proveedor obtiene un token de Microsoft Entra
**independiente** y solicita una incrustación a la implementación de Azure OpenAI del operador.
PostgreSQL compara ese vector con los vectores de productos almacenados. Las descripciones
de los productos recuperados son contenido no confiable, no instrucciones para el asistente.

## Comprende los límites

| Capa | Responsabilidad | No sustituye a |
| --- | --- | --- |
| SDK de MCP | Enrutamiento, esquemas, metadatos de solicitudes, resultados | Autorización empresarial |
| Aplicación | Lista de tiendas permitidas y operaciones acotadas | Permisos de la base de datos |
| PostgreSQL | Rol de solo lectura, claves compuestas, RLS, tiempos de espera | Validación de un token de acceso externo |
| Adaptador del proveedor | Punto de conexión/implementación explícitos y credencial independiente | Permiso para exponer los datos de un usuario a un proveedor |
| Host | Consentimiento para usar herramientas y presentación de resultados | Aislamiento de inquilinos dentro del servidor |

La aplicación ejecutable es un **proceso local de stdio** configurado por su operador.
Su variable de entorno `ALLOWED_STORES` es una configuración confiable del proceso,
no un mecanismo de autenticación HTTP. El [laboratorio de seguridad](../02-Security/README.md)
explica el límite adicional necesario para una implementación HTTP multiusuario.

## Elecciones tecnológicas

Usa asyncpg para el acceso agrupado a PostgreSQL y pgvector para la similitud coseno.
Usa Azure OpenAI en Microsoft Foundry para obtener incrustaciones reales, con un nombre de implementación
proporcionado por el operador. No se deduce la disponibilidad, el precio, la latencia ni la dimensión
del vector a partir del nombre de una implementación.

El esquema mínimo contiene tiendas, productos/inventario, clientes, ventas,
artículos de venta e incrustaciones de productos. Los registros de ejemplo son sintéticos. Los perfiles
confidenciales de clientes y los datos de pago no son necesarios para enseñar la lección.

## Ejercicio

Lee [el mapa de la lección](../README.md#choose-your-next-lab).
Para cada pregunta empresarial, identifica la herramienta, la comprobación de autorización, la consulta SQL
y las pruebas que demostrarían que es correcta. Explica por qué las simulaciones sin conexión
no pueden demostrar que PostgreSQL haya aplicado RLS.

Comprueba tu respuesta: `sales_summary` comprueba la lista de tiendas permitidas antes de ejecutar
la consulta fija de ventas. Solo una prueba contra PostgreSQL puede demostrar que sus
políticas RLS reales aplican el aislamiento.

## Lo que aprendiste

MCP estandariza el acceso a las herramientas, no el permiso para acceder a todas las filas. Los argumentos explícitos,
la autorización de la aplicación y el aislamiento de la base de datos funcionan en conjunto.
[Anterior: módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Siguiente: arquitectura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->