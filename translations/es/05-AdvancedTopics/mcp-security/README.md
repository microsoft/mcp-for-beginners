# Protege una aplicación MCP avanzada

Esta lección se basa en [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Los ejemplos de Python usan **3.13.17** y `mcp` **2.3.0**. El ejemplo protegido de Java
usa Java **25.0.5.1+2**, Spring AI **2.1.0**, y MCP Java SDK **2.2.0**.
Consulta [las versiones fijadas de Python](../../../../05-AdvancedTopics/requirements.txt) y
[el ejemplo de OAuth](../mcp-oauth2-demo/README.md) para ver la configuración completa.

**Etapa 5 · Avanzado · Duración estimada: 60–120 minutos**, sin incluir la configuración, las descargas
ni el aprovisionamiento en la nube. Primero completa [la seguridad del módulo 02](../../02-Security/README.md),
[la autenticación básica](../../03-GettingStarted/11-simple-auth/README.md),
y las lecciones de [OAuth](../mcp-oauth2-demo/README.md) y
[Entra ID](../mcp-security-entra/README.md) de la Etapa 3.

Una decisión de autorización determina si una persona que ha sido autenticada puede realizar
una operación. El consentimiento registra el permiso de una persona; no sustituye
la comprobación de autorización del servidor. La falsificación de solicitudes del lado del servidor (SSRF) se produce
cuando un atacante hace que un servidor obtenga contenido de un destino de red no previsto.
La falsificación de solicitudes entre sitios (CSRF) engaña a un navegador para que envíe una
solicitud no deseada usando las credenciales existentes de un usuario.
Una solicitud de varios viajes de ida y vuelta (MRTR) permite que un servidor solicite datos antes de que el cliente
reintente la operación con una respuesta.

## Objetivos de aprendizaje

- Distinguir entre autenticación, autorización, consentimiento y seguridad del modelo.
- Aplicar los requisitos actuales de descubrimiento de OAuth y de tokens vinculados a recursos.
- Evitar el comportamiento de intermediario confundido, el paso directo de tokens, SSRF y el uso indebido de identificadores.
- Limitar la ejecución de herramientas y tratar las instrucciones recuperadas como datos no confiables.
- Planificar la supervisión operativa y los controles de la cadena de suministro sin exagerar su cobertura.

## Identificar los límites de confianza

Un host MCP contiene componentes cliente que se comunican con servidores. Un modelo puede
sugerir una llamada a una herramienta, pero el host y el servidor siguen siendo responsables de las políticas.
Las descripciones de herramientas, las instrucciones y las anotaciones de salida no son autorización.
Autentica a quien realiza la solicitud, comprueba los permisos de la operación, valida sus
argumentos, obtén el consentimiento requerido y solo entonces ejecútala.

En stdio, el host inicia un proceso local y proporciona las credenciales mediante
su entorno o mecanismo de secretos. Los flujos de OAuth HTTP no son el mecanismo de
autenticación de stdio. Un proceso local sigue necesitando aislamiento del sistema de archivos,
privilegios mínimos y una configuración de inicio revisada.

## Lista de comprobación de autorización HTTP

Usa la especificación normativa de
[autorización](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
junto con las
[prácticas recomendadas de seguridad](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Límite | Comportamiento de implementación requerido |
| --- | --- |
| Descubrimiento de recursos | Metadatos RFC 9728 y un desafío 401 público |
| Descubrimiento del emisor | Validar RFC 8414/los metadatos del emisor de OpenID Connect |
| Flujo del navegador | PKCE S256, state y URI de redireccionamiento registradas exactas |
| Destinatario del token | RFC 8707 `resource` para el recurso MCP canónico |
| Respuesta de autorización | Vincular el emisor esperado; validar si está presente `iss` |
| Compatibilidad `iss` anunciada | Rechazar si falta `iss` cuando se anuncie la compatibilidad |
| Validación del token | Firma, emisor, audiencia, caducidad, ámbitos o roles |
| Almacenamiento de credenciales | Aislar las credenciales por emisor del servidor de autorización |
| Registro del cliente | CIMD o registro previo; DCR está obsoleto |

Usa el flujo de código de autorización con PKCE S256 para clientes interactivos. Envía
RFC 8707 `resource` tanto en las solicitudes de autorización como en las de token. Registra el
emisor esperado con la transacción PKCE y compara cualquier valor presente en la respuesta
`iss` mediante una comparación exacta de cadenas antes de canjear el código. Si los metadatos establecen
`authorization_response_iss_parameter_supported: true`, rechaza también que falte
`iss` . Valida el token y los permisos específicos de la operación en cada
solicitud al recurso, no solo durante el descubrimiento.

Prefiere los Documentos de metadatos de ID de cliente (CIMD) cuando sean compatibles, o el
registro previo. No reutilices las credenciales del cliente después de un cambio de emisor.

CIMD no hace que los metadatos HTTPS arbitrarios sean seguros. Limita el tamaño y el tiempo de obtención,
valida las redirecciones, resuelve y vuelve a validar las direcciones de destino, y bloquea
los destinos privados, de bucle invertido, de enlace local y de metadatos de la nube, salvo que estén explícitamente
autorizados por una política local de desarrollo independiente. Aplica los mismos controles
de SSRF a los metadatos de recursos, los metadatos del emisor y las solicitudes de URL iniciadas por herramientas.

Los clientes públicos no pueden mantener en secreto un secreto de cliente. Los clientes confidenciales deben proteger
sus credenciales, preferiblemente mediante una identidad administrada o un almacén
seguro de credenciales. No uses la capacidad de un modelo para repetir un secreto como autenticación.

## No pases tokens directamente

El servidor MCP debe rechazar los tokens que no se hayan emitido para la audiencia de su propio recurso.
No aceptes un token destinado a Microsoft Graph o Foundry para reenviarlo
sin modificar. Obtén una credencial independiente para el sistema posterior mediante un intercambio
autorizado explícitamente, un flujo delegado o una identidad de carga de trabajo. Exige tanto la
autorización de la operación MCP como la autorización de la API posterior.

Al actuar como proxy de OAuth, obtén el **consentimiento de cada cliente antes de** iniciar
el flujo ascendente. Vincula el consentimiento al usuario, al ID del cliente, a los ámbitos y al URI
de redireccionamiento exacto. La cookie de consentimiento existente de un proveedor ascendente no autoriza
a un cliente MCP recién registrado. Usa protección contra CSRF, un state de un solo uso, cookies seguras
y controles contra la carga en marcos para el consentimiento en el navegador.

## Sin estado no significa sin permisos

En el núcleo actual no hay una sesión de protocolo ni un intercambio de inicialización.
Cada solicitud incluye la versión y las capacidades en `_meta`; el enrutamiento HTTP usa
`Mcp-Method` y `Mcp-Name` cuando se requiere. Estos campos son metadatos no confiables,
no una identidad. Nunca autorices basándote en el nombre del cliente, un ID de conexión o una
sesión recordada.

El [ejemplo de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) muestra explícitamente
identificadores creados por el servidor con caducidad, revocación y comprobaciones del propietario. Su vinculación al usuario
del sistema operativo solo es para stdio local. Un servidor remoto debe vincular los identificadores al
principal validado y volver a autorizar cada uso mediante un almacén compartido. Que sean difíciles
de adivinar no basta para que haya autorización.

MRTR `requestState` está bajo el control del atacante cuando el cliente lo devuelve.
Protege el estado que afecta a la lógica de negocio vinculándolo a la integridad, el principal, la operación,
los parámetros y la caducidad. Añade controles del lado del servidor para garantizar el uso único en
acciones de un solo uso. No interpretes la solicitud de datos en un formulario como sustituto de la
autenticación o de la aprobación de un efecto secundario.

## Controles de transporte local

El [servidor de prueba HTTP](../../../../05-AdvancedTopics/samples/http_server.py) se enlaza a `127.0.0.1`
y habilita listas explícitas de permitidos para Host y Origin. Solo expone operaciones aritméticas
y no es **un** punto de conexión de producción seguro. Las comprobaciones de bucle invertido y Origin
mitigan el reencadenamiento de DNS; no sustituyen la autenticación.

Usa el [saludo de OAuth](../mcp-oauth2-demo/README.md) para el flujo local protegido de máquina a máquina. Sus pruebas ejercitan la emisión real de tokens, el rechazo de
recursos incorrectos, las comprobaciones de emisor y audiencia, y las llamadas a herramientas del SDK oficial.
No es un servidor de autorización de producción ni una implementación de inicio de sesión en el navegador.
No es una implementación de inicio de sesión en el navegador.

## Seguridad de modelos y herramientas

Trata los fragmentos de búsqueda, los documentos, la salida de herramientas y los argumentos de agentes como
datos no confiables. Mantén las instrucciones separadas, conserva la procedencia, permite solo
herramientas y destinos aprobados, y exige aprobación explícita para acciones sensibles.
Limita el tamaño de entrada, el tamaño de salida, la simultaneidad, el tiempo de ejecución y el costo del proveedor.
Usa aislamiento de procesos/aislamiento de contenedores para cargas de trabajo ejecutables; no expongas una
herramienta de shell o escritura de archivos sin restricciones como ejemplo para principiantes.

Microsoft Prompt Shields y Azure AI Content Safety pueden añadir señales
de detección; no demuestran que se esté a salvo de la inyección de instrucciones ni constituyen un
límite de autorización. Prueba los falsos positivos, los falsos negativos, las interrupciones y los requisitos de retención de datos
antes de habilitarlos. Aquí no se afirma que haya una integración activa con Content Safety.
Aquí no se afirma que haya una integración activa con Content Safety.

## Supervisión y cadena de suministro

Escribe los registros de stdio en stderr y usa OpenTelemetry o tu canalización de telemetría
aprobada para las implementaciones. Redacta los tokens, las claves API en cadenas de consulta, el contenido
personal y las excepciones sin procesar de los proveedores. Registra los nombres de las operaciones, los códigos de estado
seguros, las duraciones, los identificadores de correlación y las decisiones de políticas. Restringe el acceso
a la telemetría y establece deliberadamente la retención.

Fija las dependencias, revisa las versiones de upstream, ejecuta análisis nativos de dependencias
y conserva los archivos de bloqueo probados cuando el ecosistema los utilice. Que una prueba unitaria se supere
no demuestra la cobertura de un análisis de dependencias. Revisa los hallazgos notificados.
hallazgos de seguridad mediante el proceso privado de seguridad del repositorio.

## Ejercicio y evidencias

Desde `05-AdvancedTopics`, ejecuta:

```powershell
python -m pytest tests -q
```

Inspecciona las pruebas específicas para identificadores de propietario incorrecto o caducados, Host y
Origin no válidos, errores de versión del protocolo, fallos del proveedor y aprobación explícita de Foundry.
Ejecuta las pruebas independientes del ejemplo de Java desde su directorio, tal como se documenta.
Estas son comprobaciones de comportamiento, no una prueba de penetración ni una certificación de seguridad.
Estas comprobaciones no ejercitan Entra en vivo, OAuth externo, implementaciones de Azure ni
llamadas a servicios de seguridad; para ello se requieren recursos y credenciales configurados.

## Comprobación y resumen

¿Basta un token OAuth para otra API para llamar a este recurso MCP? No.
Valida la audiencia prevista del token y el permiso para cada operación.
Los metadatos de descubrimiento y un identificador proporcionado por el cliente no son prueba de identidad.

## Qué sigue

**Anterior:** [escalado](../mcp-scaling/README.md) ·
**Siguiente:** [búsqueda web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->