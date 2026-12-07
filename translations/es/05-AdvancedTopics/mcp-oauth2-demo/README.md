# Saludo MCP protegido por OAuth

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Usa Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
y MCP Java SDK 2.2.0. Encuentra la versión de Spring Boot en [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Etapa 3 · Intermedio · Duración estimada: 60–120 minutos**, sin contar la configuración,
las descargas ni el aprovisionamiento en la nube. Completa primero [Seguridad del módulo 02](../../02-Security/README.md)
y [autenticación simple](../../03-GettingStarted/11-simple-auth/README.md).

OAuth permite que un cliente obtenga un token de acceso para un recurso protegido. Aquí el
recurso es el endpoint MCP, y la audiencia del token identifica ese
endpoint. Este ejemplo usa la concesión de credenciales del cliente para un programa que actúa
en nombre propio; no demuestra el inicio de sesión de un usuario.
El token de acceso es un JSON Web Token (JWT): un conjunto firmado de claims, incluidos
el emisor, la audiencia prevista y los permisos. Un ámbito nombra un permiso
solicitado por el cliente.

El **emisor** es el servidor de autorización que emite el token. Un
**token de portador** lo presenta un cliente para acceder al recurso previsto,
así que mantenlo en secreto. Los metadatos del recurso protegido indican al cliente qué
recurso está protegido y dónde encontrar su servidor de autorización.

> [!WARNING]
> Este es un ejemplo didáctico local de comunicación entre máquinas, no un proveedor de identidad
> para producción. Los clientes y tokens se almacenan en memoria, y las claves de firma cambian
> al iniciarse. Nunca despliegues un secreto de cliente compartido o bajo control de versiones.

## Lo que aprenderás

- Emitir un token de acceso con la concesión de credenciales del cliente de OAuth.
- Descubrir los metadatos del recurso protegido mediante RFC 9728.
- Solicitar un token para el recurso MCP usando el parámetro `resource` de RFC 8707.
- Validar el emisor, la audiencia y el ámbito `mcp.access` del JWT en las solicitudes MCP.
- Llamar a una herramienta MCP real usando el SDK oficial y autenticación de portador.

La herramienta MCP `hello` está disponible en `/mcp`. No hay sesión ni negociación
de inicio. El SDK proporciona metadatos por solicitud y encabezados HTTP.

## Configuración

Abre PowerShell en `05-AdvancedTopics\mcp-oauth2-demo`. Establece
`OAUTH_CLIENT_SECRET` con un valor local único, sin incluirlo en los archivos de código fuente
ni en el historial del shell. Introduce el valor cuando se te solicite:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` enumera la configuración;
Spring Boot no carga automáticamente archivos `.env`.

```powershell
mvn clean verify
```

Las pruebas proporcionan un secreto local efímero, inician un puerto local aleatorio, obtienen
un token y usan el SDK oficial para descubrir y llamar a la herramienta de saludo.
No se usan credenciales de Azure ni proveedores de autorización externos.
La compilación debería terminar con `BUILD SUCCESS`. Si no se encuentra Maven o Java,
instala las versiones indicadas arriba y vuelve a abrir la terminal; si la compilación falla,
lee el primer error de Maven en lugar de continuar con el comando del servidor.

## Ejecución local

Desde este directorio, con `OAUTH_CLIENT_SECRET` establecido:

```powershell
mvn spring-boot:run
```

El servicio se enlaza a `127.0.0.1:8081`. El transporte MCP solo permite encabezados Host
y Origin de loopback. Si falta un token de portador, se devuelve 401 con un desafío
`WWW-Authenticate` que enlaza a los metadatos del recurso protegido:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

En otra terminal de PowerShell, establece el mismo `OAUTH_CLIENT_SECRET` local,
y luego solicita un token sin escribirlo en un archivo:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

El servidor de autorización rechaza los indicadores de recurso ausentes o diferentes.
El servidor de recursos solo acepta JWT firmados con la clave de esta demostración, que tengan el
emisor configurado, el recurso MCP como audiencia y el ámbito requerido.

`OAuthMcpProtocolTest.java` muestra cómo adjuntar el token a cada solicitud
del SDK oficial:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Llama a `client.discover()`, `client.tools().list()` y luego
`client.tool("hello").arguments(Map.of()).call()`. El saludo es
`Hello from MCP OAuth2 Demo!`; el resultado de la herramienta tiene `resultType: "complete"`.
Los recursos y las indicaciones están vacíos.

Con el mismo `$token` en memoria, comprueba el saludo a través de Inspector:
Este paso opcional requiere Node.js **26.14.0** y acceso a la red para obtener
el paquete de Inspector especificado.

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Indica explícitamente la era del protocolo y mantén el token fuera de los archivos y del
control de versiones. `--stored-auth-only` evita un inicio de sesión interactivo inesperado; este
comando proporciona directamente el token de portador en lugar de usar OAuth en el navegador.
Espera `Hello from MCP OAuth2 Demo!` en un resultado de herramienta completado. Si recibes un
401, comprueba que el servidor esté en ejecución, que ambas terminales usen el mismo secreto
y que el token se haya solicitado para `http://127.0.0.1:8081/mcp`. Detén el servidor
con Ctrl+C cuando termines.

## Comprueba tu comprensión

¿Por qué no basta aquí un token de acceso para otra API? El servidor
comprueba la audiencia del token frente a su propio recurso MCP. El ejemplo local
valida ese límite; no establece un servicio de identidad para producción.

## Contenedor

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

El contenedor usa Java 25. El puerto publicado en el host sigue limitado a loopback.
La ejecución del contenedor es independiente de las pruebas de Maven. Ejecútala en la terminal
donde `OAUTH_CLIENT_SECRET` siga establecido y detenla con Ctrl+C.

Después del ejercicio local o del ejercicio opcional con contenedor, borra las variables y la
configuración del entorno en cada terminal de PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Producción e inicio de sesión interactivo

Usa un servidor de autorización OAuth 2.1 externo para clientes interactivos, con
código de autorización más PKCE, comprobaciones del emisor, claves persistentes, tokens
de corta duración vinculados al recurso y credenciales administradas. La concesión de credenciales
del cliente de este ejemplo no implementa el inicio de sesión en el navegador, PKCE, CIMD ni DCR.
El Registro Dinámico de Clientes (DCR) registra un cliente con un servidor de autorización.
Esta demostración no transfiere al servidor MCP los tokens del proveedor del modelo.
PKCE vincula un código de autorización con el cliente que lo solicitó; su método S256
deriva un desafío mediante la función hash SHA-256. CIMD
(Documentos de metadatos de ID de cliente) describe un cliente mediante metadatos publicados.
La [lección sobre Entra](../mcp-security-entra/README.md) explica el flujo interactivo
con más detalle.

Si cambias la dirección local, configura `DEMO_OAUTH_ISSUER` y
`DEMO_OAUTH_RESOURCE` de forma coherente con la solicitud del token y los metadatos, y
revisa las listas de permitidos HTTP. No expongas este servidor de autorización dentro del proceso
como un servicio de producción. Los flujos de validación con Entra ID en vivo, proveedores externos,
despliegue en Azure y contenedores siguen siendo independientes y requieren credenciales.

Consulta los [requisitos de autorización actuales](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Qué sigue

**Anterior:** [autenticación simple](../../03-GettingStarted/11-simple-auth/README.md) ·
**Siguiente:** [Microsoft Entra ID y autorización MCP](../mcp-security-entra/README.md).
El [diseño de despliegue en Azure](./apimoauth.md) es una revisión avanzada opcional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->