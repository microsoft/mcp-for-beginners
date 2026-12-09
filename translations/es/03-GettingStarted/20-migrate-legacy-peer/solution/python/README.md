# Migrar un par de noviembre en Python

> Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sondea pares MCP antiguos y nuevos congelados, recurre a 2025-11-25 solo cuando lo permites
y demuestra en el tráfico qué revisión se ejecutó. Lee primero el
[resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, activa el entorno con `source .venv/bin/activate`. La única
versión fijada es MCP SDK 2.3.0. Las pruebas también usan `jsonschema`, del que el SDK ya
depende. Para ejecutarlas con pytest, instala también `"pytest>=9.2.0,<10"`.

## Contenido de esta carpeta

| Archivo | Función |
| --- | --- |
| `modern_peer.py` | El servidor migrado. `MCPServer` de SDK 2.3.0 sirve 2026-07-28 y sigue aceptando un protocolo de enlace `initialize`. |
| `legacy_peer.py` | Un servidor congelado de 2025-11-25. `--discover-error` determina cómo responde a `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result` o `silent`. |
| `broken_peer.py` | Un par que nunca responde (`--mode silent`) o escribe contenido que no es JSON (`--mode garbage`). |
| `auth_error_peer.py` | Un par estricto de 2026-07-28 que rechaza llamadas con -32010, a menos que se establezca `WEATHER_TOKEN=let-me-in`. `--guard-discover` también rechaza el sondeo. |
| `http_peer.py` | Un par local Streamable HTTP que responde al sondeo con 401, 403 o un 400 vacío. Solo para pruebas. |
| `frozen_wire.py` | Funciones auxiliares JSON-RPC de la biblioteca estándar para los pares congelados. No importan el SDK, así que una actualización no puede cambiar sus bytes. |
| `probe_client.py` | El cliente: un transporte que registra la actividad, la política de respaldo y `prove_revision`. |
| `observe_learn.py` | Observación `--live` opcional y explícita del endpoint público de Learn: descubrimiento o una lista de catálogo heredado seleccionada independientemente, nunca una llamada a una herramienta. |
| `traces/*.jsonl` | Trazas guardadas de antes, después y del respaldo. |
| `test_migration.py` | 25 pruebas sin conexión, incluida la interpretación de evidencia remota fechada. |

## Ejecución

Prueba cada par. El tiempo de espera predeterminado del sondeo es de 10 segundos, porque un
`MCPServer` puede tardar unos segundos en iniciarse en frío.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Salida esperada, en orden:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Los comandos segundo y cuarto terminan con el código 1. Añade `--trace my-run.jsonl` a
cualquier comando para conservar su traza JSON Lines.

Para volver a generar las trazas guardadas, ejecuta `python -W error probe_client.py --record-traces`.
La salida es estable byte por byte, por lo que `git diff traces` queda vacío, a menos que el SDK o un
par cambie lo que se transmite por la conexión.

La [observación remota](../../remote-observations/README.md) opcional compara
los pares congelados con un endpoint público fechado. Sus comandos de red requieren
`--live`; ninguna de las pruebas que aparecen a continuación se comunica con ese servicio.

## Verificación

```powershell
python -W error -m unittest -v test_migration
```

O, si tienes pytest instalado, `python -m pytest -q`. Espera
`Ran 25 tests` y `OK`. La
suite tarda entre 20 y 60 segundos, principalmente por el inicio de los procesos pares. Cada par
se ejecuta localmente, así que no necesita conexión de red. Las pruebas que esperan a un par
silencioso usan un tiempo de espera de 0.5 segundos que se pasa a la prueba; no hay pausas.

| Prueba | Qué demuestra |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Un `DiscoverResult` selecciona 2026-07-28, y la única solicitud antes de usar herramientas es `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Un `-32022` reconocido con `data.supported` reintenta una vez con una versión mutuamente compatible y nunca envía `initialize`. Se ejecuta contra el par del SDK y el par estricto. |
| `test_no_mutual_version_never_falls_back` | (b) Un `-32022` sin una versión mutuamente compatible genera `NoMutualVersionError`, no un respaldo. |
| `test_other_modern_errors_never_fall_back` | `-32020` y `-32021` demuestran que el par es moderno, por lo que nunca activan un respaldo. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 y un resultado que no es de descubrimiento activan el respaldo, así que este no depende de un único código de error. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Si no hay respuesta dentro del tiempo de espera inyectado, se activa el respaldo cuando está permitido y se rechaza en caso contrario. |
| `test_dead_peer_fails_within_the_bound` | Un par que no responde ni al sondeo ni a `initialize` falla dentro del límite, y la traza queda sin verificar. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Una degradación silenciosa falla: un cliente que requiere 2026-07-28 genera `DowngradeRefusedError`, y `require_modern` genera `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` no envía ningún sondeo. El par antiguo ejecuta `tools/call`, el SDK luego rechaza la respuesta y el verificador de trazas lo detecta. |
| `test_permission_error_on_the_probe_never_falls_back` | Un error de permisos -32010 en el sondeo nunca activa `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Una llamada rechazada es un fallo en la era moderna, no un motivo para degradar. Con el token, la misma llamada tiene éxito. |
| `test_http_401_and_403_never_trigger_downgrade` | Los errores HTTP 401 y 403 en el sondeo generan `PermissionDeniedError` incluso cuando se permite la versión heredada. |
| `test_http_empty_400_falls_back_only_when_allowed` | Un 400 HTTP vacío es evidencia de compatibilidad heredada, así que solo activa el respaldo cuando está permitido. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documenta por qué la política del laboratorio es más estricta: SDK 2.3.0 `mode="auto"` degrada ante un 401 sin más. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` valida contra el `outputSchema` anunciado. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Caso negativo. El contenido que infringe el esquema se rechaza en ambas eras. |
| `test_unsupported_feature_is_reported_not_failed` | Si falta una capacidad o una herramienta, se informa como `unsupported` y no se envía nada. |
| `test_committed_traces_prove_old_and_new` | Las trazas guardadas demuestran 2025-11-25 (antes), 2026-07-28 (después) y un respaldo intencional. |
| `test_fresh_captures_match_the_committed_traces` | Una captura reciente coincide con la traza guardada, así que un cambio silencioso en lo que se transmite por la conexión hace fallar CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` en un parámetro `float` genera `InvalidSignature` al registrar la herramienta. |
| `test_observer_refuses_legacy_without_sending_initialize` | Una observación moderna fallida nunca inicia silenciosamente un protocolo de enlace heredado. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Una habilitación explícita independiente para la versión heredada registra la revisión negociada y enumera una página del catálogo sin ejecutar herramientas. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Los errores HTTP 401 y 403 siguen siendo errores, no observaciones de compatibilidad exitosas. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Omitir `--live` provoca un fallo antes de cualquier conexión de red o archivo de salida. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Las capturas fechadas de Learn no pueden superar la verificación de evidencia de tráfico de julio. |

Para comprobar la compilación de la carpeta, ejecuta `python -m compileall -q .`.

Vuelve al [resumen de la lección](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->