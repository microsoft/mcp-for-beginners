# Autenticación empresarial en Python

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ejecuta la delegación de usuarios, la extensión de credenciales de cliente y la
autorización administrada por la empresa contra un IdP local, un servidor de autorización MCP local y dos
servidores MCP locales. Lee primero el [resumen de la lección](../../README.md).

> [!CAUTION]
> Estos son recursos didácticos, no código de producción. Firman tokens con
> claves ES256 desechables generadas en memoria, usan un reloj fijo y enrutan
> solicitudes "HTTP" mediante llamadas a funciones. No publican un JWKS, rotan
> claves, almacenan secretos de forma segura ni abren un socket. Usa tu proveedor de identidad y
> el soporte de OAuth del SDK de MCP en implementaciones reales.

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate` en su lugar.
La única versión fijada es MCP SDK 2.3.0. También instala PyJWT y `cryptography`, que
los recursos usan para firmar tokens. Para ejecutar las pruebas con pytest, instala también
`"pytest>=9.2.0,<10"`. El ejecutor `unittest` de la biblioteca estándar también funciona.

## Ejecutar

```powershell
python -W error demo.py
```

La demostración ejecuta ocho escenarios e imprime un informe JSON. El informe nunca
contiene un token. Compáralo con la
[salida esperada](../../README.md#expected-output).

Para volver a generar las transcripciones HTTP en `../../transcripts`, ejecuta:

```powershell
python -W error demo.py --write-transcripts
```

Una prueba compara las transcripciones guardadas con el resultado recién generado, así que vuelve a generarlas
cada vez que cambies un recurso.

## Verificar

```powershell
python -W error -m pytest -q
```

O, sin pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Se esperan 33 pruebas superadas. No necesitan red: una prueba desactiva los sockets y
ejecuta todos los escenarios. Cada prueba termina con una auditoría que comprueba cada token emitido o
aceptado según los límites tomados de la configuración, por lo que cualquier flujo que amplíe
el acceso hará fallar la prueba que lo ejecutó. Consulta
[Verificar el comportamiento](../../README.md#verify-the-behavior) para ver las pruebas asociadas
a cada criterio.

## Contenido de este directorio

| Archivo | Función |
| --- | --- |
| `idp.py` | IdP empresarial. Inicia sesión de usuarios y luego intercambia un token de ID por un ID-JAG (RFC 8693) según la política de grupos. |
| `authorization_server.py` | Servidor de autorización MCP con un emisor que incluye una ruta. Admite `authorization_code` con PKCE, `refresh_token`, `client_credentials` y la concesión de portador JWT para ID-JAG. Rechaza los tokens de actualización, salvo que se configure lo contrario. |
| `resource_server.py` | Capa HTTP del servidor MCP. Comprueba `typ`, `iss`, `aud`, el ámbito y los encabezados `Mcp-Method` y `Mcp-Name`, y sirve metadatos de recursos protegidos. |
| `discovery.py` | Construye URL de metadatos según el orden SEP-2351 y comprueba los metadatos `issuer`. |
| `client.py` | Los tres clientes: delegación de usuarios, servicio y agente EMA. También incluye la comprobación RFC 9207, la negociación de extensiones, la alternativa y las credenciales asociadas al emisor. |
| `world.py` | Conecta las partes en un único entorno en memoria, enruta solicitudes por host y ruta, y rechaza cualquier host que no controle. |
| `tokens.py` | Ayudantes didácticos para firmar y verificar JWT. |
| `wire.py` | Tipos sencillos de solicitud y respuesta con formato HTTP. |
| `asgi.py` | Un adaptador ASGI para que los proveedores OAuth del SDK de MCP puedan llamar a los recursos dentro del mismo proceso. |
| `demo.py` | Ejecuta los escenarios, imprime el informe y genera las transcripciones. |
| `test_enterprise_auth.py` | Las pruebas. |

## Probar una configuración distinta del recurso

`world.build_world()` acepta argumentos con nombre que cambian una cosa a la vez.
Por ejemplo, desactiva el perfil ID-JAG en los metadatos del servidor de autorización
y proporciona un cliente alternativo al agente EMA. Desde este directorio:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Salida esperada:

```text
200 ['fallback:authorization_code']
```

Sin `fallback=`, el agente genera `ExtensionUnavailable` antes de enviar
cualquier solicitud de token. Consulta `build_world` en `world.py` para ver las otras configuraciones, como
`metadata_location`, `issue_refresh_tokens`, `include_iss` y
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->