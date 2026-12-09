# Ejecuta la misma llamada en dos réplicas reales

> Esta lección está dirigida a [la especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta lección optativa amplía [el laboratorio 10, estrategias de implementación](../README.md). Empezarás con
dos servidores MCP como procesos independientes del sistema operativo, colocarás un proxy round-robin
delante de ellos y les darás un almacén compartido. Luego interrumpirás uno
deliberadamente y comprobarás que quien hace la llamada no lo nota.

Imagina un guardarropa con dos encargados y un perchero. El número de tu ficha está
en el perchero, no en la memoria de un encargado, así que cualquiera de los dos puede buscar tu
abrigo. El encargado comprueba que la ficha sea tuya. Si uno de ellos
se toma un descanso, el otro sigue trabajando con el mismo perchero.

Reserva entre 45 y 60 minutos para la parte local. La parte de Azure es opcional.

## Lo que aprenderás

- Por qué un servidor 2026-07-28 no necesita afinidad de sesión y qué la reemplaza.
- Cómo un identificador emitido por el servidor sigue vinculado a quien lo creó, en
  cada réplica.
- Cómo reintentar de forma segura si una réplica muere después de confirmar la operación: un nuevo
  `id`, la misma clave de operación de la aplicación y ningún efecto secundario duplicado.
- Cómo un `traceparent` de W3C `_meta` permite unir intervalos de distintas
  réplicas.
- Cómo medir la latencia en frío y en caliente, las llamadas por réplica y las operaciones del
  almacén, y luego convertir los recuentos en una *estimación*.
- Por qué una `subscriptions/listen` transmisión prolongada y los límites de tiempo de ejecución sin servidor apuntan en
  direcciones distintas.

## Requisitos previos

- Completa [las solicitudes sin estado y los identificadores explícitos](../../../03-GettingStarted/17-stateless-core/README.md).
  En este laboratorio trasladarás las réplicas en proceso a procesos reales.
- Lee [las suscripciones y los eventos de cambio](../../../03-GettingStarted/19-subscriptions/README.md)
  para ver la tabla comparativa más adelante en este laboratorio.
- CPython 3.13.17 (la versión objetivo del curso) y `mcp==2.3.0`. Las ejecuciones registradas
  de abajo usaron CPython 3.13.14 en Windows.
- Para la parte local no hacen falta Docker, una cuenta en la nube, una API de modelos ni credenciales.

## Cómo encaja el entorno de prueba

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Archivo | Función |
| --- | --- |
| `server.py` | Una réplica. HTTP Streamable sin estado `MCPServer` con respuestas JSON. Herramientas `create_basket`, `add_item`, y `view_basket`. Asocia un token bearer con una entidad, añade `x-replica` y `x-replica-pid` encabezados de respuesta, y expone `/healthz`. |
| `balancer.py` | Un proxy inverso pequeño de round-robin. Nunca fija a quien llama a una réplica. Si no puede conectarse, prueba con la siguiente réplica. Si una réplica muere después de que se envió la solicitud, devuelve `502` con `x-upstream-error: after-send`, porque no puede saber si la herramienta confirmó la operación. |
| `fleet.py` | Inicia ambas réplicas y el balanceador en puertos de loopback efímeros, espera a que `/healthz` haya un plazo límite y termina o reinicia una réplica. |
| `client.py` | Ejecuta el escenario, registra qué réplica atendió cada solicitud, reintenta de forma segura e imprime las mediciones. |
| `cost_estimate.py` | Convierte los recuentos medidos en una estimación de costos etiquetada. |
| `test_two_replicas.py` | Siete pruebas que demuestran las invariantes. |
| `Dockerfile`, `../infra/` | Implementación opcional en Azure Container Apps. Los autores del curso no la ejecutaron. |

El balanceador es un proceso independiente, no un round-robin del lado del cliente. Un
bucle en el cliente podría elegir las réplicas, pero entonces el cliente conocería
las réplicas, justo lo que oculta un balanceador de carga real. Con un proxy,
el cliente ve una sola URL, como ocurriría en Azure.

## Ejecútalo

Desde la raíz del repositorio:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

En macOS o Linux, usa `python3` si `python` no está en tu ruta.

### Salida esperada

Los ID de proceso, los puertos, los ID de traza y los tiempos varían en cada ejecución. El orden de las réplicas
puede empezar con `B`. Esto corresponde a una ejecución registrada:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Cada `[A#9:502 -> B#10:200]` registro enumera la réplica, la solicitud JSON-RPC `id`y
el estado HTTP de cada intento. El código de salida de Windows para un proceso terminado es
`1`. El código de salida `70` proviene del gancho de prueba que bloquea una réplica después de que
confirma la operación.

## Por qué no se necesita afinidad de sesión

La especificación hace que MCP sea un protocolo sin estado. En
[Sin estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
los servidores **NO DEBERÍAN** exigir que un cliente reutilice la misma conexión o
el mismo proceso, y el estado que abarca varias solicitudes **DEBE** referenciarse mediante un
identificador explícito que el cliente envía con cada solicitud. El transporte
[HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
eliminó las sesiones a nivel de protocolo, así que no hay ningún `Mcp-Session-Id` por el que enrutar.

Eso deja dos tareas para tu código:

1. **Mantener el estado fuera del proceso.** Ambas réplicas abren el mismo archivo SQLite.
   Cada llamada a una herramienta abre su propia transacción breve, y las escrituras usan
   `BEGIN IMMEDIATE`, para que los dos procesos nunca intercalen una escritura a medias.
2. **Autorizar cada uso de un identificador.** `create_basket` devuelve un
   impredecible `basket_id`, y el almacén registra quién es la entidad propietaria
   del identificador. `view_basket` y `add_item` buscan la cesta *y* la entidad propietaria. bob
   recibe la misma `Basket unavailable` respuesta tanto para la cesta de otra persona como para una
   cesta que no existe, así que el error no confirma que el identificador sea
   real.

Como ambas tareas residen en el código y los datos, la configuración de Azure Container Apps para
[la afinidad de sesión](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
se mantiene en su valor predeterminado, `none`.

## Reiniciar una réplica y conservar el estado

`fleet.kill("A")` termina el proceso de la réplica A. El intento de conexión del balanceador
falla, así que envía la solicitud a B, que lee la cesta del almacén.
`fleet.restart("A")` inicia un proceso nuevo con un nuevo ID de proceso y un nuevo
puerto, y se informa al balanceador de la nueva dirección. Luego, la réplica A reiniciada atiende una
cesta cuya creación nunca vio. Esa es la propiedad de escalado horizontal: ninguna réplica
es propietaria de nada.

## Reintentar sin duplicar los efectos secundarios

El fallo peligroso ocurre cuando una réplica confirma la operación y luego muere antes de
responder. El gancho de prueba hace exactamente eso para la `cheese` llamada:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Dos reglas hacen que el reintento sea seguro:

- **Un nuevo `id` JSON-RPC para cada intento.** El `id` solo asocia una respuesta
  con su solicitud. La especificación exige que sea distinto de cualquier solicitud
  a cuya respuesta el emisor todavía esté esperando, y no indica si el trabajo
  ya se realizó. El SDK asigna un `id` nuevo para cada intento, así que no
  uses el `id` para detectar duplicados.
- **La misma clave de operación para la misma intención.** `add_item` y
  `create_basket` exige una `operation_key`. El almacén guarda cada clave por
  entidad, con una huella digital de los argumentos y el resultado, en la misma
  transacción que el cambio. Si se repite con los mismos argumentos, devuelve el
  resultado guardado con `replayed: true`. Si se repite con *argumentos* distintos, se
  rechaza con `Operation key already used for a different request`.

`client.py` solo reintenta herramientas de solo lectura o llamadas que incluyan una clave de operación.
Las claves y las cestas caducan, así que el almacén tiene un tamaño acotado.

## Correlacionar trazas entre réplicas

La especificación reserva el `traceparent`, `tracestate`y `baggage` las claves
en [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
para W3C Trace Context. `client.py` envía un único ID de traza para toda la `cheese`
operación y un nuevo ID de intervalo para cada intento:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

El balanceador registra el ID de traza que reenvió, y cada réplica escribe una línea
`tool_call` de registro JSON con `trace_id`, `parent_span_id`, `jsonrpc_id`y
`operation_key`. En la salida esperada, la réplica A registró el intento confirmado
y la réplica B registró la repetición, ambos bajo la traza
`ba68082fee58d280957fa593d06a6a0d`. Busca ese ID y encontrarás ambos intervalos.
Un `traceparent` mal formado se ignora, y la réplica inicia una traza nueva.

Este laboratorio escribe líneas de registro en vez de exportar intervalos de OpenTelemetry, así que
puedes leerlas sin un colector. Los nombres de campo coinciden con los que
enviaría un exportador.

## Medir la latencia, las llamadas y las operaciones del almacén

La tabla de latencia tiene una fila por proceso *de réplica*, para que una réplica reiniciada
tenga una fila nueva:

- **Inicio, ms**: desde la creación del proceso hasta que está `/healthz`.
- **Frío, ms**: la primera solicitud MCP que atendió ese proceso.
- **Mediana cálida, ms**: la mediana del resto.
- **Solicitudes** y **operaciones del almacén**: contadas por el cliente, por la ruta de cada
  réplica `/stats` y por las líneas de registro. Las pruebas comprueban que los
  tres recuentos coincidan.

Son mediciones de loopback en una sola máquina. Muestran dónde se emplea el tiempo,
por ejemplo, en el inicio del intérprete, pero no representan la latencia en la nube. Las pruebas comprueban
invariantes, no umbrales de tiempo: ambas réplicas atendieron solicitudes y el estado se conservó.

## Estimar los costos a partir de lo que mediste

`cost_estimate.py` es una **estimación**, etiquetada como práctica de ingeniería. No
es una factura, una lista de precios ni un requisito del protocolo:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

El curso no incluye precios porque cambian y dependen de la región y la
moneda. Copia `prices.example.json` a `prices.json`, completa los precios unitarios
de las páginas de precios de Azure enlazadas y ejecuta:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

La estimación usa tamaños de vCPU y memoria que coinciden con `infra/main.bicep`. No
resta la asignación gratuita mensual, porque la comparten todas las
aplicaciones de tu suscripción. El escalado lineal sobrestima el cómputo de una aplicación con mucha actividad y
lo subestima cuando `minReplicas` mantiene réplicas inactivas en ejecución, así que, si implementas la aplicación, compáralo
con cifras reales.

## Transmisiones de larga duración frente a límites del alojamiento

Las llamadas breves a herramientas funcionan en casi cualquier alojamiento. Una `subscriptions/listen` transmisión es
distinta: es una solicitud cuya respuesta permanece abierta.

| Pregunta | `subscriptions/listen` (protocolo) | Azure Container Apps | Azure Functions, desencadenador HTTP |
| --- | --- | --- | --- |
| ¿Cuánto puede durar una solicitud? | No hay un máximo del protocolo. La transmisión permanece abierta hasta que el cliente la cancela, el servidor la finaliza o se cierra el transporte. | La entrada [tiene un tiempo de espera de solicitud de 240 segundos](https://learn.microsoft.com/azure/container-apps/ingress-overview). La entrada prémium, que se ejecuta en un perfil de carga de trabajo dedicado con facturación, añade un [tiempo de espera de solicitud inactiva de 4 a 30 minutos](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ((4 por defecto).). | Una función con desencadenador HTTP debe responder en [230 segundos](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) en todos los planes. Después, quien llama recibe `502` mientras la función sigue ejecutándose. |
| Límite de ejecución independiente | Ninguno. | Ninguno por solicitud, aparte de la entrada. Las réplicas se ejecutan hasta que se reducen. | Tiempo de espera de la función: en el plan Consumption, 5 minutos por defecto y 10 como máximo. En Flex Consumption, Premium y Dedicated: 30 minutos por defecto. |
| ¿Qué ocurre cuando la transmisión termina inesperadamente? | El [transporte se cierra sin un resultado de finalización](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). El cliente puede volver a conectarse, debe enviar `subscriptions/listen` de nuevo y debería obtener el estado actual, porque las notificaciones perdidas no se reproducen. | Se aplican las mismas reglas del protocolo. Una reducción de escala o una nueva revisión también puede terminar las transmisiones abiertas. | Se aplican las mismas reglas del protocolo; esto sucede con mucha más frecuencia. |
| Adecuación para este laboratorio | No se usa. Las herramientas de este laboratorio son llamadas breves. | Adecuado para llamadas breves. Las transmisiones largas requieren un cliente que se reconecte y vuelva a obtener los datos. | Las llamadas breves funcionan. Una transmisión de escucha de larga duración no se ajusta al límite de HTTP. |

Los límites del alojamiento son hechos de la plataforma. Aceptar reconexiones frecuentes es una
práctica de ingeniería, no un requisito del protocolo. No se ha verificado si el límite de 240 segundos de
Container Apps interrumpe una transmisión que sigue enviando eventos
en este caso. Pruébalo en tu propia implementación antes de depender de ello.

## Opcional: implementar en Azure Container Apps con un presupuesto limitado

> [!IMPORTANT]
> **IMPLEMENTACIÓN NO VERIFICADA.** Los autores del curso compilaron y validaron
> `infra/main.bicep` con Bicep CLI 0.49.2, pero no crearon la imagen ni
> impleméntalo. Los pasos crean recursos facturables: un registro de contenedores
> Básico, una cuenta de almacenamiento, un área de trabajo de Log Analytics y una
> aplicación de contenedor. Un presupuesto envía alertas, pero no detiene el gasto, y los datos
> de costos pueden tardar entre 8 y 24 horas. Elimina todo cuando termines.

`infra/main.bicep` mantiene pequeño el despliegue:

- `minReplicas: 0` de forma predeterminada, así la aplicación [se escala a cero](https://learn.microsoft.com/azure/container-apps/scale-app)
  y no genera cargos por uso mientras está inactiva.
- `maxReplicas: 2`, el máximo que permite la plantilla.
- Afinidad de sesión `none`, modo de revisión única y 0.25 vCPU con 0.5 GiB por
  réplica.
- Un límite diario de ingesta y una retención de 30 días para Log Analytics.
- Un presupuesto mensual con alertas al 50 % y al 90 % del costo real, y al 100 % del
  costo previsto.
- La imagen se extrae mediante una identidad administrada, y se pasan tokens de portador
  aleatorios como secreto. El servidor se niega a iniciarse fuera de loopback con los
  tokens de prueba públicos.

> [!WARNING]
> La plantilla monta el archivo SQLite desde un recurso compartido de Azure Files. Esto mantiene
> este ejercicio limitado a una sola pieza móvil, pero SQLite sobre un sistema de archivos de red
> solo es seguro con poca concurrencia, según la
> [propia guía de SQLite](https://www.sqlite.org/useovernet.html). Para el tráfico
> real, coloca el mismo contrato de almacenamiento en una base de datos administrada.

Implementa con PowerShell 7 y la CLI de Azure. `az acr build` compila la imagen en
Azure, así que no necesitas Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

El script imprime la URL de MCP y establece `TWO_REPLICAS_TOKEN` y
`TWO_REPLICAS_BOB_TOKEN` en tu sesión de PowerShell sin imprimirlos.

Para medir dos réplicas activas, eleva el mínimo solo mientras realizas la medición:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Para medir un arranque en frío, espera hasta que la aplicación se haya escalado a cero. La reducción
de escala ocurre después de un período de espera, así que compruébalo con
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Luego vuelve a ejecutar el cliente. Su primera solicitud incluye el inicio de la réplica.

Los nombres de las réplicas provienen de la variable de entorno `CONTAINER_APP_REPLICA_NAME`.
Las operaciones de almacenamiento y la correlación de trazas provienen de los
[registros de consola en Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Mide el costo real en el portal de Azure: abre **Administración de costos** > **Análisis de
costos**, establece el ámbito en tu grupo de recursos, agrupa por **Medidor** y usa
la granularidad diaria. Compáralo con el resultado de `cost_estimate.py` y ajusta
tus supuestos. Espera un día a que lleguen los datos.

Elimina todo:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

El segundo comando imprime `false` cuando termina la eliminación.

## Verificar

Ejecuta las pruebas desde `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Resultado esperado: `7 passed`. Cada prueba inicia su propio par de réplicas, así que la
suite tarda uno o dos minutos. Añade `-s` para ver la tabla de latencia.

| Criterio | Prueba |
| --- | --- |
| Las llamadas alternan entre dos procesos y un identificador de una réplica funciona en la otra sin encabezado de sesión | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Se deniega el acceso a otro principal en ambas réplicas, y una solicitud sin token obtiene `401` | `test_other_principal_is_denied_on_either_replica` |
| Finaliza la réplica que creó un identificador, sigue trabajando en la otra, reiníciala y lee el mismo estado en ambas; se sigue denegando el acceso a bob | `test_recycling_a_replica_preserves_authorized_state` |
| Un fallo después de confirmar se reintenta con un nuevo `id` JSON-RPC y la misma clave de operación, sin duplicar el elemento; se rechaza volver a usar la clave con argumentos diferentes | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un ID de traza vincula el balanceador y ambas réplicas; un `traceparent` con formato incorrecto inicia una nueva traza | `test_traceparent_correlates_spans_across_replicas` |
| Se miden la latencia en frío y en caliente, las solicitudes por réplica y las operaciones de almacenamiento, se cuentan de tres maneras y se usan en una estimación etiquetada | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Una réplica vinculada fuera de loopback rechaza los tokens de prueba públicos | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Comprueba lo que aprendiste:

- ¿Por qué el balanceador puede conmutar por error ante un error de conexión, pero no después de haber
  enviado la solicitud?
- ¿Qué saldría mal si el reintento reutilizara la clave de operación, pero cambiara el
  elemento?
- ¿Qué cifras de la tabla cambiarían en Azure y cuáles permanecerían
  iguales?

## Procedencia de las fuentes

Especificación (2026-07-28):

- [Ausencia de estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  y [contexto de traza `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transporte HTTP transmisible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Suscripciones y cancelación](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK de Python `mcp==2.3.0`
([versión](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()` y `streamable_http_app()` con
  `stateless_http=True` y `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` lleva el `_meta` del cliente, incluido
  `traceparent`: `src/mcp/server/mcpserver/context.py` y
  `src/mcp/server/context.py`.
- Un nuevo `id` JSON-RPC por solicitud: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Un `502` del balanceador aparece como `MCPError` con el código `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, en Microsoft Learn:

- [Información general sobre la entrada](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinidad de sesión](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
  y [configuración de entrada del entorno](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Reglas de escalado y límites de réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondas de estado](https://learn.microsoft.com/azure/container-apps/health-probes)
  y [montajes de almacenamiento de Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturación y concesión gratuita](https://learn.microsoft.com/azure/container-apps/billing)
  y [variables de entorno integradas](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tiempos de espera de Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  y [límites de los desencadenadores HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Crear presupuestos](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  y [límite diario de Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Precios: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/) y
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Los autores del curso compilaron y analizaron con lint `infra/main.bicep` (Bicep CLI 0.49.2,
sin advertencias) y analizaron `infra/deploy.ps1` sin errores. No se verificaron: la
implementación de la plantilla, la compilación de la imagen, la ejecución del script de implementación,
el bloqueo de SQLite en Azure Files, la eliminación del presupuesto, las consultas KQL, el costo real
ni cómo Container Apps o Functions gestionan un flujo `subscriptions/listen`
prolongado.

## Qué sigue

Vuelve al [laboratorio 10, estrategias de implementación](../README.md) o lee
[escalar una aplicación MCP sin estado](../../../05-AdvancedTopics/mcp-scaling/README.md)
para conocer patrones de producción.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->