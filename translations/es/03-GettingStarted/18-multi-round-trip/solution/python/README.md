# Entrada de múltiples intercambios en Python

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende a devolver `input_required`, proteger el estado, obtener una decisión del usuario y
volver a intentarlo con un eco exacto del estado. Lee los
[límites de identidad y reproducción de la lección](../../README.md#protect-continuation-state).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, activa el entorno con `source .venv/bin/activate` en su lugar.
Las versiones fijadas son MCP SDK 2.3.0, Uvicorn 0.54.0 y httpx2 2.17.0.
La versión mínima compatible del SDK es 2.0.0; este ejemplo usa el objetivo más reciente del repositorio.

## Ejecutar

```powershell
python -W error client.py
```

Espera `input_required: original request has ended`. Escribe `brief` cuando
se te solicite y luego espera `complete: brief note about MCP`. Repite con `decline`
o `cancel`; no esperes ninguna nota. El cliente nunca proporciona consentimiento automáticamente.

Para HTTP, mantén este servidor en ejecución:

```powershell
python -W error server.py --http
```

En otra terminal con el mismo entorno:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

La interacción es la misma. Detén el servidor con Ctrl+C.

## Ejecutar el laboratorio en modo URL

`url_server.py` expone `demo_forecast`, que recopila una clave API ficticia en
su propia página de loopback. `url_client.py` muestra la URL exacta, pregunta antes de
abrir un navegador, nunca obtiene la URL por sí mismo y vuelve a intentar la llamada original
para obtener el resultado. Lee primero el
[recorrido de la lección](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

Escribe `open`, inicia sesión en la página como `local-process`, introduce una clave como
`demo-key-12345` y luego pulsa Intro en la terminal. Espera
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Escribe `decline` en su lugar para ver
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Añade `--no-browser` para imprimir la URL en vez de abrir un navegador.

Para HTTP, mantén `python -W error url_server.py --http` en ejecución y luego ejecuta:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Inicia sesión en la página como `local-alice`, la identidad que envía este cliente.

Ambos clientes rechazan un `resultType` que no reconocen en lugar de tratarlo
como completo; consulta
[Comprueba resultType antes de actuar](../../README.md#check-resulttype-before-you-act).

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Espera cinco pruebas de protocolo exitosas, `Ran 27 tests` con `OK` para las pruebas en modo URL
y `resultType`, y la herramienta `preview_note`. Las pruebas inician y detienen
sus propios servidores y esperan a que cada servidor HTTP responda antes de comenzar.
Inspector verifica la detección; las pruebas del cliente SDK ejercitan el ciclo completo.
Consulta [fuentes de la API y evidencias](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->