# Execute a mesma chamada em duas réplicas reais

> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta atividade eletiva amplia [laboratório 10, estratégias de implantação](../README.md). Você inicia
dois servidores MCP como processos separados do sistema operacional, coloca um proxy de round-robin
à frente deles e fornece a ambos um armazenamento compartilhado. Em seguida, você interrompe um deles de
propósito e verifica se o cliente não percebe.

Imagine um guarda-volumes com dois atendentes e um único cabideiro. O número do seu tíquete fica
no cabideiro, não na memória de um atendente, então qualquer um deles pode buscar seu
casaco. O atendente ainda confere se o tíquete é seu. Se um atendente
sair para um intervalo, o outro continua trabalhando com o mesmo cabideiro.

Reserve de 45 a 60 minutos para a parte local. A parte do Azure é opcional.

## O que você vai aprender

- Por que um servidor de 2026-07-28 não precisa de afinidade de sessão e o que a substitui.
- Como um identificador emitido pelo servidor continua vinculado ao cliente que o criou, em
  todas as réplicas.
- Como tentar novamente com segurança quando uma réplica morre depois de confirmar a operação: um novo JSON-RPC
  `id`, a mesma chave de operação da aplicação e nenhum efeito colateral duplicado.
- Como um `traceparent` W3C `_meta` permite combinar spans de diferentes
  réplicas.
- Como medir a latência a frio e a quente, as chamadas por réplica e as operações do
  armazenamento e, em seguida, transformar as contagens em uma estimativa de *custo*.
- Por que um fluxo `subscriptions/listen` longo e os limites de tempo do serverless apontam em
  direções diferentes.

## Pré-requisitos

- Conclua [solicitações sem estado e identificadores explícitos](../../../03-GettingStarted/17-stateless-core/README.md).
  Neste laboratório, as réplicas em processo passam a ser processos reais.
- Leia [assinaturas e eventos de alteração](../../../03-GettingStarted/19-subscriptions/README.md)
  para ver a tabela comparativa mais adiante neste laboratório.
- CPython 3.13.17 (a versão-alvo do curso) e `mcp==2.3.0`. As execuções registradas
  abaixo usaram CPython 3.13.14 no Windows.
- Nenhum Docker, conta na nuvem, API de modelo ou credencial é necessário para a parte local.

## Como os componentes de teste se encaixam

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

| Arquivo | Função |
| --- | --- |
| `server.py` | Uma réplica. HTTP Streamable sem estado `MCPServer` com respostas JSON. Ferramentas `create_basket`, `add_item`, e `view_basket`. Associa um token bearer a um principal, adiciona `x-replica` e `x-replica-pid` cabeçalhos de resposta e expõe `/healthz`. |
| `balancer.py` | Um pequeno proxy reverso de round-robin. Ele nunca fixa um cliente a uma réplica. Se não conseguir se conectar, tenta a próxima réplica. Se uma réplica morrer depois que a solicitação foi enviada, ele retorna `502` com `x-upstream-error: after-send`, pois não tem como saber se a ferramenta confirmou a operação. |
| `fleet.py` | Inicia as duas réplicas e o balanceador em portas loopback efêmeras, aguarda `/healthz` com um prazo limite e encerra ou reinicia uma réplica. |
| `client.py` | Executa o cenário, registra qual réplica atendeu cada solicitação, tenta novamente com segurança e exibe as medições. |
| `cost_estimate.py` | Transforma as contagens medidas em uma estimativa de custo identificada como tal. |
| `test_two_replicas.py` | Sete testes que comprovam os invariantes. |
| `Dockerfile`, `../infra/` | Implantação opcional no Azure Container Apps. Não executada pelos autores do curso. |

O balanceador é um processo separado, em vez de fazer o round-robin no cliente. Um
loop no cliente poderia escolher as réplicas, mas então seu cliente saberia
da existência delas, exatamente o que um balanceador de carga real oculta. Com um proxy,
o cliente vê uma única URL, como veria no Azure.

## Execute

Na raiz do repositório:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

No macOS ou Linux, use `python3` se `python` não estiver no seu PATH.

### Saída esperada

Os IDs de processo, as portas, os IDs de rastreamento e os tempos variam a cada execução. A ordem das réplicas
pode começar com `B`. Este é o resultado de uma execução registrada:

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

Cada `[A#9:502 -> B#10:200]` rastro lista a réplica, o `id`JSON-RPC e
o status HTTP de cada tentativa. No Windows, o código de saída de um processo encerrado é
`1`. O código de saída `70` vem do gancho de teste que encerra uma réplica depois que ela
confirma a operação.

## Por que não é necessária afinidade de sessão

A especificação define o MCP como um protocolo sem estado. Em
[Ausência de estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
os servidores **NÃO DEVEM** exigir que um cliente reutilize a mesma conexão ou
processo, e o estado que se estende por várias solicitações **DEVE** ser referenciado por um
identificador explícito que o cliente envia em cada solicitação. O transporte
[HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
removeu as sessões no nível do protocolo, então não há `Mcp-Session-Id` para usar no roteamento.

Isso deixa duas tarefas para o seu código:

1. **Manter o estado fora do processo.** As duas réplicas abrem o mesmo arquivo SQLite.
   Cada chamada de ferramenta abre sua própria transação curta, e as gravações usam
   `BEGIN IMMEDIATE`, para que os dois processos nunca intercalem partes de uma gravação.
2. **Autorizar cada uso de um identificador.** `create_basket` retorna um
   imprevisível `basket_id`, e o armazenamento registra o principal que é seu
   . `view_basket` e `add_item` consultam o cesto *e* o proprietário. bob
   recebe a mesma `Basket unavailable` resposta para o cesto de outra pessoa que receberia para um
   cesto inexistente, para que o erro não confirme que o identificador é
   real.

Como ambas as tarefas são resolvidas no código e nos dados, a configuração do Azure Container Apps para
[afinidade de sessão](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
permanece no valor padrão, `none`.

## Reciclar uma réplica e manter o estado

`fleet.kill("A")` encerra o processo da réplica A. A tentativa de conexão do balanceador
falha, então ele envia a solicitação para B, que lê o cesto no armazenamento.
`fleet.restart("A")` inicia um novo processo com um novo ID de processo e uma nova
porta, e o balanceador recebe o novo endereço. Em seguida, a réplica A reiniciada atende um
cesto cuja criação ela nunca viu. Essa é a propriedade de expansão horizontal: nenhuma réplica
é dona de nada.

## Tentar novamente sem duplicar o efeito colateral

A falha perigosa ocorre quando uma réplica confirma a operação e morre antes de
responder. O gancho de teste faz exatamente isso com a chamada `cheese` :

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

Duas regras tornam a nova tentativa segura:

- **Um novo JSON-RPC `id` para cada tentativa.** O `id` só associa uma resposta
  à sua solicitação. A especificação exige que ele seja diferente de qualquer solicitação
  cuja resposta o remetente ainda esteja aguardando, e não diz nada sobre se o trabalho
  já aconteceu. O SDK aloca um `id` novo para cada tentativa, então não
  use o `id` para detectar duplicatas.
- **A mesma chave de operação para a mesma intenção.** `add_item` e
  `create_basket` exija um `operation_key`. O armazenamento salva cada chave, por
  principal, com uma impressão digital dos argumentos e do resultado, na mesma
  transação da alteração. Uma repetição com os mesmos argumentos retorna o
  resultado armazenado com `replayed: true`. Uma repetição com *argumentos* diferentes é
  recusada com `Operation key already used for a different request`.

`client.py` só tenta novamente ferramentas somente de leitura ou chamadas que incluam uma chave de operação.
As chaves e os cestos expiram, mantendo o armazenamento limitado.

## Correlacionar rastreamentos entre réplicas

A especificação reserva os campos `traceparent`, `tracestate`, e `baggage` chaves
em [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
para o W3C Trace Context. `client.py` envia um único ID de rastreamento para toda a `cheese`
operação e um novo ID de span para cada tentativa:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

O balanceador registra o ID de rastreamento encaminhado, e cada réplica grava uma linha de log JSON
`tool_call` com `trace_id`, `parent_span_id`, `jsonrpc_id`, e
`operation_key`. Na saída esperada, a réplica A registrou a tentativa confirmada
e a réplica B registrou a repetição, ambas sob o rastreamento
`ba68082fee58d280957fa593d06a6a0d`. Pesquise esse ID para encontrar os dois spans.
Um `traceparent` malformado é ignorado, e a réplica inicia um novo rastreamento.

Este laboratório grava linhas de log em vez de exportar spans do OpenTelemetry, assim você
pode lê-las sem um coletor. Os nomes dos campos correspondem aos que um
exportador enviaria.

## Medir latência, chamadas e operações de armazenamento

A tabela de latência tem uma linha por processo de *réplica*, , então uma réplica reiniciada
recebe uma nova linha:

- **Inicialização, ms**: do início do processo até que ele esteja saudável `/healthz`.
- **A frio, ms**: a primeira solicitação MCP atendida por esse processo.
- **p50 a quente, ms**: a mediana das demais.
- **Solicitações** e **operações de armazenamento**: contadas pelo cliente, por cada
  rota da `/stats` réplica e pelas linhas de log. Os testes verificam se os
  três valores coincidem.

Estas são medições de loopback em uma máquina. Elas mostram onde o tempo é gasto,
como na inicialização do interpretador, mas não representam a latência na nuvem. Os testes verificam
invariantes, não limites de tempo: as duas réplicas atenderam solicitações e o estado foi preservado.

## Estimar o custo com base no que você mediu

`cost_estimate.py` é uma **estimativa**, identificada como prática de engenharia. Ela
não é uma fatura, uma lista de preços nem um requisito do protocolo:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

O curso não inclui preços, pois eles mudam e dependem da região e da
moeda. Copie `prices.example.json` para `prices.json`, preencha os preços unitários
usando as páginas de preços do Azure vinculadas e execute:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

A estimativa usa tamanhos de vCPU e memória que correspondem a `infra/main.bicep`. Ela
não desconta a cota gratuita mensal, pois essa cota é compartilhada por todos os
aplicativos da sua assinatura. A escala linear superestima a computação para um aplicativo movimentado e
a subestima quando `minReplicas` mantém réplicas ociosas em execução; portanto, compare a estimativa
com valores reais se fizer a implantação.

## Fluxos de longa duração versus limites de hospedagem

Chamadas curtas de ferramenta funcionam em praticamente qualquer host. Um `subscriptions/listen` fluxo é
diferente: é uma solicitação cuja resposta permanece aberta.

| Pergunta | `subscriptions/listen` (Protocolo) | Azure Container Apps | Azure Functions, gatilho HTTP |
| --- | --- | --- | --- |
| Quanto tempo pode durar uma solicitação? | Sem limite máximo no protocolo. O fluxo permanece aberto até que o cliente o cancele, o servidor o encerre ou o transporte seja fechado. | O tempo limite da solicitação de [entrada é de 240 segundos](https://learn.microsoft.com/azure/container-apps/ingress-overview). A entrada Premium, executada em um perfil de carga de trabalho dedicado faturado, adiciona um [tempo limite de solicitação ociosa de 4 a 30 minutos](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (padrão: 4). | Uma função com gatilho HTTP deve responder em até [230 segundos](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) em qualquer plano. Depois disso, o chamador recebe `502` enquanto a função continua em execução. |
| Limite de execução separado | Nenhum. | Nenhum por solicitação além da entrada. As réplicas são executadas até serem reduzidas. | Tempo limite da função: 5 minutos por padrão no Consumption, 10 no máximo. 30 minutos por padrão no Flex Consumption, Premium e Dedicated. |
| O que acontece quando o fluxo termina inesperadamente? | O transporte [é fechado sem um resultado de conclusão](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). O cliente pode se reconectar, deve enviar `subscriptions/listen` novamente e deve buscar o estado atual, pois as notificações perdidas não são reproduzidas. | As mesmas regras do protocolo. A redução de escala ou uma nova revisão também pode encerrar fluxos abertos. | As mesmas regras do protocolo, mas isso acontece com muito mais frequência. |
| Adequação para este laboratório | Não usado. As ferramentas deste laboratório fazem chamadas curtas. | Boa opção para chamadas curtas. Fluxos longos precisam de um cliente que se reconecte e busque os dados novamente. | Chamadas curtas funcionam. Um fluxo de escuta de longa duração não cabe no limite HTTP. |

Os limites de hospedagem são fatos sobre a plataforma. Decidir se é aceitável reconectar com frequência é uma
prática de engenharia, não um requisito do protocolo. Não foi verificado se o limite de 240 segundos do
Container Apps interrompe um fluxo que continua enviando eventos
aqui. Teste na sua própria implantação antes de depender desse comportamento.

## Opcional: implantar no Azure Container Apps com baixo custo

> [!IMPORTANT]
> **IMPLANTAÇÃO NÃO VERIFICADA.** Os autores do curso compilaram e validaram com o linter
> `infra/main.bicep` usando Bicep CLI 0.49.2, mas não criaram a imagem nem
> implante-o. As etapas criam recursos faturáveis: um
> registro de contêineres Basic, uma conta de armazenamento, um espaço de trabalho do Log Analytics e um
> aplicativo de contêiner. Um orçamento envia alertas, mas não interrompe os gastos, e os dados de custo
> podem atrasar de 8 a 24 horas. Exclua tudo quando terminar.

`infra/main.bicep` mantém a implantação pequena:

- `minReplicas: 0` por padrão, para que o aplicativo [escale até zero](https://learn.microsoft.com/azure/container-apps/scale-app)
  e não tenha custos de uso quando estiver ocioso.
- `maxReplicas: 2`, o máximo permitido pelo modelo.
- Afinidade de sessão `none`, modo de revisão única e 0,25 vCPU com 0,5 GiB por
  réplica.
- Um limite diário de ingestão do Log Analytics e retenção de 30 dias.
- Um orçamento mensal com alertas em 50% e 90% do custo real e em 100% do
  custo previsto.
- A imagem é obtida usando uma identidade gerenciada, e tokens bearer aleatórios são passados como
  um segredo. O servidor se recusa a iniciar fora do loopback com os tokens
  públicos de exemplo.

> [!WARNING]
> O modelo monta o arquivo SQLite em um compartilhamento do Azure Files. Isso mantém
> este exercício com apenas um componente variável, mas usar SQLite em um sistema de arquivos de rede é
> seguro apenas com baixa simultaneidade, segundo as orientações do próprio
> [SQLite](https://www.sqlite.org/useovernet.html). Para tráfego
> real, coloque o mesmo contrato de armazenamento em um banco de dados gerenciado.

Implante usando o PowerShell 7 e a CLI do Azure. `az acr build` compila a imagem no
Azure, então você não precisa do Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

O script exibe a URL do MCP e define `TWO_REPLICAS_TOKEN` e
`TWO_REPLICAS_BOB_TOKEN` na sua sessão do PowerShell sem exibi-los.

Para medir duas réplicas aquecidas, aumente o mínimo apenas durante a medição:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Para medir uma inicialização a frio, aguarde até que o aplicativo tenha escalado até zero. A redução de escala
acontece após um período de espera, então verifique com
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Em seguida, execute o cliente novamente. A primeira solicitação inclui a inicialização da réplica.

Os nomes das réplicas vêm da variável de `CONTAINER_APP_REPLICA_NAME` ambiente.
As operações de armazenamento e a correlação de rastreamento vêm dos
[logs do console no Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Meça o custo real no portal do Azure: abra **Gerenciamento de Custos** > **Análise de
custos**, defina o escopo como seu grupo de recursos, agrupe por **Medidor**, e use
granularidade diária. Compare com a saída de `cost_estimate.py` e ajuste
suas estimativas. Aguarde um dia para os dados chegarem.

Exclua tudo:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

O segundo comando exibe `false` quando a exclusão for concluída.

## Verificação

Execute os testes em `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Resultado esperado: `7 passed`. Cada teste inicia seu próprio par de réplicas, então a
suíte leva um ou dois minutos. Adicione `-s` para ver a tabela de latência.

| Critério | Teste |
| --- | --- |
| As chamadas alternam entre dois processos, e um identificador de uma réplica funciona na outra sem cabeçalho de sessão | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Outro principal tem o acesso negado nas duas réplicas, e uma solicitação sem token recebe `401` | `test_other_principal_is_denied_on_either_replica` |
| Encerre a réplica que criou um identificador, continue trabalhando na outra, reinicie-a e leia o mesmo estado em ambas; o acesso de bob continua negado | `test_recycling_a_replica_preserves_authorized_state` |
| Uma falha após a confirmação é repetida com uma nova solicitação JSON-RPC `id` e a mesma chave de operação, sem duplicar o item; a reutilização da chave com argumentos diferentes é recusada | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Um único ID de rastreamento vincula o balanceador e as duas réplicas; uma solicitação malformada `traceparent` inicia um novo rastreamento | `test_traceparent_correlates_spans_across_replicas` |
| A latência a frio e aquecida, as solicitações por réplica e as operações de armazenamento são medidas, contabilizadas de três maneiras e usadas em uma estimativa identificada | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Uma réplica vinculada além do loopback recusa os tokens públicos de exemplo | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Teste seus conhecimentos:

- Por que o balanceador pode fazer failover após um erro de conexão, mas não depois de ter
  enviado a solicitação?
- O que daria errado se a repetição reutilizasse a chave de operação, mas alterasse o
  item?
- Quais números da tabela mudariam no Azure e quais permaneceriam
  iguais?

## Procedência das fontes

Especificação (2026-07-28):

- [Sem estado](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  e [`_meta` contexto de rastreamento](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transporte HTTP transmitível](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Assinaturas e cancelamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK do Python `mcp==2.3.0`
([versão](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, e `streamable_http_app()` com
  `stateless_http=True` e `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` transporta o `_meta`, incluindo
  `traceparent`: `src/mcp/server/mcpserver/context.py` e
  `src/mcp/server/context.py`.
- Uma nova solicitação JSON-RPC `id` por solicitação: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Um `502` do balanceador aparece como `MCPError` com código `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, na Microsoft Learn:

- [Visão geral do ingresso](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinidade de sessão](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  e [configurações de ingresso do ambiente](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Regras de dimensionamento e limites de réplicas](https://learn.microsoft.com/azure/container-apps/scale-app),
  [sondas de integridade](https://learn.microsoft.com/azure/container-apps/health-probes),
  e [montagens de armazenamento do Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Cobrança e crédito gratuito](https://learn.microsoft.com/azure/container-apps/billing)
  e [variáveis de ambiente integradas](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Tempos limite do Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  e [limites do gatilho HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Criar orçamentos](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  e [limite diário do Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Preços: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), e
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Os autores do curso compilaram e validaram com lint `infra/main.bicep` (a CLI do Bicep 0.49.2,
sem avisos) e analisaram `infra/deploy.ps1` sem erros. Não foram verificados: uma
implantação do modelo, a compilação da imagem, a execução do script de implantação,
o bloqueio do SQLite no Azure Files, a exclusão do orçamento, as consultas KQL, o custo real
e como o Container Apps ou o Functions lidam com um fluxo `subscriptions/listen`
longo.

## Próximos passos

Volte para [o laboratório 10, estratégias de implantação](../README.md), ou leia
[escalar um aplicativo MCP sem estado](../../../05-AdvancedTopics/mcp-scaling/README.md)
para conhecer padrões de produção.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->