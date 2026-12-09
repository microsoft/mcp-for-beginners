# Proteger un punto de conexión MCP

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Conecta un cliente MCP local a un servidor protegido por un token proporcionado por un emisor.

## Qué aprenderás

Configurarás la verificación de tokens y distinguirás entre la autenticación y la emisión de tokens.

## Requisitos previos

Usa CPython **3.13.17**, **mcp==2.3.0** y **PyJWT==2.15.1**.
Necesitas un emisor de confianza que pueda emitir un token de acceso para este recurso local.
Para conocer la terminología de JWT, RS256 y JWKS, consulta el [laboratorio de JWT](../../jwt-lab/python/README.md).

## Configurar y ejecutar

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

En macOS o Linux, usa `source .venv/bin/activate` y
`[ -e .env ] || cp .env.example .env`. El paso de copia conserva un archivo
`.env` existente.
Configura `OAUTH_ISSUER` y `OAUTH_JWKS_URL` con tu emisor de confianza y la URL de su conjunto de
claves públicas, y configura
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Obtén un token de acceso RS256 de ese emisor cuyo público/recurso sea igual
a `MCP_RESOURCE` y cuyo ámbito exacto sea `mcp:read`. Guárdalo en `MCP_ACCESS_TOKEN`.
Usa HTTPS para el emisor y JWKS fuera del entorno de desarrollo local.

```powershell
python server.py
```

Ejecuta `python client.py` en una segunda terminal usando el mismo entorno.
El cliente detecta el servidor moderno y llama a `get_time`, que devuelve
una marca de tiempo UTC con zona horaria. Nunca incluyas `.env` en el control de versiones ni uses una clave API de un proveedor como
token de acceso MCP.

## Qué aprenderás

`TokenVerifier` y `AuthSettings` del SDK oficial aplican la autenticación,
los ámbitos exactos y la vinculación del recurso. Esta etapa usa el
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py) compartido, que comprueba las firmas RS256
contra JWKS, el emisor, el público, las declaraciones de identidad requeridas y
el vencimiento. La etapa de solución requiere `Admin.Write` en lugar de `mcp:read`.
No queda ningún token fijo ni middleware personalizado para analizar encabezados.

El SDK publica `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Las llamadas no autenticadas reciben 401 con `WWW-Authenticate` y un puntero a los
metadatos. Los tokens válidos sin el ámbito requerido reciben 403.
Solicitar un token para el recurso exacto cumple con RFC 8707.
Este ejemplo consume un token existente; no demuestra el inicio de sesión
interactivo, el consentimiento ni PKCE.

Ejecuta las [pruebas compartidas de Python](../../../../tests/python/README.md) desde la raíz del
repositorio. Usan un emisor JWKS local solo para pruebas, con firmas RSA
reales, no un verificador que omite las comprobaciones. La integración con un emisor externo requiere
credenciales y un emisor de confianza.

Patrón de referencia: [autorización del SDK oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Comprueba lo que has aprendido

¿Este ejemplo emite tokens de acceso? No. Valida tokens de un emisor de
confianza.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor esté ejecutándose en el puerto 8000.
Si recibes un 401 o 403, confirma que el emisor, el público, el vencimiento y el ámbito `mcp:read`
del token coincidan con la configuración. No compartas el token ni registros que lo contengan.

## Resumen

El servidor valida un token proporcionado por un emisor antes de atender la solicitud.

## Qué sigue

Continúa con la [solución de autenticación](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->