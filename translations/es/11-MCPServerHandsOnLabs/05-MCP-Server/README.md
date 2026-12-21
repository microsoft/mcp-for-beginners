# Implementación del servidor MCP

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0**, y el Inspector opcional **2.18.0**.
El [código fuente compartido](../../../../11-MCPServerHandsOnLabs/solution/server.py) utiliza la implementación del SDK oficial de
alto nivel `MCPServer` , una clase.
Dedica entre 45 y 90 minutos, sin contar la configuración. Completa [laboratorio 04](../04-Database/README.md)
y configura la cuenta restringida de la base de datos para ejecutar el cliente real. Las
pruebas de protocolo sin conexión solo necesitan la [configuración local](../solution/README.md#run-without-external-services).

## Objetivos de aprendizaje

- Crear un servidor MCP organizado con el SDK oficial actual.
- Integrar la agrupación de conexiones y el manejo explícito de errores.
- Crear herramientas de introspección del esquema y ejecución de consultas.
- Limitar el contexto de RLS a una sola operación.
- Añadir comprobaciones de estado y observabilidad.
- Probar localmente y conectar un host compatible de VS Code.

## Leer los puntos de composición

La [fábrica del servidor](../../../../11-MCPServerHandsOnLabs/solution/server.py) acepta un `Repository`, un
`Embedder` y un `Principal` de confianza. Registra cinco herramientas en un orden estable.
El `main` de producción construye esas dependencias durante el ciclo de vida del SDK;
las pruebas inyectan límites externos, pero siguen usando el enrutador real del SDK.

Las dos importaciones clave, copiadas del código fuente probado, son:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` tiene alcance de solicitud. Proporciona metadatos actuales del protocolo y respuestas de entrada
MRTR. No es un lugar para conservar una selección de usuario/tienda para futuras
llamadas, y sus funciones auxiliares de notificación de registro del protocolo están obsoletas desde
2026-07-28; registra mediante el módulo `logging` de Python en stderr.

`dependencies` en [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) abre y cierra el grupo de conexiones asyncpg,
la credencial de Entra y el cliente HTTP. El inicio rechaza los roles de superusuario y
`BYPASSRLS` en tiempo de ejecución. Sigue [el laboratorio 04](../04-Database/README.md) para asegurarte
de que el rol tampoco sea propietario y solo tenga los permisos previstos.

## Descubrir antes de llamar a las herramientas

Ejecuta [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), no una secuencia de inicialización heredada.
Usa `Client(..., mode="2026-07-28")` y envía explícitamente
`client.session.send_discover("2026-07-28")` antes de `client.call_tool`.
Valida la respuesta con `types.DiscoverResult.model_validate`, adopta
ese resultado y comprueba que `client.session.protocol_version` sea `2026-07-28`.
En el SDK 2.3.0, el modo fijo precarga un descubrimiento sintético: llamar solo a
`client.session.discover()` puede devolver esa caché sin contactar con el
servidor. Enviar la solicitud explícitamente establece la compatibilidad real del servidor.

El SDK construye metadatos reservados por solicitud y serializa los campos snake_case de Python a nombres
de protocolo. Las respuestas correctas en el protocolo contienen
`resultType: "complete"`; las respuestas MRTR contienen `resultType: "input_required"`.
Las versiones no compatibles fallan con `-32022`, como observa la prueba del protocolo.

No añadas opciones de inicialización de conexión/sesión. Los argumentos de tienda y fecha
pertenecen a cada solicitud. La aplicación usa deliberadamente stdio para un ejercicio local;
Streamable HTTP remoto necesita un
[límite de autorización](../02-Security/README.md#design-a-remote-http-authorization-boundary) independiente.

## Ejecutar la aplicación

Completa la [configuración](../solution/README.md) y aprovisiona primero una base de datos.
Desde `solution`, con los valores de entorno de confianza proporcionados:

```powershell
.\.venv\Scripts\python.exe client.py
```

Esto inicia el servidor como proceso secundario, lo descubre y solicita el informe de Seattle para
`[2026-01-01, 2027-01-01)`. Con los datos de muestra sintéticos,
el informe contiene una chaqueta impermeable, dos unidades e ingresos de `"160.00"`. Los errores hacen que
el cliente falle en lugar de imprimir un resultado «correcto» vacío.

Para permitir que otro host inicie el proceso, configúralo para que ejecute `server.py`
con el mismo entorno virtual. No imprimas manualmente banners ni datos de diagnóstico en stdout;
el transporte stdio controla stdout. El registro usa stderr.

## Inspeccionar el estado y los errores

`health(store_id)` autoriza la tienda y comprueba la base de datos mediante la misma
ruta con ámbito de transacción que las herramientas de datos. No es un punto de conexión público de
administración sin autenticar. `schema(store_id)` devuelve metadatos de tablas y columnas
visibles para el rol restringido, no el contenido de los registros de clientes.

Ejecuta las pruebas de protocolo sin conexión antes de conectar servicios externos:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Las pruebas ejecutan cada herramienta mediante el enrutamiento oficial del SDK y comprueban el protocolo
stdio sin procesar de forma independiente. No certifican que la base de datos esté lista.

## Ejercicio

Sigue el decorador `sales_summary`, el esquema, la validación de argumentos, la comprobación
del principal, la llamada al repositorio y el resultado serializado. Desde `solution`, ejecuta la
prueba existente de solicitud no válida:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Inspecciona el caso del intervalo de fechas y confirma que la prueba verifica que no se realicen llamadas a dependencias.
Compara un error de herramienta con un error de protocolo por una revisión no compatible.

Comprueba tu comprensión: un intervalo de fechas no válido es un error de herramienta; una versión de protocolo no compatible
se rechaza en el límite del protocolo con `-32022`.

## Lo que aprendiste

El SDK proporciona los mecanismos del protocolo; el código de la aplicación proporciona operaciones
acotadas y autorización. [Anterior: diseño de la base de datos](../04-Database/README.md) |
[Siguiente: desarrollo de herramientas](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->