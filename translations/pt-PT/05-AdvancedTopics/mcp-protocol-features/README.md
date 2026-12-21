# Funcionalidades do protocolo numa aplicação MCP sem estado

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Todos os exemplos Python executáveis utilizam **3.13.17** e o oficial `mcp` SDK
**2.3.0**. Instale [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) para
`pytest` **9.2.0** e o conjunto de dependências fixado.

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, excluindo a configuração, as transferências,
e o aprovisionamento na cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md),
e, em seguida, prepare o [ambiente de testes local](../README.md#run-and-validate).
Tempo de vida (TTL) indica durante quanto tempo um resultado em cache pode ser reutilizado.
JSON-RPC é o formato de mensagem utilizado para pedidos, respostas e erros.
Eventos enviados pelo servidor (SSE) transportam eventos do servidor através de HTTP.

## Objetivos de aprendizagem

- Descobrir as capacidades do servidor sem uma negociação de inicialização.
- Experimentar ferramentas, recursos, modelos de recursos e prompts.
- Comunicar o progresso associado ao pedido e limpar o trabalho cancelado.
- Concluir um pedido com várias rondas de comunicação (MRTR).
- Distinguir erros de protocolo de falhas na execução de ferramentas.
- Aplicar as indicações de cache atuais, as regras de registo e os limites das extensões.

## Executar os exemplos reais

A partir de `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) e o
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) são o código-fonte executável desta
lição. O cliente inicia um subprocesso stdio real com `sys.executable`,
utiliza `Client(..., mode="2026-07-28")`, e executa chamadas de descoberta, listagem de ferramentas,
leitura de recursos, obtenção de prompts e uma ferramenta que solicita informações. Não chama
`initialize()` nem anuncia Roots, Sampling ou Logging.

O cliente apresenta `Protocol: 2026-07-28 complete`, uma lista de ferramentas, o recurso,
e os resultados das ferramentas de resumo e observação. O comando de teste apresenta um resumo de
aprovação/falha. Se a `mcp` importação falhar, ative o ambiente a partir de
do [configuração do módulo](../README.md#run-and-validate) e volte a executar os comandos.

## Descoberta e metadados dos pedidos

`server/discover` anuncia as versões e capacidades suportadas, bem como a identidade do servidor.
Cada pedido inclui, de forma independente, a sua versão e as capacidades do cliente
em `_meta`; recomenda-se identificar o cliente. O SDK
preenche estes campos. A descoberta não é uma sessão autenticada nem uma concessão de permissões.
Não confie nos metadados de identidade do cliente como prova da identidade do autor da chamada.

O cliente chama explicitamente `client.session.send_discover("2026-07-28")`,
valida a resposta `DiscoverResult`, e adota-a. No SDK 2.3.0, forçar um
modo moderno pode pré-preencher dados de descoberta sintéticos; chamar simplesmente
`session.discover()` depois não prova que tenha ocorrido uma sondagem no protocolo.
Adotar o resultado real atualiza os metadados locais sem criar uma sessão de protocolo.
sessão.

Os resultados normais bem-sucedidos incluem `resultType: "complete"`. A descoberta,
as listagens, as leituras de recursos e as listagens de modelos de recursos também incluem `ttlMs`
e `cacheScope`. Um TTL zero significa que não há reutilização baseada na validade. Os dados privados
têm de permanecer associados ao chamador autorizado, mesmo que o URI de um recurso coincida.
Devolva uma ordenação determinística das ferramentas; não tem de ser alfabética.

## MRTR

A `prepare_brief` ferramenta requer uma escolha de público não sensível:

1. O cliente chama a ferramenta com um tópico.
2. O servidor verifica a capacidade de elicitação do cliente e devolve um
   `InputRequiredResult` com um `elicitation/create` pedido e um esquema de objeto.
3. O cliente recolhe o público e volta a chamar a mesma ferramenta com
   `inputResponses`, utilizando um novo ID de pedido JSON-RPC.
4. O servidor lê `ctx.input_responses`, valida a resposta e devolve
   o resumo concluído.

A `Client` de alto nível
utiliza `client.session.call_tool(..., allow_input_required=True)` para inspecionar o
resultado intermédio e fornecer explicitamente a resposta. O auxiliar legado de
`ctx.elicit()` canal de retorno do SDK 2.3.0 é deliberadamente **não** utilizado pelo
servidor moderno. Não se realiza qualquer trabalho com efeitos secundários antes de a resposta ser validada.

Um valor `requestState`opaco, quando presente, tem de ser repetido sem alterações. Proteja
o estado do servidor que afeta o acesso ou a lógica de negócio, associando-o de forma íntegra ao principal e aos parâmetros do pedido,
e vinculando-o à respetiva validade. As ações de utilização única também necessitam de proteção contra
repetições do lado do servidor. Este exemplo de público, só de leitura, não requer estado de continuação
e não trata a elicitação como autenticação nem como aprovação de ações.

## Progresso e cancelamento

`stream_observations` processa um lote sintético limitado. Cada
registo concluído gera `ctx.report_progress(...)`; o resultado só é devolvido quando
o lote estiver concluído. O cliente fornece uma função de retorno de progresso para receber estas
notificações associadas ao pedido.

Utilize operações await compatíveis com cancelamento, lotes limitados, prazos e `finally`
limpeza. Não capture `BaseException` nem suprima o cancelamento. Cancelar um
pedido MCP não reverte uma escrita num sistema a jusante. Antes de repetir um
pedido interrompido, decida se a aplicação necessita de uma chave de idempotência.

As notificações de alterações de longa duração pertencem a `subscriptions/listen`, um fluxo de resposta POST opcional,
e não a um GET autónomo nem a um canal SSE ao nível da sessão.
O progresso de uma operação mantém-se no fluxo de resposta dessa operação.

## Recursos, prompts e erros

O servidor fornece `lesson://catalog`, o modelo
`lesson://documents/{document}`, e `review_evidence`. O parâmetro de documento
está numa lista de permissões e não é interpretado como um caminho do sistema de ficheiros. Um prompt
cria uma entrada sugerida para o modelo; não é uma política de autorização executável.

| Falha | Tratamento atual |
| --- | --- |
| Versão não suportada | JSON-RPC `-32022`, com as versões suportadas |
| Encaminhamento HTTP/incompatibilidade do cabeçalho | JSON-RPC `-32020` |
| Capacidade obrigatória em falta | JSON-RPC `-32021` |
| Recurso inexistente ou parâmetros inválidos | JSON-RPC `-32602` |
| Método desconhecido | JSON-RPC `-32601` |
| Validação da ferramenta/falha do fornecedor | Resultado da ferramenta com `isError: true` |

Em Streamable HTTP, o código de estado transporta parte da resposta:

- Um método não suportado, como `ping`, devolve HTTP `404` com
  `-32601`. Isto é diferente de um `404` isolado, proveniente de um ponto final que não fala
  MCP.
- Um POST de notificação aceite devolve `202 Accepted` sem corpo. O núcleo de julho
  não define nenhuma notificação de cliente que um cliente HTTP tenha de enviar; para cancelar um
  pedido HTTP, feche a resposta.
- Quando uma chamada emite progresso antes de terminar, o servidor confirma uma
  `text/event-stream` resposta. Os servidores DEVEM enviar `X-Accel-Buffering: no` para que
  os proxies não acumulem os dados em memória, e os comentários SSE periódicos mantêm a ligação ativa. Uma chamada que
  não emita nada devolve JSON simples.

`test_http_request_contract_and_boundary` e
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
em [testes/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) verificam cada caso.

Lance a exceção `ToolError` do SDK para falhas esperadas da ferramenta; não devolva uma
cadeia aparentemente bem-sucedida que comece por «Error». Não exponha URLs de fornecedores
que contenham chaves, tokens ou conteúdo bruto de exceções.

## Registo e extensões

Escreva os registos operacionais em stderr para stdio, nunca em stdout. Prefira
OpenTelemetry para telemetria em produção. O registo de protocolo está obsoleto; se
o mantiver, defina `io.modelcontextprotocol/logLevel` em **cada** que solicita
chamada e não emita nenhuma mensagem de protocolo para chamadas que não o solicitem. `logging/setLevel`
e `ping` foram removidos.

As Tasks de longa duração foram retiradas do núcleo e passaram para a
[extensão Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negocie explicitamente o suporte de extensões. Não copie os antigos exemplos experimentais
`tasks/result` ou `tasks/list` para uma implementação atual. Este
exemplo limitado do núcleo não anuncia Tasks.

## Exercício

Inspecione o resultado MRTR bruto no teste. Recuse a elicitação e confirme
que não é devolvido nenhum resumo. Adicione um teste de cancelamento em torno de uma operação do fornecedor
que controle, incluindo a limpeza dos respetivos recursos, em vez de presumir que o cancelamento
desfaz uma ação externa.

## Verificação e recapitulação

Um resultado de `input_required` autoriza um efeito secundário? Não. Solicita
dados adicionais; a autorização e qualquer aprovação necessária permanecem separadas.
A descoberta descreve as capacidades, e cada pedido atual transporta os seus próprios
metadados, em vez de depender de uma sessão de protocolo.

## Referências

- [Registo de alterações da revisão](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Código-fonte do SDK Python na v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## O que se segue

**Anterior:** [transporte personalizado](../mcp-transport/README.md) ·
**Seguinte:** [raciocínio adversarial multiagente](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->