# Microsoft Entra ID y autorización de MCP

Esta lección apunta a [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los ejercicios locales de Python usan Python **3.13.17**, `mcp` **2.3.0**, y
`azure-identity` **1.27.0**. El
[ejemplo Java protegido](../mcp-oauth2-demo/README.md) usa Java **25.0.5.1+2**,
Spring AI **2.1.0**, y MCP Java SDK **2.2.0**.

**Etapa 3 · Intermedia · Estimado 60–120 minutos**, excluyendo la configuración,
descargas y aprovisionamiento en la nube. Primero complete [Módulo 02 seguridad](../../02-Security/README.md),
[autenticación simple](../../03-GettingStarted/11-simple-auth/README.md),
y la [lección local de OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID es un proveedor de identidad. Emite tokens que un
servidor MCP configurado por separado puede validar; registrar una aplicación por sí sola no
protege un endpoint.

El flujo siguiente utiliza estos términos:

| Término | Significado |
| --- | --- |
| Emisor | El servidor de autorización que emitió un token |
| Audiencia | El recurso para el que está destinado el token |
| Alcance o rol | Un permiso solicitado u otorgado para una operación |
| JWT | Un JSON Web Token que contiene declaraciones firmadas como emisor y audiencia |
| OIDC | OpenID Connect, una capa de identidad construida sobre OAuth |
| SSRF | Falsificación de peticiones del lado del servidor, donde se induce a un servidor a obtener un destino no intencionado |
| PKCE | Proof Key for Code Exchange, que vincula un código de autorización con el cliente que lo solicitó |
| CIMD | Client ID Metadata Documents, una forma de publicar información de registro del cliente |
| DCR | Dynamic Client Registration, un mecanismo de registro en desuso en la especificación MCP actual |

## Objetivos de aprendizaje

- Distinguir clientes OAuth públicos y confidenciales de los servidores MCP.
- Planificar registros de Entra para un recurso MCP remoto.
- Validar audiencia, emisor, ámbitos y roles de aplicación en cada operación.
- Separar la autorización MCP de las credenciales de Foundry aguas abajo.
- Probar los límites de autorización locales antes de un despliegue dependiente de credenciales.

## Roles y flujo

El servidor MCP es un recurso protegido. El cliente MCP obtiene un token de acceso
para ese recurso. Entra ID es el proveedor externo de identidad y autorización
proveedor; el modelo no es ninguno de estos componentes.

Una aplicación de escritorio o de navegador suele ser un **cliente público**, ya sea que su
servidor MCP esté local o remoto. No puede almacenar de forma segura un secreto de cliente.
Un daemon con credenciales protegidas es un **cliente confidencial**. La
ubicación del servidor por sí sola no determina el tipo del cliente.

Para un cliente HTTP interactivo:

1. Lea el desafío 401 del servidor y los Metadatos de Recursos Protegidos de la RFC 9728.
2. Descubra el servidor de autorización seleccionado mediante metadatos OAuth/OIDC validados.
3. Use un cliente pre-registrado o CIMD cuando el proveedor lo soporte.
4. Solicite código de autorización más PKCE S256, con protección de estado y el
   indicador RFC 8707 `resource` para este recurso MCP.
5. Antes de canjear el código, compare cualquier authorization-response presente
   `iss` exactamente con el emisor registrado. Si los metadatos anuncian compatibilidad con el emisor
   soporte, rechace también una `iss` ausente.
6. Incluya el mismo indicador de recurso en la solicitud de token.
7. Envíe el token de acceso vinculado a la audiencia en cada solicitud HTTP de MCP.

No normalice el emisor de una respuesta de autorización antes de compararlo.
Almacene las credenciales bajo el servidor de autorización emisor, no solo bajo el
nombre para mostrar del servidor. DCR está obsoleto; si lo mantiene por compatibilidad,
utilice el `application_type` correcto y el registro vinculado al emisor.

Los registros de aplicaciones de Entra y los parámetros de token compatibles dependen de su
tenant y del flujo seleccionado. Valide la integración frente a la guía actual de
Entra y la orientación de MCP; no afirme conformidad con el protocolo solo porque un
token portador OAuth genérico funcione.

## Configure un recurso remoto deliberadamente

Registre una aplicación de recurso y exponga permisos delegados de ámbito estrecho
y/o roles de aplicación. Registre el cliente por separado con
el tipo público/confidencial apropiado y los URIs de redirección exactos. Use un
emisor de confianza específico del tenant a menos que haya implementado y
probado explícitamente una política de confianza multi-tenant.

El servidor de recursos debe validar la firma JWT frente a las claves de confianza del emisor,
el emisor, la audiencia esperada, las reclamaciones temporales y los ámbitos o roles
requeridos por cada herramienta. Aceptar cualquier token de un tenant conocido es
insuficiente. Almacene en caché las claves de forma segura y admita la rotación; no desactive la validación de firma
o la validación del tiempo de vida cuando falle la recuperación de metadatos.

Publique metadatos correctos del recurso protegido y un desafío útil a través de
su aplicación o gateway MCP. Un registro de aplicación de Entra por sí solo
no publica metadatos RFC 9728 para su endpoint MCP.

## Controles de transporte y aplicación

Sirva endpoints remotos por HTTPS. Para HTTP local, vincule a `127.0.0.1` y
valide Host y Origin contra listas de permitidos explícitas para mitigar el DNS
rebinding. Trate la obtención de metadatos OAuth/CIMD como un límite SSRF, incluidos
los controles de redirección y de re-resolución DNS.

No reenvíe un token entrante de Foundry o Graph a MCP, ni un token MCP
sin cambios a un recurso descendente. Obtenga una credencial descendente autorizada por separado.
Si actúa como proxy OAuth, aplique el consentimiento del usuario por cliente
antes del flujo ascendente; una cookie de consentimiento ascendente existente no es suficiente.

MCP es sin estado: los metadatos del cliente no son identidad. Cuando una aplicación almacena
estado entre solicitudes, vincule el acceso al solicitante validado y vuelva a verificar
la autorización en cada uso. La Etapa 5 [lista de verificación de seguridad](../mcp-security/README.md)
explora los manejadores y las solicitudes de múltiples viajes de ida y vuelta con más detalle.

## Practique el límite de autorización

Utilice el [saludo MCP protegido por OAuth](../mcp-oauth2-demo/README.md) para aprender metadatos,
tokens vinculados al recurso, la validación del emisor/audiencia y llamadas a herramientas modernas.
Su servidor de autorización en proceso es una implementación local máquina a máquina,
**no Entra ID**, y no implementa PKCE de navegador ni CIMD.

El [puente Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
usa `DefaultAzureCredential` para la conexión en la nube separada y un
cliente MCP moderno oficial para un subproceso local. Sus pruebas simulan Foundry
y ejercitan los límites de aprobación y limpieza sin credenciales.

El ejercicio local no cubre el inicio de sesión en vivo de Entra, el consentimiento del tenant, el descubrimiento externo
del servidor de autorización ni el despliegue en Azure. Estos requieren un
tenant y recursos configurados. Complete esas pruebas antes de describir una
implementación como protegida por Entra ID.

## Ejercicio

Documente su emisor previsto, URI/audiencia de recurso MCP, ámbitos delegados o
roles de aplicación, URI de redirección y tipo de cliente. Pruebe emisor incorrecto, audiencia incorrecta,
token expirado, ámbito faltante, metadatos cambiados y consentimiento denegado.
Nunca pegue tokens reales en el código fuente, notebooks, fixtures de prueba o texto de incidencias.

Para una verificación local, vuelva a consultar el comando `mvn clean verify` del ejemplo de OAuth.
Sus pruebas deberían terminar con `BUILD SUCCESS` y demostrar la autorización vinculada al recurso
sin un tenant de Entra. Si una verificación local falla, use el error de Maven
y los pasos de resolución de problemas de la lección de OAuth antes de continuar.

## Verifique su comprensión

¿Autoriza automáticamente cada herramienta MCP un token válido de su tenant?
No. El servidor también debe validar la audiencia prevista y comprobar los ámbitos
o roles requeridos para cada operación. El ejercicio local no verifica un
despliegue en vivo de Entra.

## Referencias

- [Autorización MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Mejores prácticas de seguridad MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Plataforma de identidad de Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Autenticación Foundry Entra](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Qué sigue

**Anterior:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Siguiente:** [pruebas de implementaciones MCP](../../03-GettingStarted/08-testing/README.md),
luego el despliegue.
Revise [integración del agente Foundry](../mcp-foundry-agent-integration/README.md)
en la Etapa 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->