# Entrada del usuario con varios viajes de ida y vuelta

Esta lección tiene como objetivo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pedir al usuario que elija un estilo de nota sin mantener abierta la solicitud original de herramienta
abierta. El servidor devuelve `input_required`; el cliente obtiene una decisión y
vuelve a intentarlo con un ID de solicitud nuevo. La herramienta solo previsualiza texto: no llama a un
modelo, guarda un archivo ni realiza una acción en el mundo real.

## Objetivos de aprendizaje

- Anunciar la obtención de datos mediante formularios en las capacidades del cliente de cada solicitud.
- Reconocer `input_required`, `inputRequests`, y proteger `requestState`.
- Repetir el estado sin cambios con `inputResponses` y un ID JSON-RPC nuevo.
- Gestionar respuestas de aceptación, rechazo, cancelación, respuestas mal formadas y estados caducados.
- Vincular una continuación a quien la invoca y a sus argumentos, sin afirmar que se evita la reproducción
  ni tratar la entrada del usuario como autorización.
- Rechazar un `resultType` que el cliente no reconozca, en lugar de tratarlo
  como completo.
- Recopilar un secreto mediante la obtención de datos en modo URL: mostrar el destino exacto, pedir
  consentimiento, no precargarlo nunca y volver a intentar la solicitud original para conocer el resultado.

## Requisitos previos

Completa [la lección del cliente](../02-client/README.md) y
[las solicitudes sin estado](../17-stateless-core/README.md). Elige una implementación:

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paquetes modulares 2.4.0; adaptador de Node 2.1.2 | [Solución en TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` e integración de ASP.NET Core 2.4.1 | [Solución en C# solución](solution/dotnet/README.md) |

No se requieren recursos en la nube ni credenciales de modelo. Estos son los pines de destino del repositorio,
no las primeras versiones compatibles; consulta la
[tabla de versiones mínimas compatibles](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java solo tiene un cliente en modo URL; consulta
[el ejercicio de paridad (Java)](#parity-exercise-java). Rust no está implementado aquí;
su ausencia no demuestra una limitación de funciones del SDK.

## Ejecuta y observa el intercambio

Sigue el README de tu lenguaje. De forma predeterminada, el cliente inicia un servidor STDIO real.
Para HTTP, inicia el servidor con `--http`, y luego pasa
`--url http://127.0.0.1:8018/mcp` al cliente.

| Etapa | Comportamiento real |
| --- | --- |
| Antes de la entrada | El cliente llama a `preview_note` con `topic: "MCP"` y los metadatos de capacidades de obtención de datos mediante formularios. |
| Se requiere entrada | El servidor completa esa solicitud con `resultType: "input_required"`, una `style` solicitud de entrada cuyo método es `elicitation/create`, y un estado de continuación protegido. |
| Decisión del usuario | El cliente solicita `brief`, `detailed`, `decline`, o `cancel`. Una entrada no reconocida no constituye aprobación. No se envía ninguna solicitud del servidor al cliente. |
| Reintento | El cliente llama a la misma herramienta con los mismos argumentos, un ID JSON-RPC nuevo, el `requestState`exacto y `inputResponses.style`. Se vuelven a enviar todos los metadatos requeridos. |
| Finalización | El servidor valida el estado y la respuesta, y luego devuelve `resultType: "complete"`. Aceptar `brief` produce `brief note about MCP`; rechazar o/cancelar produce un resultado de error sin nota. |

Python y TypeScript muestran explícitamente las dos llamadas. C# usa el
controlador de obtención de datos de su SDK y el reintento automático; las pruebas de cable verifican su ID nuevo,
el estado sin cambios, los argumentos y la respuesta de entrada, en lugar de darlos por sentados.

Solicitar entrada sin esa capacidad devuelve `-32021`. Python y C#
la comprueban explícitamente en cada llamada a la herramienta. El asistente de obtención de datos de TypeScript comprueba
al devolver una solicitud de entrada, incluso al volver a preguntar si falta una respuesta.
No requiere la obtención de datos para devolver una vista previa ya completa. Los tres
clientes SDK siguen anunciando la capacidad de formularios en sus reintentos.

### Comprueba `resultType` antes de actuar

El [protocolo básico](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
establece tres reglas para los resultados:

- Un resultado **DEBE** incluir `resultType`. Un servidor con la revisión 2026-07-28
  que lo omita ha enviado un resultado no válido.
- Un `resultType` valor que el cliente no reconozca **DEBE** considerarse
  no válido. El conjunto admitido incluye los valores principales, `complete` y
  `input_required`, además de los valores de las extensiones anunciadas mediante
  capacidades. Este cliente no anuncia ninguna.
- Los clientes **DEBEN** tratar la ausencia de `resultType` como `complete` solo para
  mantener la compatibilidad con versiones anteriores con servidores de revisiones previas del protocolo, que
  no envían el campo.

El SDK de Python rechaza un resultado de herramienta sin `resultType` en una conexión 2026-07-28,
pero acepta una cadena desconocida como `"mystery"`. Los clientes de Python
cierran esa brecha con una pequeña `known()` comprobación que genera un error
en lugar de imprimir un resultado. `test_result_type.py` demuestra ambos casos con
el servidor real.

## Protege el estado de continuación

> [!WARNING]
> El modo HTTP usa identidades de muestra públicas `Bearer local-alice` y
> `Bearer local-bob`. No son autenticación de producción: otro usuario local
> puede suplantar a cualquiera de ellas. Los servidores escuchan en la interfaz de loopback, restringen Host
> y rechazan encabezados Origin del navegador. No los expongas ni los tunelices.

El servidor obtiene la identidad en este límite local, nunca de `clientInfo`
ni de un argumento de herramienta. STDIO usa el límite del proceso y `local-process`.
Las implementaciones de producción necesitan credenciales validadas de forma independiente y autorización
para cada llamada.

| Implementación | Protección del estado |
| --- | --- |
| Python | `RequestStateSecurity` con una clave aleatoria local al proceso, vencimiento, vinculación de solicitudes del SDK y una función de devolución de llamada para vincular al solicitante. |
| TypeScript | `createRequestStateCodec` con una clave aleatoria y vencimiento; vinculación firmada del método y del/solicitante, además de los valores protegidos del tema de la herramienta, comprobados al reintentar. El token está firmado,/pero no cifrado **no cifrado**. |
| C# | Protección de datos efímera y con límite de tiempo de ASP.NET Core; solicitante, método, herramienta y tema protegidos, y comprobados al reintentar. No se escriben claves en el perfil del usuario. |

El estado vence a los diez minutos. Las pruebas establecen `SAMPLE_STATE_TTL_SECONDS=1` en
para probar el vencimiento sin esperar mucho. Todas las implementaciones pierden sus claves al
reiniciarse. Una implementación real con varias instancias necesita claves compartidas de forma segura y un
límite de identidad coherente.

Mantén los tokens opacos para los clientes y no incluyas secretos en ellos. La integridad y el
vencimiento no hacen que un token sea de un solo uso. La prueba reproduce deliberadamente una
continuación válida y recibe la misma vista previa inocua. Una herramienta que modificara datos necesitaría
idempotencia duradera vinculada al solicitante o consumo transaccional de nonce.
La validación de entradas y el consentimiento del usuario no sustituyen a la autorización.

## Verifica el comportamiento

Cada lenguaje ejecuta las mismas cinco pruebas con su servidor SDK real. Cubren
ambos transportes, clientes SDK reales, capacidades declaradas, aceptación,/rechazo,/
cancelación, estilos no válidos, respuestas ausentes, manipulación, cambios de solicitante y de/tema,
vencimiento y reproducción segura. Un registrador HTTP de reenvío comprueba el ID nuevo del reintento del cliente SDK y el eco exacto del estado. Las pruebas proporcionan respuestas deterministas solo
al cliente iniciado por la prueba; el cliente normal espera a que el usuario elija.
Usa Inspector 2.18.0 en modo moderno para detectar cada servidor y enumerar

las herramientas. `preview_note`.
La comprobación registrada con Inspector 2.17.0 cubrió **la detección de herramientas,**, no la finalización interactiva de MRTR;
usa el cliente SDK o las pruebas para el intercambio de entrada completo.

Las pruebas HTTP solo comienzan cuando el servidor responde a una solicitud `server/discover`
real. El asistente compartido `readiness.py` vuelve a intentarlo con espera creciente durante un máximo de 20
segundos y luego falla con el último error, para que una máquina lenta no provoque un
falso fallo. Los servidores también empiezan a escuchar antes de imprimir su URL.

## Pregunta en el navegador sin exponer credenciales

Un formulario es como responder en voz alta a la pregunta de una recepcionista: la recepcionista
oye tu respuesta y la transmite. El modo URL es como si la recepcionista te señalara
un cubículo privado que pertenece al banco. Introduces tu PIN en el
cubículo y la recepcionista nunca lo oye. Cuando vuelves, la
recepcionista vuelve a preguntar al banco, y el banco dice si terminaste.

En este laboratorio, la recepcionista es el cliente MCP, el cubículo es una pequeña página que el
servidor aloja en `127.0.0.1`, y volver a preguntar es un reintento de la llamada original a la herramienta. La
herramienta `demo_forecast` necesita una clave API ficticia antes de devolver un pronóstico
ficticio. La clave nunca llega al cliente, a sus registros ni a un modelo.
Esta parte solo está implementada en Python.

### Elige el modo de formulario o el modo URL

| | Modo de formulario (`preview_note`) | Modo URL (`demo_forecast`) |
| --- | --- | --- |
| El servidor envía | `mode: "form"`, `message`, y `requestedSchema` | `mode: "url"`, `message`, y `url`; no incluye campos |
| La persona responde | En la interfaz del propio cliente | En la página del servidor, en un navegador |
| El cliente devuelve | `accept` con `content`, `decline`, o `cancel` | `accept` (solo el consentimiento), `decline`, o `cancel`; no incluye contenido |
| Quién ve la respuesta | El cliente y luego el servidor | Solo el servidor |
| Úsalo para | Opciones no confidenciales, como el estilo de una nota | Contraseñas, claves API, tokens de acceso y credenciales de pago |
| Aceptación explícita del cliente | `elicitation.form` (un objeto `elicitation` vacío también significa formulario) | `elicitation.url` |

> [!IMPORTANT]
> Los servidores **NO DEBEN** usar el modo de formulario para solicitar contraseñas, claves API, tokens de acceso
> o credenciales de pago, y **DEBEN** usar el modo URL para ello
> ([Obtención de datos: modelo de interacción con el usuario](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nunca añadas un campo de contraseña a un formulario, ni siquiera para una demostración.

### Sigue el intercambio

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Aceptación explícita.** El cliente declara
   `{"elicitation": {"form": {}, "url": {}}}` en las capacidades de cada solicitud
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Los servidores **NO DEBEN**
   enviar un modo que el cliente no admita
   ([capacidades](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Sin `url`, el servidor devuelve el error `-32021` con
   `data.requiredCapabilities` y no crea ningún enlace. No hay alternativa de formulario,
   porque un secreto no puede usar el modo de formulario. El SDK de Python anuncia ambos modos
   siempre que se pasa cualquier `elicitation_callback`, por lo que `url_client.py` cancela
   las solicitudes de formulario que no muestra.
2. **Correlación opaca.** El enlace termina con un ID aleatorio de 32 caracteres. No contiene
   ningún nombre de usuario, ciudad ni clave. El servidor conserva el propietario y el vencimiento en su propia
   memoria y coloca el mismo ID en `requestState`, que `MCPServer` lo sella para que
   el cliente no pueda leerlo ni modificarlo.
3. **Solicita consentimiento.** El cliente muestra qué servidor lo solicita, el motivo,
   la URL completa y el host resaltado, además de advertencias sobre Punycode, texto
   antes de `@`, y páginas que no usan HTTPS. Solo `open` abre el navegador; cualquier otra
   respuesta es una cancelación. El cliente nunca obtiene la URL ni sus metadatos.
4. **Completa el proceso fuera de banda.** La página acepta la clave solo de la misma persona
   que inició la solicitud, solo desde su propio origen y una sola vez.
5. **Reintenta para conocer el resultado.** `accept` significa «doy mi consentimiento», no «he terminado».
   El cliente vuelve a intentar la `tools/call` original con un ID JSON-RPC nuevo, los
   mismos argumentos, el `requestState`exacto y `inputResponses.connect`.
   El servidor consulta su propio almacén. Si la página no ha terminado, el servidor
   devuelve otra `input_required` con el mismo enlace, y el cliente no vuelve a
   pedir consentimiento
   ([solicitudes en modo URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

La revisión 2026-07-28 eliminó `notifications/elicitation/complete` y el campo
`elicitationId` . El cliente conoce el resultado volviendo a intentar la solicitud original
, y los servidores que necesitan correlacionar los reintentos colocan su propio identificador en
`requestState` ([el elemento 11 del registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
No esperes una notificación de finalización.

### Ejecutar el laboratorio de modo URL

En `solution/python`, con el entorno de la
[solución de Python](solution/python/README.md) activo:

```powershell
python -W error url_client.py
```

Escribe `open`. Se abre la página en el navegador predeterminado. Inicia sesión como `local-process`,
introduce una clave inventada como `demo-key-12345` (8-64 letras, dígitos, guiones o
guiones bajos), y selecciona **Conectar**. Vuelve al terminal y pulsa Intro.
El puerto y el ID del enlace cambian en cada ejecución:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Si pulsas Intro antes de terminar, verás una segunda
`input_required` línea y `The server says the browser step isn't finished yet.`
Vuelve a ejecutar y escribe `decline` para ver claramente que no hay éxito:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Usa `--no-browser` para imprimir la URL en lugar de abrir un navegador. Para HTTP,
ejecuta `python -W error url_server.py --http` en un terminal y
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` en otro.
El cliente envía `Bearer local-alice`, así que inicia sesión en la página como `local-alice`.
Esas sesiones de prueba son públicas; una página real usa su propio inicio de sesión, como
una sesión de OpenID Connect.

### Cómo cumple el laboratorio las reglas de seguridad

Todas las reglas provienen de la
[página de elicitación](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
salvo que se indique lo contrario.

| Regla | Nivel de exigencia | En este laboratorio |
| --- | --- | --- |
| Indicar qué servidor solicita información | Cliente **MUST** | La solicitud nombra el servidor y su transporte. |
| Ofrecer opciones claras para rechazar y cancelar | Cliente **MUST** | `decline` y `cancel` en la solicitud; `cancel` mientras espera. |
| No precargar la URL ni sus metadatos | Cliente **MUST NOT** | El cliente nunca se conecta a la página; las pruebas cuentan todas las solicitudes a la página. |
| No abrir la URL sin consentimiento explícito | Cliente **MUST NOT** | Solo `open` abre el navegador. |
| Mostrar la URL completa antes del consentimiento | Cliente **MUST** | `Full URL:` línea, con los caracteres no ASCII codificados mediante escapes. |
| Resaltar el dominio; advertir sobre Punycode | Cliente **SHOULD** | `Destination: >>> host <<<` y las advertencias. |
| Abrir la URL para que el cliente y el modelo no puedan ver el contenido ni lo que se introduce | Cliente **MUST** | La abre el navegador del sistema; el cliente nunca lee la página. |
| No incluir datos del usuario final ni acceso preautenticado en la URL | Servidor **MUST NOT** | El enlace solo contiene un ID aleatorio; la página sigue exigiendo iniciar sesión. |
| El usuario que completa el paso es el mismo que lo inició | Servidor **MUST** | El inicio de sesión de la página debe coincidir con quien creó el enlace. |
| Vincular la elicitación a la identidad del cliente y del usuario | Servidor **MUST** | El enlace y el valor sellado `requestState` están vinculados a quien hizo la solicitud. |
| Las credenciales no pasan por el cliente; el servidor no se las envía al cliente | **MUST** ([Sección sobre flujos OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | El resultado de la herramienta solo indica que la clave permaneció en el servidor. |
| Gestionar el rechazo y la cancelación | Servidor **MUST** | El servidor descarta el enlace y devuelve un resultado de error. |
| Usar HTTPS fuera del entorno de desarrollo | Servidor **SHOULD** | El HTTP de loopback solo se usa en este laboratorio. |

Estas decisiones son prácticas, no reglas del protocolo: cada enlace funciona una sola vez y
caduca junto con el estado de la solicitud al cabo de diez minutos, y la página comprueba `Host`
y `Origin` y envía `no-store` y una política de seguridad de contenido restrictiva.
El modo URL se conecta a un servicio de terceros; no sirve para iniciar sesión en el servidor MCP.
Los servidores **MUST NOT** deben confiar en el modo URL para autorizar a sus propios usuarios.

### Verificar el modo URL

En `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Se espera `Ran 27 tests` y `OK`. Las pruebas responden en nombre de la persona mediante devoluciones de llamada inyectadas
y actúan como el navegador usando un cliente HTTP local, por lo que no se abre
ningún navegador real.

| Qué se verifica | Pruebas en `test_url_mode.py` salvo que se indique lo contrario |
| --- | --- |
| Consentimiento local explícito | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destino exacto y consentimiento | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Sin precarga | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Correlación opaca | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| El secreto no pasa por el cliente | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Reintento para conocer el resultado; no `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulario frente a URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| El rechazo produce un resultado claramente no satisfactorio | `test_decline_discards_the_link_and_a_replay_starts_over` |
| El mismo usuario inicia y completa el proceso | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Desconocido `resultType` no es válido | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Ejercicio de paridad (Java)

Adapta el cliente de modo URL a la API moderna del SDK de Java
(`io.modelcontextprotocol.modern`). Hay una solución desarrollada en
[cliente Java de modo URL](solution/java/README.md). Es solo un cliente; se comunica
con el Python `url_server.py`.

1. Anuncia `elicitation.url` en las capacidades del cliente de cada solicitud.
2. Cuando una herramienta devuelve `input_required` con una solicitud de modo URL, imprime el
   nombre del servidor, la URL completa y el host; luego lee `open`, `decline`, o
   `cancel`.
3. Abre la URL solo después de `open`, mediante `java.awt.Desktop.browse` o
   imprímela. No envíes ninguna solicitud HTTP a esa URL desde el cliente.
4. Reintenta la `tools/call` original con un ID de solicitud nuevo, los mismos
   argumentos, el valor exacto de `requestState`y `inputResponses.connect`.
5. Rechaza cualquier `resultType` que no sea `complete` ni `input_required`.
6. Apúntalo a `url_server.py --http` y comprueba que imprima las mismas líneas de
   `complete:` y `error: decline:` que el cliente Python.

La solución desarrollada incluye 4 pruebas JUnit, y `parity_check.py` ejecuta 6 escenarios
que comparan línea por línea las transcripciones de Java y Python. Queda una diferencia:
Java SDK 2.2.0 acepta un resultado sin `resultType` como `complete`, incluso de un
servidor 2026-07-28, y una prueba de paridad lo registra. Abrir un navegador real está
**SIN VERIFICAR**; las comprobaciones automatizadas usan `--no-browser`.

## Qué reemplaza esto

La elicitación usa el patrón
[MRTR actual](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
No convierte los payloads obsoletos de Sampling o Roots en API recomendadas.
Para generar modelos, usa los
[clientes de proveedor directo](../03-llm-client/README.md) o
[llama directamente a un modelo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Para el contexto, usa [argumentos de documento permitidos](../17-stateless-core/README.md).
Consulta [donde se trasladó la lección 3.14](../14-sampling/README.md) y el
[registro obsoleto](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Procedencia de las fuentes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  y `src/mcp/server/mcpserver/tools/base.py`;
  [guía de MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  y `packages/server/src/server/requestStateCodec.ts`
  ([fuente](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  y `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([fuente](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- El modo URL usa los `mcp==2.3.0` tipos `ElicitRequestURLParams` instalados y
  `InputRequiredResult` (`mcp_types/_types.py`). La capacidad del cliente proviene
  de `ClientSession` (`mcp/client/session.py`), que declara conjuntamente los modos de formulario y URL siempre que se establezca un
  valor `elicitation_callback` .
- Especificación: [elicitación](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [solicitudes de ida y vuelta múltiple (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` reglas](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  y [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Las ejecuciones registradas y las limitaciones se encuentran en el [informe de migración](../../working/mcp-2026-07-28-migration.md).
Vuelve a la [ruta de aprendizaje del módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->