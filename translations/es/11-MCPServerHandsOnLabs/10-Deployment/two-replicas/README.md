# Ejecuta la misma llamada en dos réplicas reales

> Esta lección se centra en [especificación MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este módulo optativo amplía [laboratorio 10, estrategias de implementación](../README.md). Empiezas con
dos servidores MCP como procesos independientes del sistema operativo, colocas un proxy round-robin
delante de ellos y les das un almacén compartido. Después haces que uno de ellos falle
a propósito y compruebas que quien llama no lo nota.

Piensa en un guardarropa atendido por dos personas y con un mismo perchero. El número de tu resguardo está
en el perchero, no en la memoria de quien te atiende, así que cualquiera puede recoger tu
abrigo. Aun así, quien te atiende comprueba que el resguardo sea tuyo. Si una persona
se toma un descanso, la otra sigue trabajando con el mismo perchero.

Reserva entre 45 y 60 minutos para la parte local. La parte de Azure es opcional.

## Qué aprenderás

- Por qué un servidor 2026-07-28 no necesita afinidad de sesión y qué la reemplaza.
- Cómo un identificador emitido por el servidor sigue vinculado a quien lo creó en
  cada réplica.
- Cómo reintentar de forma segura si una réplica muere después de confirmar la operación: un nuevo JSON-RPC
  `id`, la misma clave de operación de la aplicación y ningún efecto secundario duplicado.
- Cómo un W3C `traceparent` en `_meta` permite unir trazas de distintas
  réplicas.
- Cómo medir la latencia en frío y en caliente, las llamadas por réplica y las operaciones del
  almacén, y después convertir los recuentos en una estimación de *costes*.
- Por qué una `subscriptions/listen` transmisión larga y los límites de tiempo de las plataformas sin servidor tiran en
  direcciones distintas.

## Requisitos previos

- Completa [solicitudes sin estado e identificadores explícitos](../../../03-GettingStarted/17-stateless-core/README.md).
  En este laboratorio, las réplicas en proceso se trasladan a procesos reales.
- Lee [suscripciones y eventos de cambio](../../../03-GettingStarted/19-subscriptions/README.md)
  para consultar más adelante en este laboratorio la tabla comparativa.
- CPython 3.13.17 (la versión objetivo del curso) y `mcp==2.3.0`. Las ejecuciones registradas
  a continuación usaron CPython 3.13.14 en Windows.
- No se necesita Docker, una cuenta en la nube, una API de modelos ni credenciales para la parte local.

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
| `server.py` | Una réplica. HTTP Streamable sin estado `MCPServer` con respuestas JSON. Herramientas `create_basket`, `add_item`, y `view_basket`. Asocia un token de portador a una entidad, añade `x-replica` y `x-replica-pid` encabezados de respuesta y expone `/healthz`. |
| `balancer.py` | Un pequeño proxy inverso round-robin. Nunca fija a quien llama a una réplica. Si no puede conectarse, prueba con la siguiente réplica. Si una réplica muere después de que se envíe la solicitud, devuelve `502` con `x-upstream-error: after-send`, porque no puede saber si la herramienta confirmó la operación. |
| `fleet.py` | Inicia ambas réplicas y el balanceador en puertos de loopback efímeros, espera `/healthz` con un límite de tiempo y termina o reinicia una réplica. |
| `client.py` | Ejecuta el escenario, registra qué réplica atendió cada solicitud, reintenta de forma segura e imprime las mediciones. |
| `cost_estimate.py` | Convierte los recuentos medidos en una estimación de costes etiquetada. |
| `test_two_replicas.py` | Siete pruebas que demuestran los invariantes. |
| `Dockerfile`, `../infra/` | Implementación opcional en Azure Container Apps. Los autores del curso no la ejecutaron. |

El balanceador es un proceso independiente, en lugar de un round-robin del lado del cliente. Un
bucle del lado del cliente podría elegir las réplicas, pero entonces el cliente conocería
las réplicas, justo lo que oculta un balanceador de carga real. Con un proxy,
el cliente ve una sola URL, como ocurriría en Azure.

## Ejecución

Desde la raíz del repositorio:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

En macOS o Linux, usa `python3` si `python` no está en tu ruta de búsqueda.

### Salida esperada

Los identificadores de proceso, puertos, identificadores de traza y tiempos cambian en cada ejecución. El orden de las réplicas
puede empezar por `B`. Esto corresponde a una ejecución registrada:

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

Cada `[A#9:502 -> B#10:200]` registro enumera la réplica, el `id`JSON-RPC y
el estado HTTP de cada intento. El código de salida de Windows para un proceso terminado es
`1`. El código de salida `70` proviene del gancho de prueba que bloquea una réplica después de que
confirma la operación.

## Por qué no se necesita afinidad de sesión

La especificación define MCP como un protocolo sin estado. En
[Ausencia de estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
los servidores **NO DEBERÍAN** exigir que un cliente reutilice la misma conexión o el mismo
proceso, y el estado que abarque varias solicitudes **DEBE** referenciarse mediante un
identificador explícito que el cliente envía en cada solicitud. El
[transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
eliminó las sesiones a nivel de protocolo, así que no hay ningún `Mcp-Session-Id` por el que enrutar.

Eso deja dos tareas para tu código:

1. **Mantener el estado fuera del proceso.** Ambas réplicas abren el mismo archivo SQLite.
   Cada llamada a una herramienta abre su propia transacción breve, y las escrituras usan
   `BEGIN IMMEDIATE`, así que los dos procesos nunca intercalan escrituras a medias.
2. **Autorizar cada uso de un identificador.** `create_basket` devuelve un
   impredecible `basket_id`, y el almacén registra la entidad propietaria
   de este. `view_basket` y `add_item` buscan la cesta *y* su propietario. bob
   recibe la misma `Basket unavailable` respuesta tanto para la cesta de otra persona como para una
   cesta que no existe, de modo que el error no confirma que el identificador sea
   real.

Como ambas tareas se resuelven en el código y los datos, la opción de Azure Container Apps para
[afinidad de sesión](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
se mantiene en su valor predeterminado, `none`.

## Reciclar una réplica y conservar el estado

`fleet.kill("A")` termina el proceso de la réplica A. El intento de conexión del balanceador
falla, así que envía la solicitud a B, que lee la cesta del almacén.
`fleet.restart("A")` inicia un proceso nuevo con un identificador de proceso nuevo y un
puerto nuevo, y se informa al balanceador de la nueva dirección. Después, la réplica A reiniciada atiende una
cesta que nunca vio crear. Esa es la propiedad de escalado horizontal: ninguna réplica
es propietaria de nada.

## Reintentar sin duplicar efectos secundarios

El fallo peligroso ocurre cuando una réplica confirma la operación y muere antes de
responder. El gancho de prueba hace exactamente eso con la llamada `cheese` :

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

- **Un JSON-RPC nuevo `id` para cada intento.** El `id` solo empareja una respuesta
  con su solicitud. La especificación exige que sea distinto de cualquier solicitud
  a cuya respuesta el emisor siga esperando, y no dice nada sobre si el trabajo
  ya se realizó. El SDK asigna un `id` nuevo en cada intento, así que no
  uses el `id` para detectar duplicados.
- **La misma clave de operación para la misma intención.** `add_item` y
  `create_basket` exigir un `operation_key`. El almacén guarda cada clave, por
  entidad, junto con una huella digital de los argumentos y el resultado, en la misma
  transacción que el cambio. Si se repite con los mismos argumentos, devuelve el
  resultado guardado con `replayed: true`. Si se repite con *argumentos* distintos, se
  rechaza con `Operation key already used for a different request`.

`client.py` solo reintenta herramientas de solo lectura o llamadas que incluyan una clave de operación.
Las claves y las cestas caducan, así que el almacén mantiene un tamaño acotado.

## Correlacionar trazas entre réplicas

La especificación reserva `traceparent`, `tracestate`, y las claves `baggage` de
para W3C Trace Context. [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
envía un único ID de traza para toda la `client.py` operación y un ID de intervalo nuevo para cada intento: `cheese`
El balanceador registra el ID de traza que reenvió, y cada réplica escribe una línea de registro JSON

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

con el
`tool_call` , y `trace_id`, `parent_span_id`, `jsonrpc_id`. En la salida esperada, la réplica A registró el intento confirmado
`operation_key`y la réplica B registró la repetición, ambas bajo la traza
. Busca ese ID y obtendrás ambos intervalos.
`ba68082fee58d280957fa593d06a6a0d`Se ignora un
mal formado y la réplica inicia una traza nueva. `traceparent` Este laboratorio escribe líneas de registro en lugar de exportar intervalos de OpenTelemetry, así que puedes

leerlas sin un recopilador. Los nombres de los campos coinciden con los que
enviaría un exportador.
Medir latencia, llamadas y operaciones del almacén

## La tabla de latencia tiene una fila por proceso de réplica

en ejecución *, así que una réplica reiniciada*, tiene una fila nueva:
Inicio, ms

- **desde que se crea el proceso hasta que está en buen estado**: Frío, ms `/healthz`.
- **la primera solicitud MCP atendida por ese proceso.**: p50 en caliente, ms
- **la mediana del resto.**: Solicitudes
- **y** operaciones del almacén **contabilizadas por el cliente, por la**: ruta de cada réplica
  y por las líneas de registro. Las pruebas comprueban que las `/stats` tres cifras coincidan.
  Son mediciones de loopback en una sola máquina. Muestran en qué se emplea el tiempo,

como el inicio del intérprete, pero no representan la latencia en la nube. Las pruebas comprueban
invariantes, no umbrales de tiempo: ambas réplicas atendieron solicitudes y el estado persistió.
Estimar los costes a partir de lo que mediste

## es una

`cost_estimate.py` estimación **identificada como práctica de ingeniería. No**, es una factura, una lista de precios ni un requisito del protocolo:
El curso no incluye precios, porque cambian y dependen de la región y la

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

moneda. Copia
en `prices.example.json` , completa los precios unitarios `prices.json`consultando las páginas de precios de Azure enlazadas y ejecuta:
La estimación usa tamaños de vCPU y memoria que coinciden con

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

. No `infra/main.bicep`resta la asignación mensual gratuita, porque se comparte entre todas las
aplicaciones de tu suscripción. El escalado lineal sobreestima el cómputo para una aplicación con mucha carga y
lo subestima cuando
mantiene réplicas inactivas en ejecución, así que compara la estimación `minReplicas` con cifras reales si implementas la aplicación.
Transmisiones de larga duración frente a los límites del alojamiento

## Las llamadas breves a herramientas funcionan en casi cualquier plataforma. Una

transmisión es `subscriptions/listen` distinta: es una única solicitud cuya respuesta permanece abierta.
Pregunta

| protocolo | `subscriptions/listen` (Azure Container Apps) | Azure Functions, desencadenador HTTP | ¿Cuánto puede durar una solicitud? |
| --- | --- | --- | --- |
| Sin límite máximo en el protocolo. La transmisión permanece abierta hasta que el cliente la cancela, el servidor la termina o se cierra el transporte. | El tiempo de espera de las | solicitudes de entrada es de 240 segundos [. La entrada Premium, que se ejecuta en un perfil de carga de trabajo dedicado facturado, añade un](https://learn.microsoft.com/azure/container-apps/ingress-overview)tiempo de espera de inactividad de entre 4 y 30 minutos [(4 minutos de forma predeterminada).](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (Una función con desencadenador HTTP debe responder en un máximo de). | 230 segundos [en cualquier plan. Después de ese plazo, quien llama recibe](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) mientras la función sigue ejecutándose. `502` Límite de ejecución independiente |
| Ninguno. | Ninguno por solicitud, aparte del límite de entrada. Las réplicas se ejecutan hasta que se reducen a cero. | Tiempo de espera de la función: 5 minutos de forma predeterminada y 10 como máximo en Consumption. En Flex Consumption, Premium y Dedicated: 30 minutos de forma predeterminada. | ¿Qué ocurre cuando la transmisión termina inesperadamente? |
| El | transporte se cierra sin un resultado de finalización [. El cliente puede volver a conectarse, debe enviar](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)de nuevo y debería recuperar el estado actual, porque las notificaciones perdidas no se reproducen. `subscriptions/listen` Se aplican las mismas reglas del protocolo. El escalado hacia dentro o una nueva revisión también pueden terminar las transmisiones abiertas. | Se aplican las mismas reglas del protocolo, pero esto ocurre con mucha más frecuencia. | Adecuación para este laboratorio |
| No se usa. Las herramientas de este laboratorio son llamadas breves. | Adecuado para llamadas breves. Las transmisiones largas requieren un cliente que se reconecte y recupere el estado. | Las llamadas breves funcionan. Una transmisión de escucha de larga duración no se ajusta al límite HTTP. | Los límites de alojamiento son características de la plataforma. Aceptar reconexiones frecuentes es |

una práctica de ingeniería, no un requisito del protocolo. No se ha comprobado
aquí si el límite de 240 segundos de Container Apps interrumpe una transmisión que sigue enviando eventos.
Pruébalo en tu propia implementación antes de depender de ello.
Opcional: implementar en Azure Container Apps con un presupuesto limitado

## IMPLEMENTACIÓN NO VERIFICADA

> [!IMPORTANT]
> **Los autores del curso compilaron y analizaron con lint.** usando Bicep CLI 0.49.2, pero no crearon la imagen ni
> `infra/main.bicep` la desplegaron.
> impleméntalo. Los pasos crean recursos facturables: un registro de contenedores Basic
> una cuenta de almacenamiento, un área de trabajo de Log Analytics y una
> aplicación de contenedor. Un presupuesto envía alertas, pero no detiene el gasto, y los datos de costos
> pueden demorarse entre 8 y 24 horas. Elimina todos los recursos al terminar.

`infra/main.bicep` mantiene pequeña la implementación:

- `minReplicas: 0` de forma predeterminada, por lo que la aplicación [escala a cero](https://learn.microsoft.com/azure/container-apps/scale-app)
  y no tiene cargos por uso mientras está inactiva.
- `maxReplicas: 2`, el máximo que permite la plantilla.
- Afinidad de sesión `none`, modo de revisión única y 0,25 vCPU con 0,5 GiB por
  réplica.
- Un límite diario de ingesta de Log Analytics y una retención de 30 días.
- Un presupuesto mensual con alertas al 50 % y al 90 % del costo real y al 100 % del costo
  previsto.
- La imagen se obtiene mediante una identidad administrada y se pasan tokens de portador aleatorios como
  secreto. El servidor se niega a iniciarse fuera de loopback con los tokens
  de prueba públicos.

> [!WARNING]
> La plantilla monta el archivo SQLite desde un recurso compartido de Azure Files. Esto mantiene
> este ejercicio limitado a un solo componente variable, pero SQLite sobre un sistema de archivos de red
> solo es seguro con poca concurrencia, según
> [las propias directrices de SQLite](https://www.sqlite.org/useovernet.html). Para tráfico
> real, coloca el mismo contrato de almacenamiento en una base de datos administrada.

Implementa con PowerShell 7 y Azure CLI. `az acr build` compila la imagen en
Azure, así que no necesitas Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

El script imprime la URL de MCP y establece `TWO_REPLICAS_TOKEN` y
`TWO_REPLICAS_BOB_TOKEN` en tu sesión de PowerShell sin imprimirlos.

Para medir dos réplicas activas, aumenta el mínimo solo mientras realizas la medición:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Para medir un inicio en frío, espera hasta que la aplicación se haya escalado a cero. La reducción de escala
se produce después de un período de espera, así que compruébalo con
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Luego vuelve a ejecutar el cliente. Su primera solicitud incluye el inicio de la réplica.

Los nombres de las réplicas provienen de la `CONTAINER_APP_REPLICA_NAME` variable de entorno.
Las operaciones del almacén y la correlación de trazas provienen de
[los registros de consola en Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Mide el costo real en el portal de Azure: abre **Administración de costos** > **Análisis
de costos**, establece el ámbito en tu grupo de recursos, agrupa por **Métrica**, y usa
la granularidad diaria. Compárala con tu `cost_estimate.py` resultado y ajusta
tus estimaciones. Espera un día a que lleguen los datos.

Elimina todos los recursos:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

El segundo comando imprime `false` cuando finaliza la eliminación.

## Verificación

Ejecuta las pruebas desde `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Resultado esperado: `7 passed`. Cada prueba inicia su propio par de réplicas, por lo que el
conjunto tarda uno o dos minutos. Añade `-s` para ver la tabla de latencia.

| Criterio | Prueba |
| --- | --- |
| Las llamadas se alternan entre dos procesos y un identificador de una réplica funciona en la otra sin encabezado de sesión | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Se deniega el acceso a otra entidad en ambas réplicas y una solicitud sin token recibe `401` | `test_other_principal_is_denied_on_either_replica` |
| Termina la réplica que creó un identificador, sigue trabajando en la otra, reiníciala y lee el mismo estado en ambas; se sigue denegando el acceso a bob | `test_recycling_a_replica_preserves_authorized_state` |
| Un fallo después de la confirmación se reintenta con un nuevo JSON-RPC `id` y la misma clave de operación, sin duplicar elementos; se rechaza reutilizar la clave con argumentos distintos | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Un solo ID de traza vincula el balanceador y ambas réplicas; una solicitud mal formada `traceparent` inicia una nueva traza | `test_traceparent_correlates_spans_across_replicas` |
| Se miden la latencia en frío y en caliente, las solicitudes por réplica y las operaciones del almacén; se cuentan de tres maneras y se incluyen en una estimación etiquetada | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Una réplica vinculada fuera de loopback rechaza los tokens de prueba públicos | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Comprueba tu comprensión:

- ¿Por qué puede el balanceador conmutar por error ante un error de conexión, pero no después de haber
  enviado la solicitud?
- ¿Qué saldría mal si el reintento reutilizara la clave de operación, pero cambiara el
  elemento?
- ¿Qué cifras de la tabla cambiarían en Azure y cuáles se mantendrían
  iguales?

## Procedencia de las fuentes

Especificación (2026-07-28):

- [Sin estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  y [`_meta` contexto de traza](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transporte HTTP transmitible](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Suscripciones y cancelación](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK de Python `mcp==2.3.0`
([versión](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, y `streamable_http_app()` con
  `stateless_http=True` y `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` incluye la información del cliente `_meta`, incluidos
  `traceparent`: `src/mcp/server/mcpserver/context.py` y
  `src/mcp/server/context.py`.
- Un nuevo JSON-RPC `id` por solicitud: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Un `502` del balanceador se manifiesta como `MCPError` con el código `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, en Microsoft Learn:

- [Información general sobre la entrada](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinidad de sesión](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  y [configuración de entrada del entorno](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Reglas de escalado y límites de réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondas de estado](https://learn.microsoft.com/azure/container-apps/health-probes),
  y [montajes de almacenamiento de Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Facturación y crédito gratuito](https://learn.microsoft.com/azure/container-apps/billing)
  y [variables de entorno integradas](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tiempos de espera de Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  y [límites del desencadenador HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Crear presupuestos](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  y [límite diario de Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Precios: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), y
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Los autores del curso compilaron y verificaron con lint `infra/main.bicep` (Bicep CLI 0.49.2,
sin advertencias) y analizaron `infra/deploy.ps1` sin errores. No se verificaron: una
implementación de la plantilla, la compilación de la imagen, la ejecución del script de implementación,
el bloqueo de SQLite en Azure Files, la eliminación del presupuesto, las consultas KQL, el costo real
ni el comportamiento de Container Apps o Functions con una `subscriptions/listen`
transmisión larga.

## Qué sigue

Vuelve a [el laboratorio 10, estrategias de implementación](../README.md), o lee
[escalar una aplicación MCP sin estado](../../../05-AdvancedTopics/mcp-scaling/README.md)
para conocer patrones de producción.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->