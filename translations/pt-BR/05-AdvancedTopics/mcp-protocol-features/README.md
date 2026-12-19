# Recursos de protocolo em um aplicativo MCP sem estado

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Todos os exemplos executáveis em Python usam **3.13.17** e o SDK oficial `mcp` SDK
**2.3.0**. Instale [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) para
`pytest` **9.2.0** e o conjunto de dependências fixado.

**Etapa 5 · Avançado · Tempo estimado de 60 a 120 minutos**, sem contar a configuração, os downloads
e o provisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md),
e, em seguida, prepare o [ambiente de testes local](../README.md#run-and-validate).
O tempo de vida (TTL) indica por quanto tempo um resultado em cache pode ser reutilizado.
JSON-RPC é o formato de mensagem usado para solicitações, respostas e erros.
Eventos enviados pelo servidor (SSE) transporta eventos do servidor por HTTP.

## Objetivos de aprendizagem

- Descobrir os recursos do servidor sem um handshake de inicialização.
- Exercitar ferramentas, recursos, modelos de recursos e prompts.
- Informar o progresso no escopo da solicitação e limpar o trabalho cancelado.
- Concluir uma solicitação com várias idas e voltas (MRTR).
- Distinguir erros de protocolo de falhas na execução de ferramentas.
- Aplicar as dicas de cache atuais, as regras de registro em log e os limites das extensões.

## Execute os exemplos reais

Em `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O [servidor](../../../../05-AdvancedTopics/samples/advanced_server.py) e o
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py) são o código-fonte executável desta
lição. O cliente inicia um subprocesso stdio real com `sys.executable`,
usa `Client(..., mode="2026-07-28")`, e chama a descoberta, a listagem de ferramentas,
a leitura de recursos, a recuperação de prompts e uma ferramenta que solicita informações. Ele não chama
`initialize()` nem anuncia Roots, Sampling ou Logging.

O cliente imprime `Protocol: 2026-07-28 complete`, uma lista de ferramentas, o recurso
e os resultados das ferramentas de resumo e observação. O comando de teste informa um resumo de
aprovados/reprovados. Se a `mcp` importação falhar, ative o ambiente a partir de
e do [guia de configuração do módulo](../README.md#run-and-validate) e execute os comandos novamente.

## Descoberta e metadados da solicitação

`server/discover` anuncia as versões compatíveis, os recursos e a
identidade do servidor. Cada solicitação inclui sua própria versão e os recursos do cliente
em `_meta`; recomenda-se identificar o cliente. O SDK
preenche esses campos. A descoberta não é uma sessão autenticada nem concede
permissão. Não confie nos metadados de identidade do cliente como prova de quem está fazendo a chamada.

O cliente chama explicitamente `client.session.send_discover("2026-07-28")`,
valida o resultado `DiscoverResult`e o adota. No SDK 2.3.0, forçar um
modo moderno pode pré-preencher uma descoberta sintética; apenas chamar
`session.discover()` depois disso não comprova que ocorreu uma sondagem no fio.
Adotar o resultado real atualiza os metadados locais sem criar uma
sessão de protocolo.

Resultados comuns bem-sucedidos incluem `resultType: "complete"`. Descoberta,
listagens, leituras de recursos e listagens de modelos de recursos também incluem `ttlMs`
e `cacheScope`. Um TTL zero significa que não há reutilização por frescor. Dados privados em cache
devem permanecer restritos ao chamador autorizado, mesmo que o URI de um recurso coincida.
Retorne uma ordenação determinística de ferramentas; ela não precisa ser alfabética.

## MRTR

A `prepare_brief` ferramenta exige uma escolha de público não sensível:

1. O cliente chama a ferramenta com um tópico.
2. O servidor verifica o recurso de elicitação do cliente e retorna um
   `InputRequiredResult` com uma solicitação de `elicitation/create` e um esquema de objeto.
3. O cliente coleta o público e tenta novamente a mesma ferramenta com
   `inputResponses`, usando um novo ID de solicitação JSON-RPC.
4. O servidor lê `ctx.input_responses`, valida a resposta e retorna
   o resumo concluído.

O método de alto nível `Client` gerencia as novas tentativas por meio de seu callback. O teste também
usa `client.session.call_tool(..., allow_input_required=True)` para inspecionar o
resultado intermediário e fornecer a resposta explicitamente. O método auxiliar legado de canal de retorno do SDK 2.3.0 é deliberadamente
`ctx.elicit()` não **utilizado** pelo
servidor moderno. Nenhum trabalho com efeitos colaterais ocorre antes da validação da resposta.

Um valor opaco de `requestState`, quando presente, deve ser repetido sem alterações. Proteja
o estado do servidor que afeta o acesso ou a lógica de negócios, vinculando-o à integridade, ao principal, aos
parâmetros da solicitação e à expiração. Ações de uso único também precisam de
proteção contra repetição no servidor. Este exemplo de público somente para leitura não precisa de estado de continuação
e não trata a elicitação como autenticação ou aprovação de ação.

## Progresso e cancelamento

`stream_observations` processa um lote sintético limitado. Cada
registro concluído gera `ctx.report_progress(...)`; o resultado só é retornado quando
o lote está completo. O cliente fornece um callback de progresso para receber essas
notificações no escopo da solicitação.

Use operações assíncronas que respeitem o cancelamento, lotes limitados, prazos e `finally`
limpeza. Não capture `BaseException` nem suprima o cancelamento. Cancelar uma
solicitação MCP não reverte uma gravação subsequente. Antes de tentar novamente uma
solicitação interrompida, decida se o aplicativo precisa de uma chave de idempotência.

Notificações de alterações de longa duração pertencem a `subscriptions/listen`, um fluxo de resposta POST
opcional, não a um GET independente nem a um canal SSE de toda a sessão.
O progresso de uma operação permanece no fluxo de resposta dessa operação.

## Recursos, prompts e erros

O servidor fornece `lesson://catalog`, o modelo
`lesson://documents/{document}`e `review_evidence`. O parâmetro do documento
é permitido por uma lista de permissões, em vez de ser interpretado como um caminho do sistema de arquivos. Um prompt
cria uma sugestão de entrada para o modelo; não é uma política de autorização executável.

| Falha | Tratamento atual |
| --- | --- |
| Versão não compatível | JSON-RPC `-32022`, com as versões compatíveis |
| Roteamento HTTP/incompatibilidade de cabeçalho | JSON-RPC `-32020` |
| Recurso obrigatório ausente | JSON-RPC `-32021` |
| Recurso inexistente ou parâmetros inválidos | JSON-RPC `-32602` |
| Método desconhecido | JSON-RPC `-32601` |
| Validação da ferramenta/falha do provedor | Resultado da ferramenta com `isError: true` |

No Streamable HTTP, o código de status representa parte da resposta:

- Um método não compatível, como o removido `ping`, retorna HTTP `404` com
  `-32601`. Isso difere de um `404` simples de um endpoint que não oferece suporte algum a
  MCP.
- Uma solicitação POST de notificação aceita retorna `202 Accepted` sem corpo. O núcleo de julho
  não define nenhuma notificação que um cliente HTTP precise enviar; para cancelar uma
  solicitação HTTP, feche a resposta.
- Quando uma chamada emite progresso antes de terminar, o servidor confirma uma
  `text/event-stream` resposta. Os servidores DEVEM enviar `X-Accel-Buffering: no` para que
  os proxies não armazenem os dados em buffer; comentários SSE periódicos a mantêm ativa. Uma chamada que
  não emite nada retorna JSON simples.

`test_http_request_contract_and_boundary` e
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
em [testes/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) verificam cada caso.

Gere a exceção `ToolError` do SDK para falhas esperadas de ferramentas; não retorne uma string aparentemente
bem-sucedida que comece com "Error". Não exponha URLs de provedores
que contenham chaves, tokens ou conteúdo bruto de exceções.

## Registro em log e extensões

Grave os logs operacionais em stderr no modo stdio, nunca em stdout. Prefira
OpenTelemetry para telemetria em produção. O registro em log do protocolo está obsoleto; se
você o mantiver, defina `io.modelcontextprotocol/logLevel` em **cada** solicitação que o
chamar e não emita nenhuma mensagem de protocolo para chamadas que não o solicitem. `logging/setLevel`
e `ping` foram removidos.

As tarefas de longa duração foram removidas do núcleo e passaram para a
[extensão Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negocie explicitamente o suporte à extensão. Não copie os antigos exemplos experimentais
`tasks/result` nem `tasks/list` para uma implementação atual. Este
exemplo limitado do núcleo não anuncia Tasks.

## Pratique

Inspecione o resultado bruto do MRTR no teste. Recuse a elicitação e confirme
que nenhum resumo é retornado. Adicione um teste de cancelamento a uma operação de provedor
que você controla, incluindo a limpeza de seus recursos, em vez de presumir que o cancelamento
desfaz uma ação externa.

## Verifique e recapitule

Um resultado de `input_required` autoriza um efeito colateral? Não. Ele solicita
informações adicionais; a autorização e qualquer aprovação necessária continuam sendo processos separados.
A descoberta descreve os recursos, e cada solicitação atual carrega seus próprios
metadados, em vez de depender de uma sessão de protocolo.

## Referências

- [Registro de alterações da revisão](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Código-fonte do SDK Python na v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## O que vem a seguir

**Anterior:** [transporte personalizado](../mcp-transport/README.md) ·
**Próximo:** [raciocínio multiagente adversarial](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->