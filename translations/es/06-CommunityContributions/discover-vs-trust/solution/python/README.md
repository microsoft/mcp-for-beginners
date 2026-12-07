# Descubrir no es lo mismo que confiar en Python

> Esta lección tiene como objetivo [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valida el listado de un registro local, fija las definiciones de herramientas que una persona aprobó
y conserva la salida de las herramientas como datos entrecomillados. Lee primero el [resumen del laboratorio](../../README.md).


## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate`. El único
pin es MCP SDK 2.3.0. La comprobación del esquema usa `jsonschema`, que el SDK
ya instala.

## Ejecutar

```powershell
python -W error client.py
```

El cliente valida los tres listados de `fixtures`, inicia `server.py` mediante
stdio tres veces e imprime un informe JSON. Compáralo con la
[salida esperada](../../README.md#run-the-lab).

El módulo optativo es Beta y no es obligatorio. Cada ejecución inicia el recurso de prueba en un puerto
`127.0.0.1` libre y, luego, lo detiene:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Archivos

| Archivo | Propósito |
| --- | --- |
| `trust_gate.py` | Validación del listado, conciliación de paquetes, lista de permitidos asociada al origen, hash de definiciones, control de herramientas y salida entrecomillada |
| `server.py` | El recurso de prueba `MCPServer`. Ejecútalo con `--variant trusted` o `--variant changed` mediante stdio. Para el módulo optativo, `loopback_http` lo sirve en `127.0.0.1` con un Catálogo de IA y una Ficha de Servidor. |
| `client.py` | El recorrido de tres ejecuciones |
| `server_card.py` | Obtención, validación y comparación de la ficha del módulo optativo Beta con `server/discover` |
| `server_card_elective.py` | Ejecuta el módulo optativo para una variante de ficha |
| `skill_gate.py` | El control del lado del host del módulo optativo Skills: comprobaciones del manifiesto, aprobaciones vinculadas al origen, lecturas verificadas bajo demanda y permisos `allowed-tools` |
| `fixtures/skills.json` | Tres instantáneas `skills/list` registradas: confiable, con un archivo agregado y con una descripción modificada |
| `test_discover_vs_trust.py` | Las 37 pruebas sin conexión |
| `fixtures/` | Un listado válido, uno no válido, uno con espacio de nombres incorrecto y metadatos de paquete locales con su marcador `mcp-name` |
| `schema/` | Los esquemas fijados del registro y de la Ficha de Servidor, sus licencias y [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) con URL, confirmaciones y hashes SHA-256 |

## Verificar

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Se esperan 37 pruebas aprobadas. También puedes ejecutarlas con
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Las pruebas no usan la red más allá de `127.0.0.1` ni requieren credenciales, y el recurso de prueba
nunca escribe en ningún sitio. La mayoría se conecta a un servidor en proceso. Las pruebas del módulo optativo
inician el recurso HTTP de prueba en un puerto de bucle invertido libre, y las pruebas del script documentado
ejecutan `client.py` y `server_card_elective.py` como subprocesos con
las advertencias tratadas como errores.

| Clase de prueba | Qué demuestra |
| --- | --- |
| `ListingTests` | El listado válido pasa. El listado no válido no supera el esquema fijado, y el listado con espacio de nombres incorrecto falla en cuanto a espacio de nombres y propiedad. Se rechazan los espacios de nombres parecidos, las discrepancias de paquetes, los marcadores npm u OCI incorrectos, los rangos de versiones y los bytes de esquema modificados. |
| `DiscoveryIsNotPermissionTests` | Una herramienta descubierta no se puede invocar hasta que esté en la lista de permitidos. `readOnlyHint` no otorga aprobación. La aprobación depende del origen configurado, no de `serverInfo`. |
| `ToolPoisoningTests` | Una definición sin cambios pasa. Una descripción modificada, una herramienta nueva o un cambio solo en las anotaciones se bloquean hasta que una persona los apruebe. La salida modificada y el texto inyectado permanecen como datos entrecomillados con su origen. |
| `ServerCardElectiveTests` | Módulo optativo Beta: una ficha precisa coincide con `server/discover` y no concede nada; una ficha divergente no prevalece sobre `server/discover`; una ficha no válida no supera el esquema; se rechaza HTTP simple fuera del bucle invertido, y una entrada del catálogo requiere exactamente uno de `url` o `data`. |
| `DocumentedScriptsTests` | Ambos scripts se ejecutan con `-W error`, no escriben nada en stderr e imprimen los resultados clave. |

Vuelve al [resumen del laboratorio](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->