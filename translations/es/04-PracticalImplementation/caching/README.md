# Almacenar en caché un catálogo sin compartir los datos de un inquilino

Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermedio. **Tiempo estimado:** 45–60 minutos, sin contar la preparación
ni las descargas. Usa CPython `3.13.17` y el SDK oficial `mcp` `2.3.0`.

Antes de empezar, completa la [lección sobre paginación](../pagination/README.md).
Usa la misma idea de catálogo y los mismos comandos.

Aprende cómo un servidor indica a los clientes cuánto tiempo se mantiene actualizado un
resultado y quién puede reutilizarlo. Luego observa cómo el cliente del SDK sirve lecturas
repetidas desde su caché. El [servidor](../../../../04-PracticalImplementation/caching/server.py) y el [cliente](../../../../04-PracticalImplementation/caching/client.py) ejecutables usan el SDK oficial.
Un [port a TypeScript](typescript/README.md) ejecuta los mismos escenarios con el SDK de
TypeScript.

## Objetivos de aprendizaje

- Establecer `ttlMs` y `cacheScope` en un resultado, o completarlos a partir de una indicación para todo el servidor.
- Predecir qué llamadas del cliente llegan al servidor y cuáles se sirven desde la caché,
  y demostrarlo contando las solicitudes.
- Elegir valores de `cache_mode` para una sola llamada: `use`, `refresh` o `bypass`.
- Mantener los resultados privados dentro de un único contexto de autorización cuando se
  comparte un almacén de caché.
- Invalidar una entrada aún vigente cuando llega una notificación de cambio, y no almacenar nunca en caché
  un reintento de varios viajes de ida y vuelta (MRTR).
- Medir por separado la estabilidad del prefijo de la indicación y la tasa de aciertos de la caché del catálogo.

## ¿Por qué usar una caché?

A menudo, un cliente solicita la misma lista o recurso muchas veces: antes de cada
turno del modelo, después de una reconexión o cuando un usuario abre un panel. Si la respuesta
no ha cambiado, cada solicitud desperdicia tiempo y capacidad del servidor. La
[especificación de almacenamiento en caché](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) permite que el servidor adjunte dos indicaciones a un resultado completo:

| Campo | Significado | Ejemplo de esta lección |
| --- | --- | --- |
| `ttlMs` | Cuántos milisegundos puede considerar el cliente que el resultado sigue vigente. `0` significa que caduca de inmediato. | Lista del catálogo: `60000`. Estado en vivo: `0`. |
| `cacheScope` | `"public"` si el resultado no contiene datos específicos del usuario, `"private"` si los contiene. | Elementos del catálogo: `public`. Perfil: `private`. |

Los servidores **deben** incluir estas indicaciones en los resultados completos de
`server/discover`, los cuatro métodos de lista y `resources/read`. Un resultado
`input_required` de un
[intercambio de varios viajes de ida y vuelta](../../03-GettingStarted/18-multi-round-trip/README.md)
no se puede almacenar en caché.

### Un TTL no es un intervalo de sondeo

Piensa en `ttlMs` como una fecha de consumo preferente, no como un despertador. El cliente comprueba
si los datos siguen vigentes cuando los necesita y vuelve a obtenerlos solo si la copia ha caducado.
La especificación dice que los clientes **NO DEBERÍAN** tratar el TTL como un intervalo de sondeo
que activa nuevas solicitudes automáticas en segundo plano. Las implementaciones que sí decidan
sondear **DEBEN** aplicar fluctuación y retroceso exponencial.

La prueba en frío, en caliente y caducada lo comprueba: cuando caduca una entrada, el
contador de solicitudes no cambia hasta que tu código vuelve a leer la entrada.

## Ejecuta el ejemplo completo

Desde este directorio, usa Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

El cliente inicia el servidor como un subproceso, lee algunos recursos más de
una vez e imprime lo que obtuvo. Cada respuesta del servidor lleva un número que
aumenta con cada lectura que llega al servidor. Si se repite un número, significa que el
cliente sirvió esa lectura desde su caché:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

La salida real tiene sangría y ocupa más líneas. Interprétala así:

- La segunda lectura del elemento es un acierto de caché, así que repite la respuesta 1.
- El estado en vivo tiene `ttlMs: 0`, así que ambas lecturas llegan al servidor.
- La tercera lectura del perfil usa `cache_mode="refresh"`. Obtiene la respuesta 5
  y la almacena, así que la cuarta lectura reutiliza la respuesta 5.

Si PowerShell bloquea la activación, ejecuta `.\.venv\Scripts\python.exe` en lugar
de `python` en cada comando.

## Comprende el servidor

[server.py](../../../../04-PracticalImplementation/caching/server.py) usa la API de bajo nivel del SDK `Server` y establece las indicaciones de dos
formas:

- **Indicación para todo el servidor.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  completa ambos campos en cada página de `resources/list`. La especificación exige
  que todas las páginas de una lista usen el mismo `cacheScope`, y una indicación para todo el servidor
  garantiza que así sea.
- **Valores por resultado.** El controlador de `resources/read` devuelve `ttl_ms` y
  `cache_scope` en cada `ReadResourceResult`, porque cada URI necesita
  valores distintos. Un campo que establece el controlador siempre prevalece sobre una indicación
  para todo el servidor.

| Recurso | `ttlMs` | `cacheScope` | Motivo |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Es igual para todos y cambia rara vez. |
| `account://profile` | `30000` | `private` | El contenido depende de quién lo solicita. |
| `status://live` | `0` | `private` | Cambia con cada lectura. |
| `report://export` | `30000` | `private` | Primero solicita un formato mediante un intercambio de varios viajes de ida y vuelta. El cliente nunca lo almacena en caché, independientemente de lo que indiquen las sugerencias. |

`resources/list` devuelve estos seis recursos de tres en tres, así que la segunda
página tiene el cursor `catalog-v1:3`. El texto del perfil y del informe indica quién es
la persona que llama y que recibe `build_server(caller=...)`. Ese argumento representa
la identidad que resuelve tu middleware de autenticación; de forma predeterminada, es «el
usuario que inició sesión».

Elige `public` solo cuando el resultado no contenga nada específico de quien lo solicita.
Una puerta de enlace o un proxy compartido puede servir un resultado público a cualquier usuario, incluso si la
solicitud original estaba autenticada.

## Comprende el cliente

El SDK `Client` almacena en caché de forma predeterminada. `Client(server, mode="2026-07-28")` usa un
almacén privado en memoria para ese cliente y respeta las indicaciones del servidor. Mantén
fijo su contexto de autorización durante toda la vida del cliente, incluso sin un
almacén compartido. Pasa `cache=None` para desactivar el almacenamiento en caché.

El cliente solo almacena en caché:

- La **primera página** de `tools/list`, `prompts/list`, `resources/list` y
  `resources/templates/list`. Las páginas siguientes con un cursor siempre llegan
  al servidor. Un cursor de cadena vacía cuenta como cursor, no como la primera
  página.
- Los resultados de `resources/read`, indexados por URI.

Una llamada que pasa `meta` siempre llega al servidor y luego reemplaza la
entrada almacenada en caché.

### Nunca almacenes en caché un reintento MRTR

Un [intercambio de varios viajes de ida y vuelta](../../03-GettingStarted/18-multi-round-trip/README.md)
responde a una solicitud con `resultType: "input_required"`; luego, el cliente vuelve a intentarlo
con `inputResponses` y `requestState`. La especificación dice que los resultados provisionales
con `resultType: "input_required"` no se pueden almacenar en caché y no llevan
indicaciones de almacenamiento en caché. También dice que los resultados producidos al reintentar una solicitud mediante
el mecanismo de solicitudes de varios viajes de ida y vuelta —es decir, solicitudes que llevan
`inputResponses` o `requestState`— **NO DEBEN** almacenarse en caché, ya que dependen de
entradas que no forman parte de la clave de caché.

`report://export` muestra el motivo. Su resultado final lleva `ttlMs: 30000` y
`cacheScope: "private"`, pero el texto depende del formato elegido por el usuario.
Si el cliente lo almacenara en caché usando solo la URI, la siguiente lectura reutilizaría la
respuesta anterior sin volver a preguntar.

El cliente del SDK de Python sigue esta regla por ti. Nunca almacena en caché un resultado
obtenido mediante `input_required`, y una llamada que inicialices con
`input_responses` o `request_state` siempre llega al servidor sin
leer ni escribir en la caché. Cada ronda cuenta como una solicitud real: dos
lecturas de `report://export` llegan cuatro veces al servidor.

### Elige un modo de caché

Cada llamada que se puede almacenar en caché acepta un `cache_mode`:

| `cache_mode` | ¿Lee la caché? | ¿Escribe en la caché? | Úsalo cuando |
| --- | --- | --- | --- |
| `"use"` (predeterminado) | Sí | Sí | Lecturas normales. |
| `"refresh"` | No | Sí | Sabes que los datos cambiaron, por ejemplo, después de escribirlos tú. |
| `"bypass"` | No | No | Necesitas una respuesta actualizada puntual sin alterar la caché. |

### Cuándo se eliminan las entradas

El TTL no es la única forma en que una entrada deja de estar vigente. El cliente también elimina:

- La primera página de una lista cuando un cursor de continuación devuelve `-32602`
  (`Invalid Params`). La especificación dice que, si un cursor deja de ser
  válido, el cliente **DEBERÍA** descartar todas las páginas almacenadas en caché y volver a obtenerlas desde
  el principio.
- Una lista o un recurso cuando llega un evento de cambio coincidente por un flujo
  `subscriptions/listen`. La
  [lección sobre suscripciones](../../03-GettingStarted/19-subscriptions/README.md)
  muestra el flujo en sí.

### Invalidar ante una notificación de cambio

La especificación dice que, cuando se recibe una notificación relevante mientras una respuesta
almacenada en caché aún está vigente, la notificación **invalida** esa respuesta
y debe considerarse caducada de inmediato. En `2026-07-28`, las notificaciones de cambio
llegan por un flujo `subscriptions/listen`, así que solo las recibes
mientras hay abierto un bloque `client.listen(...)`.

En el SDK de Python, esta invalidación es **automática**. No escribes código para
eliminar entradas. Mientras un flujo de escucha está abierto, el cliente elimina las entradas coincidentes
antes de que tu bucle reciba el evento:

| Evento | Entradas que elimina el SDK |
| --- | --- |
| Cambió la lista de herramientas | La primera página de `tools/list` almacenada en caché. |
| Cambió la lista de instrucciones | La primera página de `prompts/list` almacenada en caché. |
| Cambió la lista de recursos | Las primeras páginas de `resources/list` y `resources/templates/list` almacenadas en caché. Un cambio en la lista no elimina las entradas de `resources/read`. |
| Se actualizó un recurso | Solo la entrada de `resources/read` almacenada en caché para esa URI. |

Así, la siguiente lectura después del evento llega al servidor exactamente una vez, y la
lectura posterior vuelve a ser una lectura desde caché. Si te enteras de un cambio por otro medio,
como un webhook, pasa `cache_mode="refresh"` tú mismo en la siguiente lectura.

`build_server(bus=...)` conecta un controlador `subscriptions/listen` a un
bus de eventos en memoria, para que las pruebas puedan publicar un cambio mientras una entrada
todavía está vigente.

## Comparte un almacén de caché de forma segura

Una puerta de enlace o un host multiusuario que comparte un almacén debe separar los **contextos de
autorización**, no solo a los usuarios. El mismo sujeto puede tener ámbitos,
inquilinos, credenciales o permisos efectivos distintos. La especificación dice que las cachés privadas
**no deben** compartirse entre contextos de autorización, incluidos
los distintos tokens de acceso.

El asistente `AuthorizationContext` de [client.py](../../../../04-PracticalImplementation/caching/client.py) crea una partición
a partir del emisor, el sujeto, el inquilino, la audiencia, los ámbitos efectivos, la identidad de la
credencial y la revisión de la política de autorización. Ordena los ámbitos antes de calcular el hash de
los campos, por lo que el orden de los ámbitos no cambia la partición.

Este ejemplo de configuración ejecutable usa **datos de prueba**, no
autenticación real. En una aplicación, completa cada campo a partir de middleware de
autenticación y autorización de confianza después de validar la credencial
y resolver los permisos efectivos:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` es obligatorio con un almacén personalizado. Nunca uses solo el ID
  de la entidad principal ni confíes en `clientInfo`, un argumento de herramienta o declaraciones de token sin validar para
  elegirlo. Calcular el hash de los campos no valida las credenciales ni concede permisos.
- `credential_id` es un identificador opaco asignado por middleware de confianza a
  una credencial validada. Cámbialo cuando se rote el token, incluso si el sujeto
  y los ámbitos no cambian. No incluyas tokens de portador en claves de caché ni en registros.
- `policy_revision` cambia cuando cambia la autorización efectiva, como en el caso de una
  revocación de permisos sin un token nuevo. Este ejemplo usa una política basada en ámbitos;
  incluye los roles o declaraciones adicionales de los que dependa tu política, o
  desactiva la reutilización de la caché si no puedes identificar de forma fiable los contextos equivalentes.
- Crea un nuevo `Client` con la nueva partición siempre que cambie **cualquiera** de estos
  campos del contexto, incluidos los ámbitos reducidos para el mismo sujeto.
  No reutilices el cliente anterior después de un cambio de autorización.
- `target_id` identifica el servidor. Es obligatorio con un almacén personalizado cuando
  el servidor no es una URL, por ejemplo, un subproceso de stdio.

Autentica y autoriza antes de buscar datos privados almacenados en caché. Un TTL
no prolonga la validez de una credencial, y `cacheScope` no reemplaza
los controles de acceso por recurso. El texto de perfil y los valores de contexto de este laboratorio
son datos de prueba; el laboratorio no implementa un validador de tokens ni un servicio de permisos.

> [!WARNING]
> `share_public=True` sirve las entradas que el servidor marcó como `"public"` a cada
> partición que también lo habilite. Habilítalo solo para servidores en los que confíes para
> etiquetar correctamente sus resultados. Un resultado privado mal etiquetado se filtraría
> entre usuarios. Las entradas privadas nunca se comparten, sea cual sea esta configuración.

## Contar las solicitudes que llegan al servidor

Una prueba de caché que solo inspecciona el estado del cliente puede pasar aunque el cliente siga
llamando al servidor o sirva los datos de una persona que llama a otra. El servidor del laboratorio
registra cada solicitud que reciben sus controladores, como pares `(method, cursor or
URI)` en `Counters.requests`. El puerto de TypeScript conserva el mismo registro
en `RequestLog`. Cada prueba verifica ese registro y usa un reloj de prueba
en vez de esperar a que venza un TTL.

| Escenario | Solicitudes que llegan al servidor | Prueba de Python | Prueba de TypeScript |
| --- | --- | --- | --- |
| Lectura en frío | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Lectura en caliente dentro del TTL | 0 más | La misma prueba | La misma prueba |
| Lectura vencida | 1 más en la siguiente lectura. El vencimiento por sí solo no envía nada. | La misma prueba | La misma prueba |
| Cursores distintos | 1 para la primera página y luego 1 por cada llamada de continuación, incluso si se repite un cursor | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Cursor vacío `""` | 1, enviado como cursor. No se sirve la primera página almacenada en caché. | La misma prueba de Python y [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Cambio de persona que llama en un almacén compartido | 1 por contexto de autorización para el perfil privado, es decir, 2 para dos personas. Ninguna llega a ver la entrada de la otra. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| La lista de recursos cambia mientras la lista sigue vigente | 1 más, una sola vez. Las lecturas posteriores vuelven a ser en caliente y las entradas de lectura permanecen en caché. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Recurso actualizado | 1 más solo para ese URI | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Intercambio MRTR o reintento sembrado | Cada ronda, siempre: 2 por lectura completada, 1 por reintento sembrado | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

En el [puerto de TypeScript](typescript/README.md) hay algunas diferencias que puedes
observar en los recuentos. Su cliente recorre todas las páginas en una llamada
`listResources()` sin cursor y almacena en caché la lista combinada, así que una lista en frío envía dos
solicitudes aquí. No expulsa las páginas almacenadas en caché con `-32602`, así que el laboratorio las actualiza
por su cuenta. Su `readResource()` también almacena en caché un resultado obtenido mediante
`input_required`, así que el laboratorio de TypeScript ejecuta las rondas MRTR fuera de la caché.

### Medir por separado la estabilidad del prefijo de la instrucción

Un acierto en la caché del catálogo ahorra una solicitud MCP. La caché de instrucciones de un proveedor
de modelos ahorra otra cosa: reutiliza trabajo solo cuando el inicio de la instrucción es
exactamente igual byte por byte al de la vez anterior. Son dos cifras distintas, así que
mídela por separado.

[client.py](../../../../04-PracticalImplementation/caching/client.py) representa el catálogo para una instrucción del modelo con
`catalog_prompt_prefix()`. Conserva el orden del servidor y omite
todo lo que cambia en cada obtención. A lo largo de cinco turnos del modelo (en frío, en caliente, vencido,
después de un cambio en la lista y, luego, otra vez en caliente),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
registra ambas cifras:

| Medida | Resultado en cinco turnos | Motivo |
| --- | --- | --- |
| Tasa de aciertos en la caché del catálogo | 2 de 5 lecturas de la primera página | Tanto el vencimiento como el cambio de la lista obligan a volver a obtenerla. |
| Prefijo estable de la instrucción | 1 prefijo distinto | El contenido del catálogo no cambió, así que volver a obtenerlo genera los mismos bytes. |
| Prefijo con una marca de tiempo de obtención | 5 prefijos distintos | Un valor volátil impide reutilizar la caché de instrucciones, incluso cuando hay un acierto en la caché. |

Una tasa baja de aciertos en el catálogo no tiene por qué impedirte reutilizar la caché de instrucciones, y
una tasa alta no lo garantiza. Práctica: genera el texto dirigido al modelo solo a partir del
contenido del catálogo, en un orden estable, y mantén las marcas de tiempo y los ID de solicitud
fuera del prefijo de la instrucción. El almacenamiento en caché de instrucciones corresponde al proveedor del modelo,
no a MCP, y este laboratorio no llama a un modelo ni mide la caché de un proveedor.

### Demostrar que la prueba de aislamiento puede fallar

Práctica: después de escribir una prueba de aislamiento, rompe el código que protege
y comprueba que la prueba falle por el motivo esperado. En
[client.py](../../../../04-PracticalImplementation/caching/client.py), haz que `cache_partition()` devuelva la misma cadena para
todos los contextos y luego ejecuta:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Ahora Bob recibe el perfil almacenado en caché de Alice y la prueba falla. El resultado
incluye:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Deshaz el cambio y vuelve a ejecutar la prueba antes de continuar. Una prueba que sigue
pasando con una partición constante no demuestra que las personas que llaman estén aisladas.

## Validar el comportamiento

Las [pruebas de almacenamiento en caché](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) ejecutan clientes
reales del SDK contra este servidor. Usan un reloj de prueba en lugar de esperar. Verifican que:


- Se respeta la indicación de la lista hasta que haya transcurrido exactamente `ttlMs`; después, se vuelve a obtener.
- Las páginas de continuación siempre llegan al servidor y un cursor obsoleto expulsa la
  primera página almacenada en caché.
- `ttlMs: 0`, `refresh` y `bypass` se comportan según lo descrito en la tabla anterior.
- En un almacén compartido, una segunda entidad principal vuelve a obtener los resultados privados. Con
  `share_public` habilitado en ambos clientes, se reutilizan los resultados públicos, pero
  no los privados.
- El mismo sujeto reutiliza una entrada privada solo con el mismo contexto de autorización.
  Unos alcances reducidos, una credencial rotada, una revisión de política
  modificada o un inquilino distinto obligan a realizar una lectura nueva, incluso con `share_public=True`.
- Las lecturas en frío, en caliente y vencidas, los cursores distintos, un cambio de persona que llama, un cambio en la lista,
  una actualización de recurso y las rondas MRTR envían exactamente las solicitudes de la
  [tabla de recuento de solicitudes](#count-the-requests-that-reach-the-server).
- La estabilidad del prefijo de la instrucción se mide por separado de la tasa de aciertos en la caché del catálogo:
  un prefijo en cinco turnos, mientras que solo dos de ellos aciertan en la caché.
- El cliente documentado imprime el resultado que se mostró antes.

Las [pruebas de paginación](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) comprueban que
un cursor vacío y un cursor omitido se gestionen por separado.

Desde este directorio, ejecuta la suite de Python:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Para ejecutar los mismos escenarios en TypeScript, sigue el
[puerto de TypeScript](typescript/README.md).

## Sigue aprendiendo

**Comprobación:** Un servidor devuelve `ttlMs: 300000` para `tools/list`. ¿Debe tu
cliente llamar a `tools/list` cada cinco minutos? No. El TTL le indica al cliente cuánto
tiempo se mantiene vigente su copia. Vuelve a obtener la lista cuando la necesites y la
copia esté obsoleta.

A continuación, aprende cómo los eventos de cambio sustituyen al sondeo en la
[lección sobre suscripciones](../../03-GettingStarted/19-subscriptions/README.md), o
vuelve a la [implementación práctica](../README.md).

## Procedencia de las fuentes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py` y `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` y `@modelcontextprotocol/server@2.4.0`
  para el [puerto de TypeScript](typescript/README.md).
- [Especificación de almacenamiento en caché](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  y el [registro de cambios del 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Especificación de paginación](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->