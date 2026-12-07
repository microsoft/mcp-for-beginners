# Verificar tokens de acceso OAuth con ámbitos

Esta lección se basa en la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta un servidor MCP local que acepte tokens con ámbitos de un emisor de confianza.

## Qué aprenderás

Verifica la firma y las declaraciones de un token, y exige un ámbito específico.

## Requisitos previos

Usa CPython **3.13.17**, **mcp==2.3.0** y **PyJWT==2.15.1**.
Necesitas un emisor de confianza que pueda emitir un token de acceso para este recurso local.
Para conocer la terminología JWT, RS256 y JWKS, consulta el
[laboratorio de JWT](../../code/jwt-lab/python/README.md).

## Configurar y ejecutar

Desde este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

En macOS o Linux, usa `source .venv/bin/activate` y
`[ -e .env ] || cp .env.example .env`. El paso de copia conserva los archivos
`.env` existentes.
Configura `OAUTH_ISSUER`, `OAUTH_JWKS_URL` y `MCP_RESOURCE` para tu servidor de autorización de confianza
y el punto de conexión local. El recurso debe ser
`http://127.0.0.1:8000/mcp` para este comando de inicio.
Obtén un token de acceso con ese recurso/audiencia y el ámbito exacto
`Admin.Write`; configura `MCP_ACCESS_TOKEN`. El verificador requiere `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id` y una cadena `scope` delimitada por espacios.
Mantén la configuración del emisor coherente con la URL exacta del emisor del token.
Usa HTTPS para el emisor y JWKS fuera del desarrollo local.

```powershell
python server.py
```

En otra terminal con el mismo entorno, ejecuta `python client.py`.
El resultado contiene la hora actual con un desfase UTC de `+00:00`.
Nunca confirmes `.env`. `util.py` verifica tokens; ya no genera
tokens ni escribe credenciales en `.env`.

## Qué aprendes y verificas

El servidor valida las firmas RS256 mediante la URL JWKS configurada,
el emisor, la audiencia, la caducidad, las declaraciones de identidad y la pertenencia al ámbito exacto.
SDK `AuthSettings(validate_token_resource=True)` añade la vinculación de recursos.
El SDK proporciona metadatos de recursos protegidos RFC 9728 y desafíos 401;
RFC 8707 vincula los tokens emitidos a este recurso.
El servidor no reenvía tokens de acceso a otro servicio.

La [etapa básica](../../code/basic/python/README.md) comparte este verificador, pero
requiere `mcp:read`; esta etapa demuestra una política de autorización diferente.
El [laboratorio de JWT](../../code/jwt-lab/python/README.md) explica las firmas, no
la emisión de OAuth. Ninguna de las dos etapas sustituye a un servidor de autorización real.

Ejecuta las [pruebas compartidas de Python](../../../tests/python/README.md) desde la
raíz del repositorio. Prueban un receptor HTTP real y un emisor JWKS exclusivo para pruebas,
encabezados bearer malformados, firmas no válidas, fallos de emisor/audiencia/caducidad,
comprobaciones de ámbito exacto, metadatos, marcas de tiempo UTC y comprobaciones de Host/Origin.
Estas pruebas sin conexión no verifican la integración con un emisor externo ni el inicio de sesión
interactivo/PKCE; eso requiere un servidor de autorización configurado aparte.

Patrón de origen: [autorización del SDK oficial](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Comprueba lo que has entendido

¿Este servidor emite tokens? No. Valida los tokens de acceso de un servidor de
autorización configurado.

## Solución de problemas

Si el cliente no puede conectarse, comprueba que el servidor se esté ejecutando en el puerto 8000.
Si recibes un error 401 o 403, confirma que el emisor, la audiencia, la caducidad y el ámbito
`Admin.Write` del token coincidan con la configuración. No compartas el token ni los registros que lo contengan.


## Resumen

El servidor valida los tokens proporcionados por el emisor y exige el ámbito requerido.

## Qué sigue

Continúa con [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->