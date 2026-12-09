# Suscripciones en Python

Esta lección está dirigida a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Escucha los cambios del tablero, vuelve a obtener los datos con cada evento y recupérate después de que
el servidor cierre el flujo. Lee primero el [resumen de la lección](../../README.md).

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate` en su lugar.
La única versión fijada es MCP SDK 2.3.0.

## Ejecución

```powershell
python -W error client.py
```

El cliente inicia `server.py` por stdio, recorre el ciclo de vida de una suscripción
y muestra un informe JSON. Compáralo con la
[salida esperada](../../README.md#run-the-lab).

## Verificación

```powershell
python -W error -m unittest -v test_subscriptions
```

Se esperan 14 pruebas aprobadas. La mayoría se conecta directamente a un servidor en proceso.
La prueba de pérdida de transporte ejecuta, en cambio, el despachador JSON-RPC del SDK mediante flujos
en memoria, cierra la salida del servidor sin un resultado de finalización y abre una
nueva conexión. Comprueba `SubscriptionLost`, la reanudación de la escucha, una instantánea nueva
después de un cambio no detectado, que no se reproduzcan eventos y la entrega de eventos nuevos.
Las pruebas de reintento enrutan el servidor a través de `recording_relay` desde
`wire_recorder.py`, descartan la primera respuesta `add_task` y reintentan con y sin
un `operation_key`. La prueba del cliente documentado ejecuta el cliente stdio como un
subproceso con `--record` y luego comprueba el registro de seguimiento.

## Registrar un seguimiento del protocolo

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Para registrar cualquier servidor stdio, en cualquier lenguaje, coloca el registrador delante de su
comando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Consulta [Distinguir el flujo de escucha del flujo de llamadas](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->