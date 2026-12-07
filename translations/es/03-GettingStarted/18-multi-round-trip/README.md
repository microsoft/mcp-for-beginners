# Entrada del usuario en múltiples intercambios

Esta lección está dirigida a la [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pide al usuario que elija un estilo de nota sin mantener abierta la solicitud
original de la herramienta. El servidor devuelve `input_required`; el cliente obtiene una decisión y
vuelve a intentarlo con un ID de solicitud nuevo. La herramienta solo previsualiza texto: no llama a un
modelo, guarda un archivo ni realiza una acción en el mundo real.

## Objetivos de aprendizaje

- Anunciar la obtención de datos mediante formularios en las capacidades del cliente de cada solicitud.
- Reconocer `input_required`, `inputRequests`, y el estado protegido `requestState`.
- Devolver el estado sin cambios con `inputResponses` y un nuevo ID JSON-RPC.
- Gestionar la aceptación, el rechazo, la cancelación, las respuestas malformadas y el estado caducado.
- Vincular una continuación a quien la invoca y a sus argumentos sin afirmar que se impide
  la repetición ni tratar la entrada del usuario como autorización.
- Rechazar un `resultType` que el cliente no reconozca en lugar de tratarlo
  como completado.
- Recopilar un secreto mediante la obtención de datos en modo URL: mostrar el destino exacto, pedir
  consentimiento, no precargar nunca y repetir la solicitud original para obtener el resultado.

## Requisitos previos

Completa [la lección del cliente](../02-client/README.md) y
[solicitudes sin estado](../17-stateless-core/README.md). Elige una implementación:

| Lenguaje | Entorno de ejecución | SDK fijado | Instrucciones |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solución en Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Paquetes modulares 2.4.0; adaptador Node 2.1.2 | [Solución en TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` e integración de ASP.NET Core 2.4.1 | [C# solución](solution/dotnet/README.md) |

No se requieren recursos en la nube ni credenciales de modelos. Estas son las versiones fijadas como objetivo
del repositorio, no las primeras versiones compatibles; consulta la
[tabla de versiones mínimas compatibles](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java solo tiene un cliente en modo URL; consulta
[Ejercicio de paridad (Java)](#parity-exercise-java). Rust no está implementado aquí;
su ausencia no demuestra que exista una limitación de las funciones del SDK.

## Ejecuta y observa el intercambio

Sigue el README de tu lenguaje. El cliente inicia un servidor STDIO real de forma predeterminada.
Para HTTP, inicia el servidor con `--http`, y luego pasa
`--url http://127.0.0.1:8018/mcp` al cliente.

| Etapa | Comportamiento real |
| --- | --- |
| Antes de la entrada | El cliente llama a `preview_note` con `topic: "MCP"` y metadatos de capacidad de obtención de datos mediante formularios. |
| Se requiere entrada | El servidor completa esa solicitud con `resultType: "input_required"`, una solicitud de entrada `style` cuyo método es `elicitation/create`, y el estado de continuación protegido. |
| Decisión del usuario | El cliente pide `brief`, `detailed`, `decline`, o `cancel`. Una entrada no reconocida no constituye aprobación. No se envía ninguna solicitud del servidor al cliente. |
| Reintento | El cliente llama a la misma herramienta con los mismos argumentos, un ID JSON-RPC nuevo, el valor exacto de `requestState`, y `inputResponses.style`. Todos los metadatos necesarios se envían de nuevo. |
| Finalización | El servidor valida el estado y la respuesta, y luego devuelve `resultType: "complete"`. La aceptación de `brief` produce `brief note about MCP`; el rechazo/la cancelación produce un resultado de error sin nota. |

Python y TypeScript muestran explícitamente las dos llamadas. C# usa el
controlador de obtención de datos y el reintento automático de su SDK; las pruebas de comunicación verifican su nuevo ID,
el estado sin cambios, los argumentos y la respuesta de entrada, en lugar de darlos por supuestos.

Solicitar entrada mediante formulario sin esa capacidad devuelve `-32021`. Python y C#
lo comprueban explícitamente en cada llamada a la herramienta. El asistente de obtención de datos de TypeScript lo comprueba
al devolver una solicitud de entrada, incluso cuando vuelve a preguntar por una respuesta ausente.
No exige la capacidad de obtención de datos para devolver una vista previa ya completada. Los tres
clientes SDK siguen anunciando la capacidad de formulario en sus reintentos.

### Comprueba `resultType` antes de actuar

El [protocolo básico](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
establece tres reglas para los resultados:

- Un resultado **DEBE** incluir `resultType`. Un servidor con la revisión 2026-07-28
  que lo omita habrá enviado un resultado no válido.
- Un valor de `resultType` que el cliente no reconozca **DEBE** considerarse
  no válido. El conjunto admitido incluye los valores básicos, `complete` y
  `input_required`, además de los valores de extensiones anunciadas mediante
  capacidades. Este cliente no anuncia ninguna.
- Los clientes **DEBEN** tratar la ausencia de `resultType` como `complete` solo por
  compatibilidad con servidores que usan revisiones anteriores del protocolo, los cuales
  no envían el campo.

El SDK de Python rechaza un resultado de herramienta sin `resultType` en una conexión
2026-07-28, pero acepta una cadena desconocida como `"mystery"`. Los
clientes de Python cubren esa carencia con una pequeña comprobación de `known()` que genera un error
en lugar de imprimir un resultado. `test_result_type.py` demuestra ambos casos frente a
el servidor real.

## Protege el estado de continuación

> [!WARNING]
> El modo HTTP usa las identidades públicas didácticas `Bearer local-alice` y
> `Bearer local-bob`. No son mecanismos de autenticación de producción: otro usuario local
> puede suplantar a cualquiera de ellas. Los servicios de escucha se vinculan a loopback, restringen Host
> y rechazan los encabezados Origin de los navegadores. No los expongas ni crees túneles hacia ellos.

El servidor determina la identidad en este límite local, nunca a partir de `clientInfo`
ni de un argumento de la herramienta. STDIO usa el límite del proceso y `local-process`.
Los despliegues de producción necesitan credenciales validadas de forma independiente y autorización
para cada llamada.

| Implementación | Protección del estado |
| --- | --- |
| Python | `RequestStateSecurity` con una clave aleatoria local al proceso, caducidad, vinculación de solicitudes del SDK y una función de devolución de llamada para vincular al invocador. |
| TypeScript | `createRequestStateCodec` con una clave aleatoria y caducidad; se comprueban en el reintento el método firmado/la vinculación del invocador y los valores protegidos de herramienta/y tema. El token está firmado, **no cifrado**. |
| C# | Protección de datos efímera y de duración limitada de ASP.NET Core; se comprueban en el reintento el invocador, el método, la herramienta y el tema protegidos. No se escriben claves en el perfil del usuario. |

El estado caduca después de diez minutos. Las pruebas establecen `SAMPLE_STATE_TTL_SECONDS=1` en
para probar la caducidad sin una larga espera. Todas las implementaciones pierden sus claves al
reiniciarse. Un despliegue real con varias instancias necesita claves compartidas de forma segura y un
límite de identidad coherente.

Mantén los tokens opacos para los clientes y no incluyas secretos en ellos. La integridad y
la caducidad no convierten un token en uno de un solo uso. La prueba repite deliberadamente una
continuación válida y recibe la misma vista previa inocua. Una herramienta que modifique datos
necesitaría idempotencia persistente vinculada al invocador o consumo transaccional de nonce.
La validación de la entrada y el consentimiento del usuario no sustituyen a la autorización.

## Verifica el comportamiento

Cada lenguaje ejecuta las mismas cinco pruebas frente a su servidor SDK real. Cubren
ambos transportes, clientes SDK reales, capacidades declaradas, aceptación/rechazo/
cancelación, estilos no válidos, respuestas ausentes, manipulación, cambios de invocador/tema,
caducidad y repetición segura. Un registrador HTTP de reenvío comprueba el nuevo
ID de reintento del cliente SDK y la devolución exacta del estado. Las pruebas proporcionan respuestas deterministas solo
al cliente iniciado por las pruebas; el cliente normal espera la elección del usuario.

Inspector 2.17.0 en modo moderno descubre cada servidor y enumera `preview_note`.
La comprobación registrada de Inspector es **el descubrimiento de herramientas**, no la finalización interactiva de MRTR
; usa el cliente SDK o las pruebas para realizar el intercambio completo de entrada.

Las pruebas HTTP comienzan solo después de que el servidor responda a una solicitud real de `server/discover`
. El asistente compartido `readiness.py` reintenta con espera progresiva durante un máximo de 20
segundos y luego falla con el último error, para que una máquina lenta no provoque un
fallo falso. Los servidores también comienzan a escuchar antes de imprimir su URL.

## Solicita datos en el navegador sin exponer credenciales

Un formulario es como responder en voz alta a la pregunta de una persona en recepción: esa persona
oye tu respuesta y la transmite. El modo URL es como si te indicara
una cabina privada que pertenece al banco. Escribes tu PIN en la
cabina y la persona de recepción nunca lo oye. Cuando vuelves,
esa persona vuelve a preguntar al banco y el banco dice si has terminado.

En este laboratorio, la persona de recepción es el cliente MCP, la cabina es una pequeña página que el
servidor aloja en `127.0.0.1`, y volver a preguntar consiste en reintentar la llamada original
a la herramienta. La herramienta `demo_forecast` necesita una clave de API ficticia antes de devolver un
pronóstico ficticio. La clave nunca llega al cliente, a sus registros ni a un modelo.
Esta parte solo está implementada en Python.

### Elige el modo formulario o el modo URL

| | Modo formulario (`preview_note`) | Modo URL (`demo_forecast`) |
| --- | --- | --- |
| El servidor envía | `mode: "form"`, `message`, y `requestedSchema` | `mode: "url"`, `message`, y `url`; sin campos |
| La persona responde | En la interfaz del propio cliente | En la página del servidor, en un navegador |
| El cliente devuelve | `accept` con `content`, `decline`, o `cancel` | `accept` (solo consentimiento), `decline`, o `cancel`; sin contenido |
| Quién ve la respuesta | El cliente y luego el servidor | Solo el servidor |
| Úsalo para | Opciones no sensibles, como un estilo de nota | Contraseñas, claves de API, tokens de acceso y credenciales de pago |
| Activación por el cliente | `elicitation.form` (un objeto `elicitation` vacío también significa formulario) | `elicitation.url` |

> [!IMPORTANT]
> Los servidores **NO DEBEN** usar el modo formulario para solicitar contraseñas, claves de API, tokens
> de acceso ni credenciales de pago, y **DEBEN** usar el modo URL para ellos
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

1. **Activa la capacidad.** El cliente declara
   `{"elicitation": {"form": {}, "url": {}}}` en el
   `_meta["io.modelcontextprotocol/clientCapabilities"]`de cada solicitud. Los servidores **NO DEBEN**
   enviar un modo que el cliente no admita
   ([capacidades](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Sin `url`, el servidor devuelve el error `-32021` con
   `data.requiredCapabilities` y no crea ningún enlace. No hay alternativa de formulario,
   porque un secreto no puede usar el modo formulario. El SDK de Python anuncia ambos modos
   siempre que se pasa cualquier `elicitation_callback`, por lo que `url_client.py` cancela
   las solicitudes de formulario que no muestra.
2. **Correlaciona de forma opaca.** El enlace termina en un ID aleatorio de 32 caracteres. No contiene
   ningún nombre de usuario, ciudad ni clave. El servidor guarda el propietario y la caducidad en su propia
   memoria y coloca el mismo ID en `requestState`, que `MCPServer` sella para que
   el cliente no pueda leerlo ni modificarlo.
3. **Pide consentimiento.** El cliente muestra qué servidor lo solicita, el motivo,
   la URL completa y el host resaltado, además de advertencias sobre Punycode, texto
   antes de `@`y páginas que no usan HTTPS. Solo `open` abre el navegador; cualquier otra
   respuesta es una cancelación. El cliente nunca obtiene la URL ni sus metadatos.
4. **Finaliza por un canal independiente.** La página acepta la clave solo de la misma persona
   que inició la solicitud, solo desde su propio origen y una sola vez.
5. **Reintenta para obtener el resultado.** `accept` significa «he dado mi consentimiento», no «he terminado».
   El cliente reintenta el `tools/call` original con un ID JSON-RPC nuevo, los
   mismos argumentos, el valor exacto de `requestState`, y `inputResponses.connect`.
   El servidor comprueba su propio almacén. Si no se ha completado la página, el servidor
   devuelve otro `input_required` con el mismo enlace, y el cliente no
   vuelve a pedir consentimiento
   ([Solicitudes en modo URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

La revisión 2026-07-28 eliminó `notifications/elicitation/complete` y el campo
`elicitationId` . El cliente obtiene el resultado al reintentar la solicitud
original, y los servidores que necesitan correlacionar reintentos colocan su propio identificador en
`requestState` ([punto 11 del registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
No esperes una notificación de finalización.

### Ejecuta el laboratorio de modo URL

En `solution/python`, con el entorno de la
[solución de Python](solution/python/README.md) activo:

```powershell
python -W error url_client.py
```

Escribe `open`. Tu navegador predeterminado abre la página. Inicia sesión como `local-process`,
e introduce una clave inventada, como `demo-key-12345` (de 8 a 64 letras, dígitos, guiones o
guiones bajos), y selecciona **Conectar**. Vuelve a la terminal y pulsa Intro.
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
Vuelve a ejecutar el programa y escribe `decline` para ver un resultado claramente fallido:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Usa `--no-browser` para imprimir la URL en lugar de abrir un navegador. Para HTTP,
ejecuta `python -W error url_server.py --http` en una terminal y
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` en otra.
El cliente envía `Bearer local-alice`, así que inicia sesión en la página como `local-alice`.
Esos inicios de sesión didácticos son públicos; una página real usa su propio inicio de sesión, como
una sesión de OpenID Connect.

### Cómo cumple el laboratorio las reglas de seguridad

Todas las reglas proceden de la
[página de elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
salvo que se indique lo contrario.

| Regla | Nivel | En este laboratorio |
| --- | --- | --- |
| Mostrar qué servidor solicita información | El cliente **DEBE** | El aviso indica el servidor y su transporte. |
| Ofrecer opciones claras para rechazar y cancelar | El cliente **DEBE** | `decline` y `cancel` en el aviso; `cancel` mientras espera. |
| No obtener previamente la URL ni sus metadatos | El cliente **NO DEBE** | El cliente nunca se conecta a la página; las pruebas cuentan cada solicitud a la página. |
| No abrir la URL sin consentimiento explícito | El cliente **NO DEBE** | Solo `open` inicia el navegador. |
| Mostrar la URL completa antes de obtener el consentimiento | El cliente **DEBE** | `Full URL:` línea, con los caracteres que no son ASCII escapados. |
| Resaltar el dominio; advertir sobre Punycode | El cliente **DEBERÍA** | `Destination: >>> host <<<` y advertencias. |
| Abrir la URL de modo que el cliente y el modelo no puedan ver el contenido ni los datos introducidos | El cliente **DEBE** | El navegador del sistema la abre; el cliente nunca lee la página. |
| No incluir datos del usuario final ni acceso preautenticado en la URL | El servidor **NO DEBE** | El enlace solo contiene un ID aleatorio; la página sigue requiriendo inicio de sesión. |
| El usuario que completa el paso es quien lo inició | El servidor **DEBE** | El inicio de sesión en la página debe corresponder a quien creó el enlace. |
| Vincular la elicitation a la identidad del cliente y del usuario | El servidor **DEBE** | El enlace y el `requestState` sellado están vinculados a quien realizó la llamada. |
| Las credenciales no pasan por el cliente; el servidor no se las envía | **DEBE** ([sección sobre flujos de OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | El resultado de la herramienta solo indica que la clave permaneció en el servidor. |
| Gestionar el rechazo y la cancelación | El servidor **DEBE** | El servidor descarta el enlace y devuelve un resultado de error. |
| Usar HTTPS fuera del entorno de desarrollo | El servidor **DEBERÍA** | HTTP en loopback se usa solo para este laboratorio. |

Estas decisiones son prácticas, no reglas del protocolo: cada enlace funciona una sola vez y
caduca junto con el estado de la solicitud tras diez minutos, y la página comprueba `Host`
y `Origin` y envía `no-store` y una política de seguridad de contenido restrictiva.
El modo URL conecta un servicio de terceros; no sirve para iniciar sesión en el servidor MCP.
Los servidores **NO DEBEN** depender del modo URL para autorizar a los usuarios en sus propios servicios.

### Verificar el modo URL

En `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Se esperan `Ran 27 tests` y `OK`. Las pruebas responden por la persona mediante callbacks
inyectados y actúan como navegador con un cliente HTTP local, por lo que no se abre
ningún navegador real.

| Qué se demuestra | Pruebas en `test_url_mode.py` salvo que se indique lo contrario |
| --- | --- |
| Consentimiento local | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Destino exacto y consentimiento | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Sin obtención previa | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Correlación opaca | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| El secreto no llega al cliente | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Reintento para obtener el resultado; sin `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Formulario frente a URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| El rechazo es un resultado claramente fallido | `test_decline_discards_the_link_and_a_replay_starts_over` |
| El mismo usuario inicia y termina | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Un `resultType` desconocido no es válido | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Ejercicio de paridad (Java)

Adapta el cliente de modo URL a la API moderna del SDK de Java
(`io.modelcontextprotocol.modern`). Hay una solución desarrollada en el
[cliente de modo URL en Java](solution/java/README.md). Es solo un cliente; se comunica
con el `url_server.py`.

1. Anuncia `elicitation.url` en las capacidades del cliente de cada solicitud.
2. Cuando una herramienta devuelva `input_required` con una solicitud de modo URL, muestra el
   nombre del servidor, la URL completa y el host; después lee `open`, `decline`, o
   `cancel`.
3. Abre la URL solo después de `open`, con `java.awt.Desktop.browse` o
   imprímela. No le envíes ninguna solicitud HTTP desde el cliente.
4. Reintenta el `tools/call` original con un ID de solicitud nuevo, los mismos
   argumentos, el `requestState`exacto y `inputResponses.connect`.
5. Rechaza cualquier `resultType` que no sea `complete` o `input_required`.
6. Apúntalo a `url_server.py --http` y comprueba que imprime las mismas líneas
   `complete:` y `error: decline:` que el cliente de Python.

La solución desarrollada tiene 4 pruebas de JUnit, y `parity_check.py` ejecuta 6 escenarios
que comparan las transcripciones de Java y Python línea por línea. Queda una deficiencia:
Java SDK 2.2.0 acepta un resultado sin `resultType` como `complete`, incluso de un
servidor del 2026-07-28, y una prueba de paridad lo registra. La apertura de un navegador real está
**SIN VERIFICAR**; las comprobaciones automatizadas usan `--no-browser`.

## Qué sustituye esto

Elicitation utiliza el
[patrón MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
actual. No convierte las cargas útiles obsoletas de Sampling o Roots en API recomendadas.
Para la generación de modelos, usa los
[clientes de proveedor directo](../03-llm-client/README.md) existentes o
[llama directamente a un modelo (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Para el contexto, usa [argumentos de documentos incluidos en una lista de permitidos](../17-stateless-core/README.md).
Consulta [dónde se trasladó la lección 3.14](../14-sampling/README.md) y el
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
- El modo URL usa los tipos `mcp==2.3.0` instalados `ElicitRequestURLParams` y
  `InputRequiredResult` (`mcp_types/_types.py`). La capacidad del cliente procede
  de `ClientSession` (`mcp/client/session.py`), que declara los modos de formulario y URL
  juntos siempre que se establece un `elicitation_callback` .
- Especificación: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [solicitudes de múltiples intercambios (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` reglas](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  y [registro de cambios](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Las ejecuciones registradas y las limitaciones se encuentran en el [informe de migración](../../working/mcp-2026-07-28-migration.md).
Vuelve a la [ruta de aprendizaje del módulo](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->