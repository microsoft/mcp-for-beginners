# Seguridad y multitenencia

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Usa CPython **3.13.17**, **mcp 2.3.0** y, de forma opcional, Inspector **2.17.0**.
Lee los [requisitos de autorización actuales](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
y las [prácticas recomendadas de seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
junto con la [aplicación ejecutable](../solution/README.md).
Dedica entre 45 y 90 minutos, sin contar la configuración ni las descargas. Lee primero el
[laboratorio de arquitectura](../01-Architecture/README.md); la comprobación de aislamiento en vivo
también requiere la base de datos dedicada del [laboratorio 04](../04-Database/README.md).

## Objetivos de aprendizaje

- Implementar y verificar RLS para el aislamiento de datos multiinquilino.
- Diseñar la autenticación y la autorización con Microsoft Entra ID.
- Configurar el registro de auditoría con la protección de datos adecuada.
- Aplicar defensa en profundidad en toda la aplicación y la base de datos.
- Validar los controles mediante pruebas sistemáticas.
- Supervisar los eventos de seguridad y definir un procedimiento de respuesta.

## Establecer el límite de confianza

La aplicación distribuida funciona **solo con stdio**. Su operador local de confianza proporciona
`DATABASE_URL` y `ALLOWED_STORES`. Los argumentos de las herramientas, las respuestas a solicitudes de información,
los metadatos del cliente y el texto de productos recuperado no son de confianza. Ninguno puede añadir una tienda
a la lista de permitidas de la entidad principal. Usa un proceso independiente y credenciales de base de datos restringidas
para cada límite de seguridad local.

`Principal.authorize` se ejecuta para cada operación de herramienta antes de acceder a la base de datos o al proveedor.
MRTR solo obtiene una opción de tienda si falta; nunca concede acceso.
El llamante puede enviar una respuesta arbitraria a una solicitud de información, así que la autorización se ejecuta
de nuevo después de la selección. Ninguna llamada anterior a una herramienta, respuesta de descubrimiento, conexión
ni estado de continuación opaco constituye una prueba de identidad.

## Aplicar controles en la base de datos

Revisa [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) y
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Usa un inicio de sesión de ejecución que no sea propietario ni superusuario, que herede `mcp_reader`,
   no tenga `BYPASSRLS` y carezca de privilegios de escritura o creación de esquemas.
1. Habilita y fuerza RLS en todas las tablas propiedad de inquilinos, incluidas las de incrustaciones
   y elementos de línea. Las claves foráneas compuestas incluyen la clave del inquilino.
1. Usa políticas SELECT con una configuración de tienda vacía o ausente que falle de forma segura.
1. Abre una transacción de solo lectura antes de establecer el contexto con
   `set_config('app.store_id', $1, true)`.
1. Vincula todos los valores de consulta. Expón operaciones con nombre, no SQL del llamante ni identificadores arbitrarios
   de tablas o columnas.
1. Limita el rango de fechas, la cantidad de resultados, el tamaño del grupo de conexiones y el tiempo de ejecución.

Una configuración personalizada de PostgreSQL **no es un mecanismo de autenticación**. Cualquier titular
del inicio de sesión de la base de datos podría establecerla. La aplicación debe mantener en privado sus
credenciales de base de datos, rechazar las tiendas no autorizadas y no exponer ninguna ruta
de SQL arbitrario. Para una protección más sólida frente a una aplicación comprometida, usa
credenciales o bases de datos independientes por inquilino, o un mapeo de identidades impuesto por la base de datos.

`FORCE ROW LEVEL SECURITY` no restringe a los superusuarios ni a los roles `BYPASSRLS`.
El aprovisionamiento y la ingesta usan autoridad de operador independiente. Nunca incluyas esas
credenciales en la configuración del host MCP. El ejemplo solo lee
nombres de clientes sintéticos; añadir PII requiere una revisión de clasificación y retención de datos.

## Diseñar un límite de autorización HTTP remoto

La entidad principal local no es suficiente para Azure Container Apps o un servidor HTTP
compartido. OAuth delega el acceso mediante tokens; un **emisor** crea un token y
su **audiencia** identifica al destinatario previsto. Proof Key for Code
Exchange (PKCE) vincula un código de autorización al cliente que lo solicitó.
La falsificación de solicitudes entre sitios (CSRF) engaña a un navegador para que realice una solicitud no deseada;
la falsificación de solicitudes del lado del servidor (SSRF) engaña a un servidor para que obtenga un
destino no deseado. La suplantación de DNS cambia los resultados de resolución de nombres para redirigir una
solicitud a una dirección no prevista. La seguridad de la capa de transporte (TLS) protege
el tráfico de red. Implementa estos controles antes de exponer un endpoint:

| Área | Diseño obligatorio |
| --- | --- |
| Descubrimiento de recursos protegidos | Publica metadatos RFC 9728 y un desafío `WWW-Authenticate` útil; los clientes descubren metadatos de servidores de autorización de confianza mediante RFC 8414 o el descubrimiento de OpenID Connect. |
| Flujo de código de autorización | Usa OAuth 2.1, PKCE con S256, coincidencia exacta de URI de redirección, protección CSRF y estado de un solo uso y corta duración. |
| Indicadores de recursos | Incluye `resource` de RFC 8707 tanto en las solicitudes de autorización como en las de token, identificando el URI canónico del servidor MCP. |
| Verificación de tokens | En cada solicitud, valida la firma y el algoritmo, el emisor de confianza, la audiencia del servidor MCP, la caducidad y el límite de validez, así como los ámbitos específicos de la operación; asigna la identidad verificada a las tiendas en el servidor. |
| Validación de la respuesta del emisor | Registra el emisor esperado validado junto con la solicitud PKCE. Compara exactamente cualquier `iss` presente, incluso en las respuestas de error, antes de enviar el código a un endpoint de tokens. Rechaza la ausencia de `iss` si los metadatos anuncian `authorization_response_iss_parameter_supported=true`; si no se anuncia y está ausente, la especificación permite continuar. No normalices la cadena del emisor. |
| Registro de clientes | Prefiere los documentos de metadatos de ID de cliente (CIMD) o el registro previo, según corresponda. El registro dinámico de clientes está obsoleto y no es el valor predeterminado del nuevo ejemplo. Trata los metadatos obtenidos como no confiables y defiéndete contra SSRF y la suplantación de DNS. |
| Credenciales de sistemas posteriores | Nunca transfieras el token de acceso MCP del cliente a PostgreSQL o Foundry. Obtén un token o credencial independiente para el sistema posterior con el ámbito adecuado. |
| Límite de red | Usa TLS, valida Host y Origin con listas de permitidos explícitas, rechaza los orígenes no válidos, protege la resolución de DNS y mantén los servidores locales de escucha en loopback. La ausencia de Origin no es autenticación. |
| Consentimiento y ámbito | Solicita los mínimos privilegios y exige un nivel superior solo para la operación actual. Un proxy necesita el consentimiento del usuario por cliente antes de la autorización de terceros. |

Usa la compatibilidad actual del SDK con Streamable HTTP sin estado y clientes que usen el protocolo actual.
Las solicitudes HTTP sin procesar requieren encabezados de enrutamiento coincidentes (`Mcp-Method`,
y `Mcp-Name` para las operaciones con nombre), metadatos de versión y Authorization en
cada solicitud. No vuelvas a introducir un protocolo de enlace, un ID de sesión, un endpoint SSE heredado
ni una configuración persistente de `logging/setLevel`.

Esta lección describe el límite remoto; la aplicación no incluye un verificador de tokens
ni un endpoint en la nube. Prueba la interoperabilidad del servidor de autorización, la puerta de enlace y Entra
en un despliegue real, incluidas las pruebas negativas.

## Auditar y validar

Conserva eventos de auditoría del operador para las denegaciones de autorización, el resultado de la herramienta, la duración
y un identificador de correlación no sensible. Restringe el acceso y el período de conservación.
No registres tokens de portador, cadenas de conexión, argumentos completos, incrustaciones
de productos ni datos de clientes. Un mensaje de registro es una prueba para la investigación,
no una prueba de que PostgreSQL haya denegado el acceso.

Ejecuta las [pruebas sin conexión](../solution/README.md#run-without-external-services)
para tiendas denegadas y la cancelación de MRTR. Ejecuta la
[prueba de base de datos en vivo](../solution/README.md#verify-real-postgresql-isolation)
para probar RLS real, la reutilización del grupo de conexiones, la reversión y los privilegios de solo lectura. Los simulacros solo prueban
el contrato de la aplicación; las pruebas de análisis de SQL solo prueban la sintaxis.

## Ejercicio

Crea una tabla de amenazas que incluya un llamante de herramienta no confiable, un host comprometido, una descripción
maliciosa de producto, credenciales de base de datos filtradas y un rol de operador asignado por error.
Para cada uno, identifica la prevención, la detección, el riesgo residual y un responsable.

Para la autorización remota, añade planes de pruebas negativas para una audiencia incorrecta, un token caducado,
un emisor incorrecto, `iss` presente pero no coincidente, la ausencia de `iss` anunciada,
un Origin no confiable, el acceso revocado a una tienda y la reutilización de identificadores entre inquilinos. Registra
el fallo HTTP o de protocolo esperado y confirma que no se produjo ninguna llamada al sistema posterior.

Revisa tu tabla de amenazas: la filtración de una credencial de la base de datos de ejecución es un riesgo
residual, porque una configuración de base de datos por sí sola no autentica una tienda. Una llamada
denegada a una herramienta no debería llegar al repositorio ni al proveedor.

Ante un incidente, restringe el acceso, conserva pruebas saneadas, revoca las credenciales o los identificadores afectados
mediante el proceso aprobado, verifica los límites entre inquilinos
y sigue la [política de seguridad](../../SECURITY.md) del repositorio. No publiques
detalles no divulgados de vulnerabilidades.

## Lo que has aprendido

La autenticación establece quién realiza la llamada; la autorización limita las operaciones;
RLS proporciona un control adicional en la base de datos.
[Anterior: arquitectura](../01-Architecture/README.md) |
[Siguiente: configuración del entorno](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->