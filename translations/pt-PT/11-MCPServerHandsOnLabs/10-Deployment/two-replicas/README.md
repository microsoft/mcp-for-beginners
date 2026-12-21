# Executar a mesma chamada em duas réplicas reais

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este módulo opcional prolonga o [laboratório 10, estratégias de implementação](../README.md). Começa por iniciar
dois servidores MCP como processos separados do sistema operativo, colocar um proxy de round-robin
à frente deles e dar-lhes um armazenamento partilhado. Depois avarias um deles de
propósito e verificas que o teu cliente não se apercebe.

Imagina um bengaleiro com dois funcionários e um cabideiro. O número do teu talão está
no cabideiro, não na memória de um funcionário, por isso qualquer um deles pode ir buscar o teu
casaco. O funcionário continua a verificar se o talão é teu. Se um funcionário
for fazer uma pausa, o outro continua a trabalhar a partir do mesmo cabideiro.

Reserva 45–60 minutos para a parte local. A parte do Azure é opcional.

## O que vais aprender

- Porque é que um servidor de 2026-07-28 não precisa de afinidade de sessão e o que a substitui.
- Como um identificador emitido pelo servidor continua associado ao cliente que o criou, em
  todas as réplicas.
- Como repetir em segurança quando uma réplica falha depois de confirmar a operação: um novo JSON-RPC
  `id`, a mesma chave de operação da aplicação e nenhum efeito secundário duplicado.
- Como um `traceparent` W3C `_meta` permite juntar spans de diferentes
  réplicas.
- Como medir a latência a frio e a quente, as chamadas por réplica e as operações do
  armazenamento e, depois, transformar as contagens numa *estimativa*.
- Porque é que um `subscriptions/listen` fluxo longo e os limites de tempo do serverless apontam em
  direções diferentes.

## Pré-requisitos

- Conclui [pedidos sem estado e identificadores explícitos](../../../03-GettingStarted/17-stateless-core/README.md).
  Neste laboratório, as réplicas em processo passam a ser processos reais.
- Lê [subscrições e eventos de alteração](../../../03-GettingStarted/19-subscriptions/README.md)
  para consultar a tabela comparativa mais adiante neste laboratório.
- CPython 3.13.17 (versão-alvo do curso) e `mcp==2.3.0`. As execuções registadas
  abaixo usaram CPython 3.13.14 no Windows.
- Não são necessários Docker, uma conta na nuvem, uma API de modelos nem credenciais para a parte local.

## Como se articulam os componentes da configuração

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

| Ficheiro | Função |
| --- | --- |
| `server.py` | Uma réplica. HTTP Streamable sem estado `MCPServer` com respostas JSON. Ferramentas `create_basket`, `add_item`, e `view_basket`. Associa um token bearer a um principal, adiciona `x-replica` e `x-replica-pid` cabeçalhos de resposta e expõe `/healthz`. |
| `balancer.py` | Um pequeno proxy inverso de round-robin. Nunca fixa um cliente a uma réplica. Se não conseguir estabelecer ligação, tenta a réplica seguinte. Se uma réplica falhar depois de o pedido ter sido enviado, devolve `502` com `x-upstream-error: after-send`, porque não consegue saber se a ferramenta confirmou a operação. |
| `fleet.py` | Inicia ambas as réplicas e o balanceador em portas de loopback efémeras, aguarda por `/healthz` com um prazo limite e termina ou reinicia uma réplica. |
| `client.py` | Executa o cenário, regista que réplica serviu cada pedido, repete em segurança e apresenta as medições. |
| `cost_estimate.py` | Transforma as contagens medidas numa estimativa de custos identificada como tal. |
| `test_two_replicas.py` | Sete testes que comprovam os invariantes. |
| `Dockerfile`, `../infra/` | Implementação opcional no Azure Container Apps. Não executada pelos autores do curso. |

O balanceador é um processo separado, em vez de um round-robin do lado do cliente. Um
ciclo do lado do cliente poderia escolher as próprias réplicas, mas, nesse caso, o teu cliente teria conhecimento
das réplicas, precisamente aquilo que um balanceador de carga real oculta. Com um proxy,
o cliente vê um único URL, tal como veria no Azure.

## Executar

A partir da raiz do repositório:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

No macOS ou Linux, utiliza `python3` se `python` não estiver no teu PATH.

### Resultado esperado

Os IDs dos processos, as portas, os IDs de trace e os tempos variam em cada execução. A ordem das réplicas
pode começar por `B`. Este é o resultado de uma execução registada:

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

Cada `[A#9:502 -> B#10:200]` rasto apresenta a réplica, o `id`JSON-RPC e
o estado HTTP de cada tentativa. O código de saída do Windows para um processo terminado é
`1`. O código de saída `70` é obtido através do gancho de teste que provoca a falha de uma réplica depois de esta
confirmar a operação.

## Porque não é necessária afinidade de sessão

A especificação define o MCP como um protocolo sem estado. Em
[Ausência de estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
os servidores **NÃO DEVEM** exigir que um cliente reutilize a mesma ligação ou o mesmo
processo, e o estado que abrange vários pedidos **TEM DE** ser referenciado por um
identificador explícito que o cliente transmite em cada pedido. O
[transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
removeu as sessões ao nível do protocolo, pelo que não há nenhum `Mcp-Session-Id` a utilizar para o encaminhamento.

Isso deixa duas tarefas a cargo do teu código:

1. **Manter o estado fora do processo.** Ambas as réplicas abrem o mesmo ficheiro SQLite.
   Cada chamada de ferramenta abre a sua própria transação breve e as escritas usam
   `BEGIN IMMEDIATE`, para que os dois processos nunca intercalem escritas incompletas.
2. **Autorizar cada utilização de um identificador.** `create_basket` devolve um
   imprevisível `basket_id`, e o armazenamento regista o principal que é o seu
   proprietário. `view_basket` e `add_item` procurar o cesto *e* o proprietário. O bob
   obtém a mesma `Basket unavailable` resposta para o cesto de outra pessoa e para um
   cesto que não existe, pelo que o erro não confirma que o identificador é
   real.

Como ambas as tarefas são asseguradas pelo código e pelos dados, a definição do Azure Container Apps para
[afinidade de sessão](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
mantém-se no valor predefinido, `none`.

## Reciclar uma réplica e manter o estado

`fleet.kill("A")` termina o processo da réplica A. A tentativa de ligação do balanceador
falha, por isso envia o pedido para B, que lê o cesto no armazenamento.
`fleet.restart("A")` inicia um novo processo com um novo ID de processo e uma nova
porta, e o balanceador recebe o novo endereço. A réplica A reiniciada passa então a servir um
cesto cuja criação nunca viu. Essa é a propriedade de escalabilidade horizontal: nenhuma réplica
é proprietária de nada.

## Repetir sem duplicar efeitos secundários

A falha perigosa ocorre quando uma réplica confirma a operação e, em seguida, falha antes de
responder. O gancho de teste faz exatamente isso para a chamada `cheese` :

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

Duas regras tornam a repetição segura:

- **Um novo `id` JSON-RPC para cada tentativa.** O `id` só associa uma resposta
  ao respetivo pedido. A especificação exige que seja diferente de qualquer pedido
  a que o emissor ainda esteja à espera de resposta e não diz nada sobre se o trabalho
  já foi realizado. O SDK atribui um `id` novo a cada tentativa, por isso não
  utilizes o `id` para detetar duplicados.
- **A mesma chave de operação para a mesma intenção.** `add_item` e
  `create_basket` exige uma `operation_key`. O armazenamento guarda cada chave, por
  principal, com uma impressão digital dos argumentos e do resultado, na mesma
  transação que a alteração. Uma repetição com os mesmos argumentos devolve o
  resultado guardado com `replayed: true`. Uma repetição com *argumentos* diferentes é
  rejeitada com `Operation key already used for a different request`.

`client.py` as repetições apenas leem ferramentas só de leitura ou chamadas que incluem uma chave de operação.
As chaves e os cestos expiram, pelo que o armazenamento se mantém limitado.

## Correlacionar traces entre réplicas

A especificação reserva as `traceparent`, `tracestate`e `baggage` chaves
em [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
para o W3C Trace Context. `client.py` envia um único ID de trace para toda a `cheese`
operação e um novo ID de span para cada tentativa:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

O balanceador regista o ID de trace que encaminhou e cada réplica escreve uma linha de registo JSON
`tool_call` com `trace_id`, `parent_span_id`, `jsonrpc_id`e
`operation_key`. No resultado esperado, a réplica A registou a tentativa confirmada
e a réplica B registou a repetição, ambas com o trace
`ba68082fee58d280957fa593d06a6a0d`. Procura esse ID para obter ambos os spans.
Um `traceparent` malformado é ignorado e a réplica inicia um novo trace.

Este laboratório escreve linhas de registo em vez de exportar spans OpenTelemetry, para que
as possas ler sem um coletor. Os nomes dos campos correspondem aos que um
exportador enviaria.

## Medir latência, chamadas e operações do armazenamento

A tabela de latências tem uma linha por processo *da réplica*, , pelo que uma réplica reiniciada
tem uma nova linha:

- **Arranque (ms)**: desde o início do processo até estar saudável `/healthz`.
- **A frio (ms)**: primeiro pedido MCP servido por esse processo.
- **Mediana a quente (ms)**: mediana das restantes.
- **Pedidos** e **operações do armazenamento**: contabilizados pelo cliente, por cada
  rota da `/stats` réplica e pelas linhas de registo. Os testes verificam que os
  três valores coincidem.

Estas são medições de loopback numa única máquina. Mostram onde se gasta tempo,
como no arranque do interpretador, mas não representam a latência na nuvem. Os testes verificam
invariantes, não limites de tempo: ambas as réplicas serviram pedidos e o estado persistiu.

## Estimar os custos com base no que mediste

`cost_estimate.py` é uma **estimativa**, identificada como prática de engenharia. Não
é uma fatura, uma lista de preços nem um requisito do protocolo:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

O curso não inclui preços, porque estes variam e dependem da região e da
moeda. Copia `prices.example.json` para `prices.json`, preenche os preços unitários
a partir das páginas de preços do Azure indicadas e executa:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

A estimativa utiliza dimensões de vCPU e memória que correspondem a `infra/main.bicep`. Não
deduz a franquia mensal gratuita, porque esta é partilhada por todas as
aplicações da tua subscrição. A escala linear sobrestima os recursos de computação numa aplicação movimentada e
subestima-os quando `minReplicas` mantém réplicas inativas em execução; por isso, compara a estimativa
com valores reais se fizeres uma implementação.

## Fluxos de longa duração e limites do alojamento

As chamadas curtas a ferramentas são compatíveis com quase qualquer alojamento. Um `subscriptions/listen` fluxo é
diferente: é um único pedido cuja resposta permanece aberta.

| Pergunta | `subscriptions/listen` (Protocolo) | Azure Container Apps | Azure Functions, acionador HTTP |
| --- | --- | --- | --- |
| Quanto tempo pode durar um pedido? | Sem limite máximo no protocolo. O fluxo permanece aberto até o cliente o cancelar, o servidor o terminar ou o transporte fechar. | O [tempo limite dos pedidos de entrada é de 240 segundos](https://learn.microsoft.com/azure/container-apps/ingress-overview). A entrada Premium, que é executada num perfil de carga de trabalho dedicado faturado, acrescenta um [tempo limite de inatividade do pedido de 4–30 minutos](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) ((predefinição: 4)). | Uma função acionada por HTTP tem de responder no prazo de [230 segundos](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) em qualquer plano. Após esse período, o cliente recebe `502` enquanto a função continua em execução. |
| Limite de execução separado | Nenhum. | Nenhum por pedido, além do limite da entrada. As réplicas são executadas até reduzirem a escala. | Tempo limite da função: 5 minutos por predefinição e 10 no máximo no plano Consumption. 30 minutos por predefinição nos planos Flex Consumption, Premium e Dedicated. |
| O que acontece quando o fluxo termina inesperadamente? | O [transporte fecha sem um resultado de conclusão](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). O cliente pode voltar a ligar-se, tem de enviar `subscriptions/listen` novamente e deve obter o estado atual, porque as notificações perdidas não são reproduzidas. | As mesmas regras de protocolo. Uma redução de escala ou uma nova revisão também pode terminar fluxos abertos. | As mesmas regras de protocolo, mas acontece com muito mais frequência. |
| Adequação a este laboratório | Não utilizado. As ferramentas deste laboratório são chamadas curtas. | Adequado para chamadas curtas. Os fluxos longos requerem um cliente que volte a ligar-se e a obter o estado atualizado. | As chamadas curtas são adequadas. Um fluxo de escuta de longa duração não cabe no limite HTTP. |

Os limites de alojamento são características da plataforma. A decisão de aceitar ligações frequentes
é uma prática de engenharia, não um requisito do protocolo. Não foi verificado
se o limite de 240 segundos do Container Apps interrompe um fluxo que continua a enviar eventos
neste caso. Testa-o na tua própria implementação antes de dependeres dele.

## Opcional: implementar no Azure Container Apps com um orçamento limitado

> [!IMPORTANT]
> **Implementação NÃO VERIFICADA.** Os autores do curso compilaram e validaram com o linter
> `infra/main.bicep` com o Bicep CLI 0.49.2, mas não criaram a imagem nem
> implemente-o. Os passos criam recursos faturáveis: um registo de contentores Basic
> uma conta de armazenamento, uma área de trabalho do Log Analytics e uma
> aplicação de contentores. Um orçamento envia alertas, mas não impede os gastos, e os dados de custos
> podem ter um atraso de 8–24 horas. Elimine todos os recursos quando terminar.

`infra/main.bicep` mantém a implementação reduzida:

- `minReplicas: 0` por predefinição, para que a aplicação [reduza as instâncias a zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  e não tenha custos de utilização quando está inativa.
- `maxReplicas: 2`, o máximo permitido pelo modelo.
- Afinidade de sessão `none`, modo de revisão única e 0,25 vCPU com 0,5 GiB por
  réplica.
- Um limite diário de ingestão do Log Analytics e uma retenção de 30 dias.
- Um orçamento mensal com alertas a 50% e 90% do custo real e a 100% do
  custo previsto.
- A imagem é obtida com uma identidade gerida, e são transmitidos tokens bearer aleatórios como
  segredo. O servidor recusa iniciar fora do loopback com os tokens
  públicos de exemplo.

> [!WARNING]
> O modelo monta o ficheiro SQLite a partir de uma partilha do Azure Files. Isto mantém
> este exercício limitado a uma única variável, mas o SQLite num sistema de ficheiros de rede só é
> seguro com baixa concorrência, de acordo com as orientações do próprio
> [SQLite](https://www.sqlite.org/useovernet.html). Para tráfego
> real, use o mesmo contrato de armazenamento numa base de dados gerida.

Implemente com o PowerShell 7 e a CLI do Azure. `az acr build` cria a imagem no
Azure, por isso não precisa do Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

O script apresenta o URL MCP e define `TWO_REPLICAS_TOKEN` e
`TWO_REPLICAS_BOB_TOKEN` na sua sessão do PowerShell sem os apresentar.

Para medir duas réplicas ativas, aumente o mínimo apenas durante a medição:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Para medir um arranque a frio, aguarde até a aplicação ter reduzido as instâncias a zero. A redução de instâncias
ocorre após um período de espera; por isso, verifique com
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Em seguida, execute novamente o cliente. O primeiro pedido inclui o arranque da réplica.

Os nomes das réplicas provêm da variável de `CONTAINER_APP_REPLICA_NAME` ambiente.
As operações de armazenamento e a correlação de rastreios provêm dos
[registos da consola no Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Meça o custo real no portal do Azure: abra **Gestão de Custos** > **Análise
de custos**, defina o âmbito como o seu grupo de recursos, agrupe por **Medidor**, e use a
granularidade diária. Compare-a com o seu `cost_estimate.py` resultado e ajuste
os seus pressupostos. Aguarde um dia até os dados estarem disponíveis.

Elimine todos os recursos:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

O segundo comando apresenta `false` quando a eliminação estiver concluída.

## Verificar

Execute os testes a partir de `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Resultado esperado: `7 passed`. Cada teste inicia o seu próprio par de réplicas, pelo que o
conjunto demora um ou dois minutos. Adicione `-s` para ver a tabela de latências.

| Critério | Teste |
| --- | --- |
| As chamadas alternam entre dois processos e um identificador de uma réplica funciona na outra sem cabeçalho de sessão | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Outro principal é recusado em ambas as réplicas, e um pedido sem token recebe `401` | `test_other_principal_is_denied_on_either_replica` |
| Termine a réplica que criou um identificador, continue a trabalhar na outra, reinicie-a e leia o mesmo estado em ambas; bob continua a ser recusado | `test_recycling_a_replica_preserves_authorized_state` |
| Uma falha após a confirmação é repetida com um novo `id` JSON-RPC e a mesma chave de operação, sem duplicar o item; a reutilização da chave com argumentos diferentes é recusada | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Um único ID de rastreio liga o balanceador e ambas as réplicas; um pedido malformado `traceparent` inicia um novo rastreio | `test_traceparent_correlates_spans_across_replicas` |
| As latências a frio e em atividade, os pedidos por réplica e as operações de armazenamento são medidos, contabilizados de três formas e usados numa estimativa identificada | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Uma réplica vinculada a um endereço que não seja loopback recusa os tokens públicos de exemplo | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Teste os seus conhecimentos:

- Porque é que o balanceador pode efetuar a comutação por falha perante um erro de ligação, mas não depois de ter
  enviado o pedido?
- O que correria mal se a repetição reutilizasse a chave de operação, mas alterasse o
  item?
- Que números da tabela mudariam no Azure e quais permaneceriam
  iguais?

## Proveniência das fontes

Especificação (2026-07-28):

- [Ausência de estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  e [`_meta` contexto de rastreio](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transporte HTTP transmissível em fluxo](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Subscrições e cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK de Python `mcp==2.3.0`
([versão](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, e `streamable_http_app()` com
  `stateless_http=True` e `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` transporta o `_meta`do cliente, incluindo
  `traceparent`: `src/mcp/server/mcpserver/context.py` e
  `src/mcp/server/context.py`.
- Um novo JSON-RPC `id` por pedido: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Um `502` do balanceador é apresentado como `MCPError` com o código `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, na Microsoft Learn:

- [Descrição geral da entrada](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinidade de sessão](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  e [definições de entrada do ambiente](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Regras de dimensionamento e limites de réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondas de estado de funcionamento](https://learn.microsoft.com/azure/container-apps/health-probes),
  e [montagens de armazenamento do Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Faturação e crédito gratuito](https://learn.microsoft.com/azure/container-apps/billing)
  e [variáveis de ambiente incorporadas](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tempos limite do Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  e [limites dos acionadores HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Criar orçamentos](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  e [limite diário do Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Preços: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), e
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Os autores do curso compilaram e verificaram com o linter `infra/main.bicep` (Bicep CLI 0.49.2,
sem avisos) e analisaram `infra/deploy.ps1` sem erros. Não foram verificados: uma
implementação do modelo, a criação da imagem, a execução do script de implementação,
o bloqueio do SQLite no Azure Files, a eliminação do orçamento, as consultas KQL, o custo real
e a forma como o Container Apps ou o Functions tratam um `subscriptions/listen`
fluxo longo.

## O que se segue

Regresse ao [laboratório 10, estratégias de implementação](../README.md), ou leia
[dimensionar uma aplicação MCP sem estado](../../../05-AdvancedTopics/mcp-scaling/README.md)
para ver padrões de produção.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->