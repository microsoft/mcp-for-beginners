# Planificar una implementación de MCP protegida con OAuth en Azure

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps aloja el contenedor; Azure API Management (APIM) es la
puerta de enlace delante de su punto de conexión MCP.

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin incluir la configuración, las descargas
y el aprovisionamiento en la nube. Primero completa [Seguridad del Módulo 02](../../02-Security/README.md),
la [lección local de OAuth](README.md) y el [Módulo 09](../../09-CaseStudy/README.md).
APIM es una puerta de enlace que puede autenticar y enrutar solicitudes antes de que lleguen a
tu backend; no sustituye las comprobaciones de autorización del backend.
El uso compartido de recursos entre orígenes (CORS) controla qué orígenes del navegador pueden leer
las respuestas; no sustituye la autorización.
OpenID Connect (OIDC) es una capa de identidad basada en OAuth.

> [!IMPORTANT]
> Este apéndice es una lista de verificación del diseño de implementación, no una receta de implementación de Azure probada.
> La demostración local sin modificar no está
> lista para el acceso público. Las pruebas locales no ejercitaron ninguna Container App, política de APIM, identidad externa
> ni credenciales de nube.

## Lo que aprenderás

- Identifique el recurso MCP público y el emisor del servidor de autorización.
- Describa las comprobaciones necesarias en la puerta de enlace y el backend.
- Planifique pruebas de aceptación antes de considerar que una implementación está lista para producción.

## Versiones objetivo y fuente probada

| Componente | Objetivo |
|---|---|
| Especificación MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Consulta [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| SDK de Java MCP | 2.2.0 |
| MCP Inspector | 2.17.0 |
| Node.js para Inspector | 26.14.0 |

Comienza con las [instrucciones de configuración local y de Inspector](README.md). La implementación real,
en lugar de un segundo ejemplo de configuración, es la referencia:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) registra
  la herramienta de saludo y las listas de permitidos de Host/Origin de loopback.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  separa los filtros del servidor de autorización y del servidor de recursos, publica
  metadatos de recursos protegidos y valida el emisor, la audiencia del recurso y el ámbito.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) define
  el emisor local, el recurso y el puerto.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  prueba la emisión local de tokens, los metadatos, las llamadas MCP autenticadas y
  los casos de rechazo del transporte.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  verifica la configuración del cliente y rechaza emisores y audiencias JWT incorrectos.

Esas pruebas no demuestran que una puerta de enlace preserve el mismo comportamiento.
Este ejercicio no proporciona una directiva APIM implementable.

## Elija el recurso público y el emisor

El **emisor** identifica el servidor de autorización que firma los tokens.
La **audiencia del recurso** identifica la API a la que puede acceder un token. Un ID de cliente
identifica la aplicación que realiza la llamada; no es la audiencia del recurso MCP.

Por ejemplo, los siguientes son marcadores de posición de diseño, no puntos de conexión implementados:

| Configuración | Ejemplo | Acuerdo requerido |
|---|---|---|
| Recurso público de MCP | `https://mcp.example.com/mcp` | Parámetro `resource` del cliente, audiencia del JWT, comprobación de audiencia de APIM y comprobación de audiencia del backend |
| Emisor del servidor de autorización | `https://login.example.com/tenant` | Metadatos del proveedor, emisor del JWT, confianza de APIM y confianza del backend |
| Permiso requerido | `mcp.access` | Permisos del token y reglas de autorización de la puerta de enlace y del backend |
| Metadatos del recurso protegido | Una URL HTTPS pública anunciada por el desafío de MCP | `resource` de los metadatos es el recurso público de MCP; `authorization_servers` identifica al emisor de confianza |

Use el URI público del recurso MCP como audiencia incluso cuando APIM acceda a un
nombre de host privado distinto en el backend. Mantén estos valores coherentes en lugar de
debilitar la validación para aceptar un ID de cliente o el token de una API no relacionada.

El ejemplo utiliza una concesión local de credenciales de cliente, un registro de clientes en memoria
y claves de firma generadas al iniciar. Cambiar `DEMO_OAUTH_ISSUER` o
`DEMO_OAUTH_RESOURCE` cambia las direcciones de demostración; no se integra con un proveedor de identidad externo,
no persiste las claves ni configura la confianza de producción.

Para producción, implementa y valida una integración dedicada con el servidor de autorización
que incluya rotación persistente de claves y gestión de credenciales antes del
despliegue. Los clientes interactivos requieren el flujo de código de autorización de OAuth 2.1 con
PKCE, validación del emisor de la respuesta de autorización y los requisitos actuales de registro de clientes,
dando preferencia a CIMD frente a DCR, obsoleto. La demostración local de máquina a máquina
no implementa esos flujos interactivos. Sigue los
[requisitos actuales de autorización de MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Preparar el límite de Container App

Usa una aplicación de contenedor independiente para este servidor Java personalizado. Alojar un contenedor
no añade ni actualiza automáticamente la autorización de MCP.

1. Compile y verifica el proyecto localmente usando el [README](README.md), luego
   compila el [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) en un entorno con Docker. La ejecución del contenedor
   no está cubierta por las pruebas locales de Maven.
2. Planifica un puerto de destino de entrada de **8081**, que coincida con este ejemplo. Su valor predeterminado
   `SERVER_ADDRESS=127.0.0.1` no es accesible mediante el reenvío de puertos del contenedor.
   Es necesario enlazar dentro del contenedor con `SERVER_ADDRESS=0.0.0.0` para
   la entrada, pero esto no hace que la aplicación esté lista para el uso público.
3. Conserva el validador de encabezados del SDK. Sustituye sus listas de permitidos solo locales por
   valores Host de backend/gateway explícitos y revisados, y por Origins de navegador aprobados
   para la topología elegida. No elimines la validación ni uses comodines sin restricciones
   para que el enrutamiento funcione. Confía en los encabezados reenviados solo desde el
   gateway que controlas.
4. Prefiere un backend privado accesible mediante APIM o restringe el acceso de entrada al backend a
   la red del gateway previsto. No hagas que Container App sea accesible públicamente
   solo para simplificar la configuración del gateway.
5. Exige HTTPS en el límite público y valida los certificados TLS del backend.
   Almacena las credenciales en secretos administrados o en Key Vault, no en capas de imagen,
   comandos ni archivos de código fuente.
6. Resuelve la persistencia de claves y la integración con el proveedor antes de añadir réplicas.
   Las claves de firma por proceso de la demostración sin modificar no son un servicio de identidad
   compartido y cambian cuando se reinicia.

Para conocer las opciones de alojamiento y entrada compatibles, consulta
[MCP en Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
y [entrada de Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurar el límite de APIM

Use APIM para proteger y enrutar el endpoint HTTP de MCP existente. No asuma
que habilitar una característica MCP administrada actualiza el protocolo del backend.

**Valide en ambos límites.** Configure una directiva de validación de tokens adecuada
para comprobar la firma de confianza, el emisor, la expiración, la audiencia pública de MCP
y el permiso requerido antes de enrutar las solicitudes de herramientas. Haga coincidir el
formato real de la notificación de ámbito o permiso de aplicación del proveedor. Mantenga habilitada la validación de JWT y
permisos en el backend incluso cuando APIM valide la misma solicitud.

La directiva `validate-jwt` de APIM puede usar el documento de descubrimiento de OpenID Connect
de un proveedor para localizar claves de firma. Usa los metadatos admitidos por el proveedor real
y la configuración de rotación de claves. Esta demostración no habilita el descubrimiento de OIDC:
no des por sentado que `/.well-known/openid-configuration` existe, y no confundas
el descubrimiento del servidor de autorización con los metadatos de recursos protegidos de MCP.

**Mantenga accesible el descubrimiento.** Enrute los metadatos del recurso protegido sin
requerir el token de acceso que los clientes intentan obtener. Conserve el desafío 401
`WWW-Authenticate` y su URL `resource_metadata`. El desafío
y los metadatos deben contener URL HTTPS públicas accesibles, no direcciones de bucle local ni
privadas del contenedor. Si APIM rechaza una solicitud antes de que llegue
al backend, el 401 de APIM debe proporcionar el desafío de metadatos adecuado.
Mantenga el descubrimiento del servidor de autorización y los endpoints de token fuera de la
ruta de herramientas MCP que requiere un token de acceso; el endpoint de token sigue requiriendo
la autenticación del cliente de su proveedor.

La demostración local combinada construye su desafío de metadatos a partir de su emisor local
porque ambos roles comparten un mismo origen. Separar el servidor de autorización
del recurso MCP requiere adaptar esa lógica y probarla a través de
la puerta de enlace; cambiar únicamente las propiedades de dirección no es suficiente.

**Preserva el protocolo.** Reenvía `/mcp`, el cuerpo JSON, incluido el
`_meta` por solicitud, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name` y los
encabezados de negociación de contenido obligatorios. Conserva los errores JSON-RPC y las
respuestas POST en streaming sin sustituirlas por HTML de inicio de sesión, almacenar el progreso en búfer hasta
que se complete ni imponer un tiempo de espera inadecuado. No añadas un protocolo de enlace de inicio,
un encabezado de sesión ni un transporte GET reanudable. No compartas en caché entre usuarios autenticados
los resultados MCP.

**No reenvíes tokens no relacionados.** El mismo token bearer vinculado a un recurso
MCP puede atravesar APIM hasta su propio backend MCP, donde se vuelve a validar.
Ese es el reenvío de puerta de enlace para un único recurso lógico, no un permiso para aceptar
un token emitido para otra API ni retransmitirlo a un servicio posterior. Obtén
credenciales autorizadas por separado y dirigidas correctamente para las llamadas posteriores.
Nunca desactives la validación del backend ni sustituyas las comprobaciones de audiencia para que se acepte
un token.

Consulte [cómo proteger el acceso a MCP en APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
y la [referencia de la directiva validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Lista de verificación de aceptación del despliegue

Realice estas comprobaciones en la puerta de enlace pública y registre los comandos reales
y las salidas antes de describir el despliegue como operativo:

- La ausencia de un token devuelve 401 con un desafío de metadatos del recurso protegido accesible;
  los metadatos identifican el recurso público y el emisor de confianza.
- APIM y el backend rechazan emisores o audiencias incorrectos, permisos insuficientes,
  tokens expirados y firmas no válidas. No hay rutas alternativas que omitan las comprobaciones.
- Un cliente autorizado que usa el protocolo actual descubre el servidor, enumera y llama a
  `hello`, y recibe el saludo esperado a través de APIM.
- Las respuestas sin procesar conservan `resultType`; se rechazan las versiones no compatibles;
  las protecciones de Origin/Host y el comportamiento de solo POST siguen vigentes.
- Cuando se usa la transmisión en flujo, se conservan el progreso y la finalización. El almacenamiento en caché de la puerta de enlace,
  CORS, las políticas de errores y los tiempos de espera no cambian el contrato de MCP.
- Las pruebas de reinicio, rotación de claves de firma y réplicas conservan el comportamiento de autorización previsto
  sin exponer tokens en los registros.

Los resultados de Java local e Inspector solo se aplican a la muestra local; no
establecen el comportamiento del despliegue en Azure. Verifique los recursos de Azure, el enrutamiento, las políticas,
la confianza en el proveedor y los costos de despliegue según su propio despliegue configurado.

## Verificación y siguiente paso

Si una pasarela valida un token, ¿puede el sistema back-end omitir sus propias comprobaciones de audiencia y
permisos? No. Aplica y verifica la autorización en ambos límites.
Este apéndice es un ejercicio de diseño, no una receta de despliegue. Vuelve al
[índice de temas avanzados](../README.md) para elegir otro tema de la Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->