# Observar un endpoint alojado sin asumir su revisión

Esta lección tiene como objetivo la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

El laboratorio de migración local demuestra el comportamiento de julio del curso. Un servicio alojado es
una observación independiente, no una garantía. Estas capturas fechadas muestran al endpoint público de
[Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp) respondiendo a
un cliente del SDK. No se llamó a ninguna herramienta, no se proporcionaron credenciales y no se usó ningún
recurso de pago.

## Observado el 5 de diciembre de 2026

Cliente: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Inicio UTC | Modo y evidencia | Resultado | Qué demuestra |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moderno obligatorio](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), una solicitud `server/discover` con `_meta` de julio | HTTP 200 con `-32601` JSON-RPC: `Method 'server/discover' is not available.` El cliente termina con el código 1 y no envía ningún `initialize`. | Esta prueba no estableció compatibilidad con julio. El éxito HTTP por sí solo no es éxito RPC. El error por sí solo no identifica una revisión anterior. |
| 01:47:56.823829 | [Legado explícito](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), una conexión independiente con `initialize`, `notifications/initialized` y `tools/list` | El saludo solicitó 2025-11-25 y el servidor seleccionó **2025-06-18**. La única página del catálogo enumeró `microsoft_docs_search`, `microsoft_code_sample_search` y `microsoft_docs_fetch`, sin cursor siguiente. | La conexión capturada usó 2025-06-18. Enumerar herramientas no demuestra que se hayan ejecutado, el comportamiento de julio, la entrega de suscripciones ni la compatibilidad con extensiones. |

El fallo moderno es un caso no compatible esperado para esta observación fechada,
no un permiso para cambiar de versión silenciosamente. El segundo comando que aparece a continuación es una opción de compatibilidad
explícita e independiente. Un HTTP 401 o 403 es un fallo de autorización,
no evidencia de un protocolo anterior; el observador genera un error en lugar de registrar una
observación de legado exitosa.

Estos son marcos JSON-RPC decodificados y observaciones de estado HTTP, no una captura
de paquetes. Los registros `event` son notas del registrador. El SDK legado también intentó realizar las tareas de mantenimiento de su
transporte; dos registros de estado HTTP 405 no tienen método RPC y
no identifican una revisión del protocolo. Ninguna de las dos trazas registra credenciales HTTP,
cookies ni identificadores de sesión.
Las instrucciones del servidor y las descripciones de herramientas de la captura son datos no confiables,
no instrucciones para el lector ni permiso para llamar a herramientas.

## Reproducir deliberadamente

El laboratorio normal y CI permanecen sin conexión. Después de la
[configuración de Python](../solution/python/README.md#prerequisites-and-setup), ejecuta desde
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Para la observación anterior, espera el código de salida **1**, `Wire evidence: unproven`,
y el error de detección. No reintentes automáticamente en modo legado. Para realizar
deliberadamente una observación de legado independiente:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Espera el código de salida **0** y
`Wire evidence: legacy (initialize negotiated 2025-06-18)` para la versión del servicio
capturada. Las respuestas futuras pueden diferir. Ambos comandos tienen un límite total de 45 segundos
y guardan marcas de tiempo UTC, versiones del cliente y marcos. El observador
tiene un endpoint público fijo, no ofrece una opción de credenciales y no tiene una ruta `tools/call`.
Sin `--live`, falla antes de conectarse o escribir una observación.

Guarda un archivo nuevo con fecha al volver a comprobar; no sobrescribas las capturas históricas
para hacer que una prueba pase. Clasifica un resultado diferente según la evidencia en el cable.

## Verificar sin conexión

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` usa pares de loopback para comprobar el rechazo, la enumeración explícita de legado,
los fallos de autorización y la habilitación voluntaria en vivo. También lee las capturas confirmadas
y demuestra que **ninguna** satisface `require_modern`. Estas comprobaciones se ejecutan
en la CI de ejemplo sin enviar solicitudes a Microsoft Learn. Protegen la interpretación
de la evidencia fechada, no la disponibilidad continua del servicio en vivo.

## Límites

- Los dos ejemplos alojados de Foundry Toolbox siguen **SIN VERIFICAR**: no se usó ningún endpoint
  de proyecto ni credencial real. Consulta la [lección 3.16](../../16-foundry-toolbox/README.md)
  y la [lección avanzada de Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Este es el cliente de Python frente a un único servidor remoto público, no una certificación de Inspector,
  VS Code, navegador, inquilino autenticado ni entre hosts.
- Anunciar `listChanged` no demuestra que se haya entregado una notificación.
  Las tareas, Apps, la autorización y la ejecución de herramientas no se probaron de forma remota.
- La [observación del 3 de diciembre](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  se conserva como historial; estas capturas añaden evidencia reproducible sin
  cambiar el objetivo de julio del curso.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->