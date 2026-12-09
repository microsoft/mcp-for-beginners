# Informe sobre las brechas de producción: informe de implementación

Esta lección tiene como objetivo la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Fecha del informe:** 2026-12-05.
**Informe:** «MCP para principiantes: dónde el curso actual se queda corto para producción»,
auditado en `063e064` frente a la revisión estable 2026-07-28.
**Base de la rama:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Alcance:** fuentes en inglés de los módulos 00–12, documentos raíz y CI. No se editó ningún archivo de
`translations/` ni de `translated_images/`.

> [!NOTE]
> Este informe reemplaza las declaraciones de brechas pendientes de
> [el inventario de migración del 2026-07-28](mcp-2026-07-28-migration.md) cuando ambos
> discrepan. Ese inventario se conserva sin cambios como historial de auditoría fechado.

## Cómo leer los resultados

**La barrera de cliente/servidor que faltaba ya está implementada.** La conciliación del plan
del 5 de diciembre descubrió que la barrera original solo probaba los servidores. El seguimiento
agrega los 32 escenarios requeridos del cliente upstream y un cliente negativo, con
evidencia conservada. Las 36 filas de la matriz están OK según los criterios didácticos/de
fixtures que aparecen a continuación; no constituyen una certificación de preparación para producción. Se repararon cinco
fallos canónicos del servidor; **29 siguen explícitamente establecidos como no
implementados dentro del alcance de las lecciones**.

- **Probado** significa que una prueba incluida en el repositorio ejercita el comportamiento y pasó en el
  entorno que se indica a continuación.
- **Enseñado** significa que una lección explica la regla, pero ningún ejemplo del curso tiene una
  superficie ejecutable para ella. Se indica el motivo.
- **NO VERIFICADO** significa que una comprobación no se ejecutó, junto con el motivo.
- Un estado OK en la matriz de brechas significa que se llevó a cabo la acción recomendada en el
  informe y que su fixture o prueba pasó. No certifica todas las
  implementaciones del curso.

## Entorno

| Herramienta | Versión utilizada | Objetivo del repositorio |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (no disponible en la máquina de compilación; NO VERIFICADO para el parche exacto) |
| `mcp` (SDK de Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK de .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Conformidad upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` en `c37eec8` | Consulta el [pin de conformidad](#open-decisions-and-defaults) |

Todas las ejecuciones locales se realizaron en Windows 11. Las restauraciones de paquetes usaron un espejo interno, por lo que la
restauración desde npm o PyPI públicos NO ESTÁ VERIFICADA.

El entorno local anterior es distinto de las
[ejecuciones observadas de GitHub Actions](#observed-github-actions). Las
[observaciones remotas fechadas](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
usaron el mismo cliente de Python, sin credenciales ni llamadas a herramientas.

## Reproducción de la sección 10

| Comando | Resultado |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 pruebas OK, incluida la aceptación de Origin en localhost/127.0.0.1 y el rechazo de Origin externo |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 pruebas OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 aprobadas |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 aprobadas |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 aprobadas |

Los cinco comandos se volvieron a ejecutar el 5 de diciembre después de los cambios en las observaciones remotas.
Tras el cambio de Origin de bucle invertido, se volvieron a ejecutar las pruebas del protocolo 3.17 y ambas
ejecuciones del servidor upstream: el servidor de la lección tiene 29 comprobaciones de referencia conocidas, 0 inesperadas y 0 obsoletas,
y el fixture de referencia pasa los 37 escenarios requeridos
sin una referencia. La suite ampliada de migración pasó por separado **25 pruebas,
21 subpruebas**; sus cinco pruebas de observación solo usan bucle invertido o tramas congeladas.

La prueba de disponibilidad HTTP 3.18 ya no agota el tiempo de espera en la primera ejecución en frío. La corrección
está en [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
no se debilitó ninguna aserción.

### CI de ejemplo y suites de lenguajes

El ejecutor de ejemplos es [`samples_ci.py`](../../../.github/scripts/samples_ci.py), impulsado
por [`samples.json`](../../../.github/samples.json). Sus propias pruebas unitarias pasan (55 OK,
incluida la selección de la suite de migración sin conexión cuando cambia una captura remota).
Estos son resultados por suite, no una tasa de aprobación de todo el curso.

| Ecosistema | Resultado | No ejecutado y motivo |
| --- | --- | --- |
| npm (TypeScript) | Aprobado | Ninguno |
| pip (Python) | Aprobado | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NO VERIFICADO (requiere el host de AI Toolkit). El comando de la suite del módulo 05 pasa (33 aprobadas), pero la instalación de CI NO ESTÁ VERIFICADA porque el espejo va a la zaga de `openai==3.61.0`, un pin upstream de Dependabot |
| NuGet (.NET) | Aprobado | Ninguno |
| Maven (Java) | Aprobado | Ninguno |
| Cargo (Rust) | Aprobado | `03-llm-client` y el servidor HTTP `06-http-streaming` necesitan un compilador de C para `ring`/`aws-lc-sys`; NO VERIFICADO en esta máquina |
| Conformidad upstream | Ejecuciones locales de seguimiento: pasan 32 escenarios requeridos del cliente (402 comprobaciones); pasan 37 escenarios requeridos del servidor de fixtures; ambos controles negativos fallan exactamente como se esperaba; el servidor canónico tiene 29 fallos conocidos, 0 inesperados y 0 obsoletos | Las ejecuciones anteriores de GitHub Actions en `def2bac38` solo cubrieron servidores y 34 fallos canónicos; no dan fe del seguimiento |

Un `pytest` sin argumentos en `05-AdvancedTopics` solía recopilar recursivamente las carpetas
de laboratorio, donde los nombres de `client.py` y `server.py` entran en conflicto.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ahora lo limita
a la suite del módulo, de acuerdo con el comando de CI. Los laboratorios conservan sus propios
comandos `unittest`.

### GitHub Actions observadas

La [ejecución de conformidad](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
se completó correctamente el **2026-12-05 a las 01:58:02 UTC** para
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Sus registros muestran:

- Servidor canónico: 34 fallos conocidos de referencia, 0 inesperados y 0 obsoletos.
- Servidor de fixtures: ninguna comprobación requerida fallida.
- Fixture negativo: salida 1 exactamente en las tres comprobaciones de versión esperadas.

La [ejecución de CI de ejemplo](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
para esa misma revisión se completó correctamente el **2026-12-05 a las 02:08:12 UTC**:
los **58 trabajos** se completaron correctamente (selección más 57 trabajos de ejemplo). Esto incluye las
pruebas de autenticación de TypeScript, los controladores de protocolo, los contratos de Python/.NET y las suites de Java/Rust.
El flujo de trabajo se ejecutó en `ubuntu-24.04`; los cinco trabajos de lenguajes de la lección 3.20, incluidas
las nuevas pruebas sin conexión de observaciones remotas, pasaron. Estos son resultados de trabajos del flujo
de trabajo, no una tasa de aprobación de casos de prueba de todo el curso.

Estas ejecuciones reemplazan la evidencia anterior en `da9ffd081`, incluida la
antigua salvedad del informe sobre la verificación de Linux pendiente. Dan fe únicamente de la revisión indicada;
ni un trabajo en cola ni la aprobación de una revisión anterior certifican una confirmación más reciente.

### Seguimiento de conformidad, 5 de diciembre

La nueva [barrera del cliente](../.github/conformance/README.md#sdk-client-and-negative-client)
no tiene una referencia de fallos. Pasan los 32 escenarios requeridos, incluidos los
casos negativos del emisor, la elevación de permisos de alcance, los metadatos, la réplica de encabezados y MRTR.
El controlador no admite explícitamente siete escenarios informativos adicionales,
cuyos fallos upstream se conservan por separado.

El cliente sin metadatos falla solo en
`request-metadata:sep-2575-client-populates-meta`. Siete pruebas del ejecutor cubren
resultados faltantes, aprobaciones inesperadas y fallos incorrectos. Dos pruebas con una pasarela real
cubren el flujo de suscripción reparado y los metadatos de identidad. Los recuentos de aprobación registrados
para los cinco comandos de §10 se mantienen después de los cambios.

La referencia canónica pasó de 34 a 29 tras reparar las respuestas de escucha almacenadas en búfer,
agregar metadatos de versión de réplica y permitir Origins solo de bucle invertido
en los ports HTTP de los lenguajes de 3.17.
Cada entrada restante está etiquetada como `not implemented in lesson scope`; el
ejemplo de cesta de dos herramientas no expone esas capacidades del fixture upstream.
Por separado, el fixture de referencia completo pasa los 37 escenarios requeridos del servidor
sin una referencia. El resultado del fixture no certifica el ejemplo de la lección.

El mock de cliente fijado en `json-schema-ref-no-deref` requiere seleccionar explícitamente
un ciclo de vida anterior. Su aprobación demuestra un manejo seguro de `$ref`, no compatibilidad con el protocolo de julio.
El controlador registra esa excepción junto con las demás pruebas del protocolo.

## Matriz de brechas actualizada

Cada fila conserva la redacción del informe para el área. Los números de línea del informe corresponden
a la confirmación auditada.

| Área de la especificación | Antes | Ahora | Evidencia | Residuo o bloqueo |
| --- | --- | --- | --- | --- |
| Sobre de solicitud moderno y errores de versión | OK | OK | Sobre anotado en el [primer servidor](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) comprueba `-32022` con `supported`/`requested` | Ninguno |
| ¿El cliente debe descubrir primero? | INCORRECTO | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ahora dice «este cliente descubre primero» y muestra dos solicitudes iniciales válidas; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) envía `tools/list` como primera solicitud moderna en cinco lenguajes | Ninguno |
| Campos de identidad frente a autenticación | INCOHERENTE | OK | [Seguridad](../02-Security/README.md) y [Conceptos básicos](../01-CoreConcepts/README.md) coinciden: la identidad es un SHOULD y una convención de ejemplo. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Ninguno |
| Compatibilidad de stdio y alternativa | SUPERFICIAL | OK | Pares congelados en la [lección 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 pruebas, incluidas salvaguardas de observación remota) más ports de TypeScript, C#, Rust y Java. Los errores de permisos se mantienen separados de la alternativa | Las observaciones remotas no certifican la compatibilidad alojada de julio |
| Sin sesiones; identificadores emitidos por el servidor | OK | OK | La expresión «boleto de reclamo» en [3.17](../03-GettingStarted/17-stateless-core/README.md); se deniega a la persona llamante B el identificador de A en [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ninguno |
| Encabezados HTTP obligatorios y GET obsoleto | OK | OK | Casos de encabezados negativos reutilizados en [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), incluido `test_tools_list_without_mcp_name_passes` | Ninguno |
| Réplica de parámetros personalizados y política de pasarela | SUPERFICIAL | OK | [Laboratorio de pasarela](../05-AdvancedTopics/mcp-gateway-policy/README.md): `region` sin secretos y anotado, anotaciones válidas/no válidas, discrepancia en el cuerpo; Python (44 pruebas) y [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | La política opcional de APIM no se aplica a una pasarela en vivo (NO VERIFICADO; no hay recursos de pago) |
| Respuesta SSE descartada, reintentos | SUPERFICIAL | OK | Pruebas de respuesta descartada de la pasarela (un nuevo ID de solicitud no repite la escritura); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [trazas en tiempo real](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Las trazas en tiempo real usan transportes en memoria |
| Suscripciones frente a notificaciones de solicitud | SUPERFICIAL | OK | [Lección 3.19](../03-GettingStarted/19-subscriptions/README.md): acuse, filtro, ID de suscripción, cortar y volver a escuchar, `test_graceful_close_then_relisten_and_refetch`; [grabador de protocolo](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Solo Python |
| Campos de caché y orden estable de herramientas | OK | OK | Comprobaciones de 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Ninguno |
| Caché privada, paginación, economía de caché de prompts | SUPERFICIAL | OK | [Laboratorio de almacenamiento en caché](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: recuentos en frío/cálido/caducado, cursores distintos, cambio de persona llamante, una invalidación de `listChanged`, MRTR nunca se almacena en caché, estabilidad del prefijo del prompt medida por separado); [port de TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | La estabilidad del prefijo del prompt se mide en bytes, no en aciertos de caché del proveedor |
| Errores de recursos y reservados | OK | OK | La referencia rápida de errores de [la guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) cubre `-32021`, `-32002` de servidores antiguos y el rango reservado | Ninguno |
| Métodos eliminados y Logging obsoleto | OK | OK | Nota sobre niveles de registro en la tarjeta de referencia; `ping` y `logging/setLevel` devuelven `404` con `-32601` en [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Ninguno |
| Propagación de trazas en el salto de MCP | SUPERFICIAL | OK | Aserciones W3C `traceparent`/`tracestate`/`baggage` en las pruebas de la pasarela; trazas correlacionadas entre dos procesos en [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | No se ejecuta ningún backend de exportador |
| MRTR y `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) rechaza un valor desconocido y limita «la ausencia significa completo» a los pares anteriores | Ninguno |
| Elicitación en modo URL | SUPERFICIAL | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destino exacto, consentimiento, sin precarga, ningún secreto en las tramas, reintento para el resultado, sin `elicitation/complete`; paridad de Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | No se inicia ningún navegador; el destino es un dispositivo de prueba de loopback |
| Roots/Sampling como conceptos de compatibilidad | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) conserva su URL y redirección; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) comienza con argumentos explícitos; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) es «Llamar a un modelo directamente» | Ninguno |
| Negociación genérica de extensiones | SUPERFICIAL | OK | La misma solicitud con y sin la extensión en [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) y [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); la alternativa cuando EMA no ofrece compatibilidad | Ninguno |
| Política de publicación de extensiones | DESACTUALIZADO | OK | Experimental, Beta y Stable, y compatibilidad de paquetes frente a protocolo frente a host, en [la guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ninguno |
| Tareas asíncronas | SUPERFICIAL | OK | [Práctica de Tasks](../05-AdvancedTopics/mcp-tasks/README.md): participación opcional, respuesta inmediata frente a tarea, reinicio, sondeo con fluctuación aleatoria, `tasks/update`, resultado terminal, intención de cancelación, llamador incorrecto; Python (21 pruebas) y C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Especificación de Tasks fijada en `ext-tasks@cc9aaac`; no hay práctica de Tasks para TypeScript ni Rust |
| Aplicaciones MCP | OK | OK | Comparación de host sin interfaz de usuario en [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Ninguno |
| Autenticación empresarial administrada y extensión M2M | FALTA | OK | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md): siete transcripciones HTTP, Python (33 pruebas) y TypeScript (13); tres audiencias distintas, rechazo de audiencia incorrecta y una alternativa cuando no se ofrece compatibilidad | Solo emisores locales: Entra y Okta reales, aserciones SAML y `server/discover` del dispositivo de prueba NO VERIFICADOS |
| Skills, Server Cards, Events | FALTA | OK | [Página de comparación](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) con etapa y fecha; una optativa acotada en [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 pruebas); comprobaciones de tarjetas y skills en [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills se prueban solo en el host |
| OAuth, metadatos de recursos, CIMD/DCR | OK | OK | El orden de registro se indica en [Seguridad](../02-Security/README.md); se conserva la prueba alternativa de DCR | Ninguno |
| Comprobaciones de confusión de RFC 9207 | OK | OK | La lección enlaza el caso `flow.test.ts` y nombra a los tres emisores | Ninguno |
| Ámbitos y autenticación reforzada | SUPERFICIAL | OK | Unión de ámbitos, reintentos acotados, la denegación conserva el acceso existente: pruebas de autenticación reforzada de la pasarela | Sin flujo de navegador PKCE (NO VERIFICADO) |
| Tokens de actualización y detección de emisores basada en rutas | SUPERFICIAL | OK | Orden de detección de emisores con ruta y un token de actualización rechazado en las pruebas empresariales; ninguno amplía el acceso | Ninguno |
| Reenvío de tokens, diputado, SSRF, robo de identificadores | OK | OK | «Secuestro del identificador de estado» para los endpoints modernos en [Seguridad](../02-Security/README.md) | Ninguno |
| Envenenamiento de herramientas, salida de herramienta inyectada, cadena de suministro | SUPERFICIAL | OK | Puerta de validación sin conexión en [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): una descripción modificada requiere una nueva aprobación, la salida sigue siendo datos; comprobaciones de diseño de herramientas | Ninguno |
| Registro/detección/publicación | SUPERFICIAL | OK | `server.json` local validado con un esquema fijado; identidad del paquete y espacio de nombres conciliados; no hay envío público | Ninguno |
| Inspector, contratos y regresión | SUPERFICIAL | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ahora incluye 32 escenarios obligatorios de cliente del SDK y 37 escenarios obligatorios de servidor del dispositivo de prueba, registros de protocolo conservados y controles negativos de fallo exacto para ambos roles; [resultados de seguimiento](#conformance-follow-up-december-5) | El servidor canónico conserva 29 comprobaciones etiquetadas `not implemented in lesson scope`; el resultado limpio del dispositivo de prueba no lo certifica. Una simulación de cliente de upstream es explícitamente heredada; este controlador no admite siete escenarios informativos. Inspector 2.17.0 sigue SIN VERIFICAR |
| Escalado horizontal, sin servidor y costo/latencia | SUPERFICIAL | OK | [Práctica con dos réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): procesos separados, almacén compartido, réplica reciclada, latencia y trazas correlacionadas (7 pruebas) | La implementación en ACA es una optativa opcional, no ejecutada (NO VERIFICADO; de pago) |
| Diseño de herramientas y resultados estructurados | SUPERFICIAL | OK | [Diseño de herramientas](../08-BestPractices/tool-design/README.md) (37 pruebas): salidas de matriz y escalares, fallo de esquema, composición acotada, `$ref` solo local | La selección de herramientas del modelo usa un sustituto determinista, no un modelo en vivo |
| Cursor de paginación vacío | OK | OK | Los cursores vacíos y omitidos se prueban por separado en [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Ninguno |
| Migración entre lenguajes | INCONSISTENTE | OK | Una [transcripción de protocolo compartida](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [tarjetas](../../../03-GettingStarted/20-migrate-legacy-peer/cards) por lenguaje; [matriz de capacidades](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) con [capturas fechadas de Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) y una prueba moderna no compatible esperada | Go y Ruby son solo notas de referencia; las revisiones alojadas de Foundry siguen SIN VERIFICAR |
| Guía para colaboradores y vigencia de las pruebas | DESACTUALIZADO | OK | [AGENTS.md](../AGENTS.md) usa 00–12, la fila de C# 2.4.1 y una regla explícita de supersesión | Ninguno |

## Cobertura de la lista de verificación normativa

| Elemento de la lista de verificación | Lección | Prueba | Resultado |
| --- | --- | --- | --- |
| M1 Sin sesiones; los identificadores no son autorización | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Seguridad](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (se denegó al llamador B el identificador del llamador A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Probado |
| M2 Sin inicialización; `_meta` por solicitud; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [primer servidor](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Probado |
| M3 `server/discover`; reglas de sondeo de stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) y puertos | Probado |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Probado (Python) |
| M5 Sin `ping`/`logging/setLevel`; `logLevel` por solicitud | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Probado |
| M6 Tareas opcionales; obtener/actualizar/cancelar | [Práctica de Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Probado |
| M7 MRTR `input_required`, ID nuevo, estado opaco acotado | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Probado |
| M8 `resultType`; desconocido rechazado; ausente solo para pares anteriores | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Probado |
| M9 Sin reanudación de SSE; ID nuevo; seguridad de repetición a nivel de aplicación | [Práctica de la pasarela](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Probado |
| m1 Negociación de extensiones | [Práctica de Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [optativa Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Probado |
| m2 Claves de traza W3C en `_meta` | [Práctica de la pasarela](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dos réplicas](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Probado |
| m3 Orden determinista de `tools/list` | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Probado |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; no son credenciales | [Práctica de la pasarela](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Probado |
| m5 `ttlMs`/`cacheScope`; cachés privadas; TTL no es sondeo | [Práctica de almacenamiento en caché](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Probado |
| m6 Recurso ausente `-32602`; aceptar `-32002` antiguo | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` probado; se enseña a aceptar `-32002` (no hay dispositivo de prueba de servidor de recursos antiguo) |
| m7 `iss` de RFC 9207 | [Seguridad](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; pruebas empresariales | Probado |
| m8 `application_type` de DCR | [Seguridad](../02-Security/README.md), [transcripción empresarial 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | Prueba DCR de `cimd-dcr-auth`; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Probado |
| m9 Credenciales indexadas por emisor | [Seguridad](../02-Security/README.md) | `flow.test.ts`; pruebas empresariales de Python y TypeScript | Probado |
| m10 Esquema JSON 2020-12; cualquier valor JSON; sin red `$ref`; composición acotada | [Diseño de herramientas](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); pruebas del esquema de salida 3.20 | Probado |
| m11 Sin `elicitation/complete`; modo URL para entradas sensibles | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Probado |
| m12 Asignación de errores | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Probado; se enseña «nunca emitir `-32002` ni `-32042`» |
| D1 Roots, Sampling, registro de protocolo | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Sustituciones probadas: denegación explícita del identificador en `test_advanced.py`; `logLevel` por solicitud en [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Sustituciones probadas; se enseña la fecha de elegibilidad 2027-07-28, no se promete una eliminación |
| D2 HTTP+SSE antiguo | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `404` heredado sin envoltura en `05-AdvancedTopics/tests/conftest.py` | Probado |
| D3 `includeContext` de Sampling | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ninguno | Se enseña: ningún ejemplo actual envía Sampling |
| D4 DCR solo por compatibilidad | [Seguridad](../02-Security/README.md) | Se conserva la prueba de reserva de DCR | Probado |
| Límites numéricos de PR 2710 | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ninguno | Se enseña: una corrección del generador de esquemas sin superficie de ejecución |
| Ciclo de vida SEP-2596, proceso SEP-1850 | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ninguno | Se enseña como proceso, no como RPC |
| Tokens de actualización SEP-2207 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Prueba de token de actualización rechazada | Probado |
| Acumulación de ámbitos SEP-2350 | [Laboratorio de gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Pruebas de step-up | Probado |
| Orden de metadatos AS SEP-2351 | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Prueba de emisor con ruta | Probado |
| PR 2463 la lista = conjunto autorizado, puede estar vacío | [guía del 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratorio de almacenamiento en caché](../04-PracticalImplementation/caching/README.md) | Cambio de llamador en `test_caching.py` | Se enseña; se ejercitan listas por llamador, pero no una lista autorizada vacía |
| Paginación: cursor vacío, un ámbito, jitter/backoff | [Paginación](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Probado |
| Cancelación y encuadre HTTP | [Funciones del protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` vacío) | Probado |
| Señales de actividad de SSE, `X-Accel-Buffering: no` | [Funciones del protocolo](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Probado |
| Ciclo de vida de stdio, apagado, unicidad de ID de solicitud | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [tiempo real](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Pruebas de cierre de stdin; prueba de ID de solicitud en [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Probado |
| Sin secretos en formularios; Roots no aplica restricciones; completions limitadas a 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Pruebas de secretos en tramas en `test_url_mode.py` | Formularios probados; se enseña el límite de 100 (ningún ejemplo del curso implementa completions) |
| SEP-2484 es un requisito de SEP | [README de conformidad](../.github/conformance/README.md) | Ninguno | Enseñado |
| Extensión: Apps (Estable) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Proyecto de host de Apps existente | Enseñado con una comparación de host sin interfaz de usuario |
| Extensión: EMA, Client Credentials (Estable) | [Optativa empresarial](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Probado (emisores locales) |
| Extensión: Tasks (Beta) | [Laboratorio de Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` es el ID de la tarea; cancelar no equivale a completar | Probado |
| Extensión: Skills, Server Cards, Events (Beta) | [Página de comparación](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Probado (optativa) |
| Extensión: Experimental | [Página de comparación](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Ninguno | Se enseña: fijar revisiones, solo optativas |

## Resumen de cambios

| Sección del resumen | Elemento | Qué cambió | Archivos | Pruebas | Resultado |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Brecha 1: almacenamiento privado en caché | Cliente de caché con dos principales; una invalidación `listChanged`; MRTR nunca se almacena en caché | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Aprobado |
| §1, §6.2 | Brecha 2: escuchar y recuperarse | Lección 3.19 con dos flujos capturados, nueva suscripción y una clave de operación | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Aprobado |
| §1, §6.3 | Brecha 3: Tasks duraderas | Laboratorio de Tasks en Python y C# (paquete Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Aprobado |
| §1, §6.5 | Brecha 4: gateway | Replicación de `x-mcp-header`, política autenticada, step-up y traza W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Aprobado |
| §1, §6.7 | Brecha 5: puerta de migración | Lección 3.20 con pares congelados en cinco lenguajes | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Aprobado |
| §2 | Fichas de migración de SDK | Fichas de TypeScript, Python, C#, Rust y Java; nota de referencia de Go/Ruby; notas sobre niveles y herramientas | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Conjuntos de pruebas de la lección 3.20 | Aprobado |
| §2, §4 | C# 2.4.1 | Las versiones fijadas pasaron de 2.4.0 tras las pruebas de regresión; se añadió el paquete Tasks | Archivos `.csproj` en los módulos 03–05 | Conjuntos de pruebas de NuGet | Aprobado |
| §3 | Filas de la matriz de brechas | Las 36 filas ahora están OK con notas sobre lo pendiente | Véase [matriz de brechas](#updated-gap-matrix) | Según se indica | Aprobado |
| §4 | Sonda de preparación de 3.18 | La sonda espera una respuesta real; no se ha debilitado ninguna aserción | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Ejecución de §10 | Aprobado |
| §4 | Paridad de Java y Rust | Fixtures de Java 3.17/3.18 solo con componentes básicos y adaptación del par antiguo de Java 3.20; Rust 3.17 con la selección Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Conjuntos de pruebas de Maven y Cargo | Aprobado |
| §4 | Advertencias sobre alojamiento | Las páginas de Foundry indican que no se certifica la revisión de un endpoint alojado | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Ninguna (prosa) | Hecho |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Se retiraron las etiquetas de navegación antiguas, se conservaron las URL; se reescribieron las frases sobre el ciclo de vida | READMEs de las lecciones | Ninguna (prosa) | Hecho |
| §5 | Tiempo real y sidecars | «Pregúntalo más tarde», «avísame cuando cambie» y «dime cómo va» uno al lado del otro, con una traza de fallo para cada uno | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Aprobado |
| §6.4 | Consentimiento para el modo URL | Modo de formulario frente a modo URL, destino exacto, consentimiento, sin precarga, reintento para obtener el resultado | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Aprobado |
| §6.6 | Discover no es confianza | Se comparan Registry, Server Cards, `server/discover` y `tools/list`; `server.json` local | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Aprobado |
| §6.8 | Optativa empresarial | Delegación de usuario, M2M, EMA ID-JAG, tres audiencias, alternativa | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Aprobado |
| §6.9 | Dos réplicas | Procesos separados, almacén compartido, réplica reciclada, latencia y trazas | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Aprobado; ACA NO VERIFICADO |
| §3 | Diseño de herramientas | Resultados estructurados y seguridad del esquema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Aprobado |
| §3 | Extensiones beta | Comparación con etiquetas de etapa y una optativa de Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Aprobado |
| §3, §7 | Puerta de conformidad | Conjuntos de pruebas fijados para cliente y servidor; controles negativos; corrección de streaming/identidad/origen en el servidor canónico | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 escenarios de cliente, 37 escenarios de servidor de fixtures, ambos controles negativos y pruebas de regresión del gateway | La fixture pasa limpiamente; el ejemplo de la lección conserva 29 comprobaciones de referencia cuyo alcance está indicado explícitamente |
| §7 Posterior | Observaciones remotas fechadas | Se capturó una sonda de descubrimiento de julio rechazada y una conexión heredada elegida de forma independiente que negocia 2025-06-18; sin credenciales ni llamadas a herramientas | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Cinco `RemoteObservationTests` en el conjunto de 25 pruebas de migración; solo pares locales y tramas conservadas | Aprobado; no se afirma que haya compatibilidad remota con julio |
| §8 | Cobertura | Cada elemento de la lista de comprobación está asignado | Véase [cobertura](#coverage-of-the-normative-checklist) | Según se indica | Hecho |
| §0.7 | Orientación para colaboradores | Alcance 00–12, tabla de SDK fechada, regla de sustitución | [AGENTS.md](../AGENTS.md), [registro de cambios](../changelog.md) | Ninguna (prosa) | Hecho |
| §10 | Corrección de la recopilación | `pytest` sin envoltura en el módulo 05 ejecuta solo el conjunto de pruebas del módulo | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 aprobadas | Aprobado |

## Definiciones de finalización de la hoja de ruta

| Fase | Definición de finalización | Estado |
| --- | --- | --- |
| Ahora | No se afirma que exista un protocolo de enlace universal ni una primera llamada en la ruta de aprendizaje | Cumplido: se reescribieron las lecciones de Inspector y cliente; la transcripción compartida envía primero `tools/list` |
| Ahora | La prueba de caché falla si se cruzan las claves entre principales | Cumplido: pruebas de partición y cambio de llamador de `test_caching.py` |
| Ahora | CI indica la versión exacta del upstream, la revisión y el escenario; un fixture negativo hace que falle el trabajo | Cumplido: `conformance.yml` fija la versión, la revisión y el conjunto de requisitos; `broken_server.py` hace fallar `sep-2575`. [Evidencia de GitHub Actions](#observed-github-actions) en la revisión indicada |
| Ahora | Evaluación del parche de .NET | Cumplido: 2.4.1 revisado y versiones fijadas actualizadas |
| Siguiente | Dos flujos separados capturados | Cumplido: grabador de tráfico 3.19 |
| Siguiente | Una tarea sobrevive al reinicio de un cliente; Tasks no se usa sin habilitación explícita | Cumplido: `test_tasks.py` |
| Siguiente | Coherencia de encabezado/cuerpo e identidad verificadas | Cumplido: pruebas de gateway |
| Siguiente | Ninguna prueba necesita credenciales de producción | Cumplido: emisores locales, pares de loopback y solo datos congelados |
| Más adelante | Matriz de capacidades con pruebas o un motivo de NO VERIFICADO para cada celda | Cumplido: [matriz de capacidades](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Más adelante | Observaciones remotas fechadas | Cumplido para el endpoint público de Learn: [trazas con fecha UTC y reproducción](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) separan la prueba de julio, que se esperaba que no estuviera admitida, del catálogo del 2025-06-18. Los hosts de Foundry e interactivos siguen NO VERIFICADOS |
| Más adelante | Volver a comprobar las extensiones Beta y el objetivo de marzo de 2027 después de la publicación | Aplazado hasta que exista una revisión estable etiquetada, como exige el resumen |

### Aceptación de implementación conciliada

La compuerta de pruebas rápidas del servidor de la fase Ahora no abarcaba toda la recomendación de §3. El
seguimiento proporciona el cliente SDK consciente de los escenarios, los 32 escenarios
requeridos del cliente, un trabajo de CI del cliente separado y resultados conservados. Las
[limitaciones de conformidad](../.github/conformance/README.md#read-the-results-with-care)
siguen distinguiendo la cobertura del conjunto completo de pruebas del servidor de cesta canónico, y
los escenarios informativos no admitidos de los errores requeridos.

Las entradas de implementación que antes estaban abiertas se conciliaron con sus confirmaciones
y pruebas de ejecución. El seguimiento de traducciones se excluye a petición del usuario
porque las traducciones se generan automáticamente.

## Decisiones pendientes y valores predeterminados

Los responsables de mantenimiento deberían confirmar estos valores predeterminados.

1. **Compuerta de interoperabilidad requerida:** Python más TypeScript. El objetivo canónico
   de conformidad es el servidor Python de la lección 3.17.
2. **Extensiones garantizadas:** Apps (Stable) y Tasks (Beta). Todo lo demás es
   optativo.
3. **Implementación en la nube de pago:** optativa, no es un resultado evaluado.
4. **No se promete cobertura para todas las celdas:** las limitaciones de extensiones de Java, las dos salvedades
   de los servicios alojados y la falta del módulo de Go se indican en la matriz de capacidades.
5. **Versión fijada para la conformidad:** el resumen indicaba v0.1.16, anterior al conjunto de requisitos de julio.
   La compuerta fija `0.2.0-alpha.12` en `c37eec8` con
   `--requirements 2026-07-28`. Sustitúyala por la primera versión estable que
   incluya el conjunto de julio.

### Notas para los responsables de mantenimiento

- TypeScript, C# y Rust `Auto` recurren a `initialize` después de un
  `-32010` de stdio. Los laboratorios protegen contra esa degradación; esta protección es práctica, no una
  regla de la especificación. Aún no se ha presentado ningún problema upstream.
- El proxy interno de npm aparece en las URL de `resolved` de algunos archivos de bloqueo.
- Los ejemplos de Aspire y Foundry todavía obtienen transitivamente paquetes MCP antiguos.
- `openai==3.61.0` (una versión fijada por Dependabot upstream) no estaba en el
  espejo de la máquina de compilación; no se pudo reproducir localmente la instalación de CI del módulo 05.
- markdownlint (reglas predeterminadas) no muestra nuevas infracciones de reglas en comparación con la confirmación base,
  salvo la longitud de línea (MD013, la línea base existente) y una infracción MD034 en
  `08-BestPractices/tool-design/README.md`. Ese correo electrónico sin formato se conserva a propósito:
  `test_lesson_readme_lists_every_fixture_request` comprueba que el README
  contenga literalmente cada solicitud de prueba.

## Elementos NO VERIFICADOS

| Elemento | Motivo |
| --- | --- |
| Ejecuciones locales de Windows con Python 3.13.17 | Solo estaba disponible localmente la versión 3.13.14; el flujo de trabajo de Linux observado está configurado para 3.13.17 |
| Restauraciones públicas de npm y PyPI | Las restauraciones utilizaron un espejo interno |
| Escenarios informativos de la compuerta del cliente | Se conservan siete casos no implementados de extensiones o posteriores al lanzamiento como no admitidos, sin puntuarlos para julio. Se ejercitan los escenarios requeridos |
| Inspector 2.17.0 | Requiere una sesión interactiva del navegador |
| Política de APIM | No se aplicó; requeriría un gateway de pago |
| Implementación de ACA con dos réplicas | Optativa de pago |
| Entra u Okta reales, SAML, flujo de navegador PKCE | Solo emisores locales, por diseño |
| Ejemplos locales de Rust en Windows que necesitan un compilador de C | No hay ningún compilador en la máquina local; sus trabajos de CI de ejemplo pasaron en Linux en la revisión indicada |
| Integración del host de AI Toolkit del módulo 10 | Su trabajo de CI del ejemplo sin conexión pasó; eso no prueba el host real de AI Toolkit |
| Revisiones alojadas de Foundry e interoperabilidad con hosts interactivos | La observación remota fechada solo abarca el endpoint público de Learn y el cliente SDK de Python; no se usó ningún endpoint de inquilino, credencial real, Inspector ni VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` de un par real | El conjunto de pruebas usa el SDK directamente; ningún par congelado envía esos errores, por lo que un transporte simulado los cubre |
| Especificación de Tasks más allá de `ext-tasks@cc9aaac` | La extensión Beta puede cambiar |
| Tasks de TypeScript o Rust; Rust 3.18; suscripciones no basadas en Python | Fuera de los lenguajes requeridos por el resumen |

## Seguimiento de traducciones

Excluido a petición del usuario: las traducciones se generan automáticamente.
No se modificaron archivos traducidos ni la configuración de traducción.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->