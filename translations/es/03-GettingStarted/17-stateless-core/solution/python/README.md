# Núcleo sin estado en Python

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprende sobre el descubrimiento, los metadatos por llamada, los identificadores explícitos y la
autorización entre réplicas. Lee la [lección y la advertencia sobre la identidad solo local](../../README.md)
antes de ejecutar el modo HTTP.

## Requisitos previos y configuración

Usa Python 3.13.17. En este directorio, crea y activa un entorno virtual,
luego instala las versiones exactas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS/Linux, actívalo con `source .venv/bin/activate`.
Las versiones fijadas son MCP SDK 2.3.0, Uvicorn 0.54.0 y httpx2 2.17.0.
La versión mínima compatible del SDK es 2.0.0; 2.3.0 es la versión objetivo del repositorio.

## Ejecutar

```powershell
python -W error client.py
```

Se espera que se descubra `2026-07-28`, que se rechace la versión no compatible
deliberada (`-32022`), `Cache hints: ttlMs=0, cacheScope=private` y
`Documents: guide`. Ambas llamadas STDIO informan la réplica `stdio`.

Para HTTP, mantén este servidor en ejecución:

```powershell
python -W error server.py --http
```

En otra terminal con el mismo entorno:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Se esperan réplicas diferentes para la creación y la continuación, además de `Documents: guide`.
Detén el servidor con Ctrl+C.

La pasarela reenvía los fragmentos de respuesta de inmediato, incluidos los acuses de recibo
de suscripción. Solo `subscriptions/listen` no tiene tiempo de espera de lectura; las llamadas normales
conservan un tiempo de espera de cinco segundos para el servidor ascendente. Cierra la respuesta del servidor ascendente
cuando termina el flujo descendente. Consulta la [lección 3.19](../../../19-subscriptions/README.md)
para ver los eventos de cambio y la escucha repetida; el catálogo de esta cesta no cambia.
La versión explícita del servidor proporciona los metadatos de identidad de respuesta
recomendados. Esa identidad nunca sustituye la credencial didáctica.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Se esperan cinco pruebas aprobadas y dos herramientas enumeradas. Las pruebas inician y detienen sus
propios servidores. La procedencia de la API y los límites de la evidencia se explican en la [lección](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->