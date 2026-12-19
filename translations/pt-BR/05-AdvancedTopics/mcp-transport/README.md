# Adaptar um transporte sem alterar o MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e o `mcp` SDK **2.3.0**, fixado em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
Um transporte leva mensagens MCP entre um cliente e um servidor.
Uma mensagem inválida que falha repetidamente no processamento exige uma política deliberada de
tratamento, em vez de um ciclo infinito de novas tentativas.
Uma operação idempotente pode ser repetida sem causar um efeito adicional.
Server-sent events (SSE) são uma forma de um servidor enviar eventos por HTTP.
JSON-RPC é o formato de mensagem usado para solicitações e respostas.
Uma solicitação com várias viagens de ida e volta (MRTR) permite que um servidor solicite uma entrada antes de o cliente
tentar novamente a operação com uma resposta.

## Objetivos de aprendizagem

- Separe a semântica do MCP e do JSON-RPC/do mecanismo de entrega de um transporte.
- Implemente filas limitadas, correlação de respostas e limpeza de cancelamentos.
- Preserve os metadados por solicitação e o comportamento atual de descoberta.
- Avalie os designs do Event Grid/e do Event Hubs sem inventar interfaces do SDK.
- Prefira transportes padrão quando um cliente interoperável precisar se conectar.

## Execute o exemplo

O [transporte baseado em filas](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstra
o limite do adaptador. Ele usa `Server` callbacks públicos de baixo nível,
fluxos em memória do SDK oficial e `ClientSession`.

Do `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

O exemplo de fila lista uma ferramenta `echo` e a exibe `Bounded queue transport`.
Os testes informam o resumo de aprovação/falha. Se `mcp` não puder ser importado, ative
o ambiente a partir da [configuração do módulo](../README.md#run-and-validate).

Duas filas limitadas, com uma mensagem cada, transportam `SessionMessage` objetos entre o
cliente e o servidor. O SDK lida com IDs de solicitação, descoberta, metadados de versão,
esquemas e envelopes de resposta. O adaptador inicia o servidor em um grupo de tarefas
e cancela e/aguarda sua conclusão quando a conexão é encerrada. A validação da carga útil
limita a entrada de eco a 1.000 caracteres.

Este é um **transporte didático em processo**, e não um formato de transmissão de mensagens de um broker,
uma fila durável ou um mecanismo de autorização distribuída. Ele não afirma oferecer conectividade com
Event Grid, Event Hubs, Kafka ou Pulsar. Um adaptador de rede real
deve serializar e validar quadros e autenticar seus pares de forma independente.

## Preserve o contrato atual

Cada solicitação é autocontida; a descoberta não cria uma sessão.
Use `server/discover`, a versão e os recursos do cliente por solicitação, e
`resultType` nos resultados. As listas estáveis incluem dicas de cache atuais. Mantenha a
identidade da mensagem do transporte distinta do ID da solicitação JSON-RPC.

Envie notificações de progresso e diagnóstico específicas da solicitação junto com a
operação de origem. Retorne resultados MRTR `input_required` e processe a nova tentativa do
cliente, em vez de fazer chamadas RPC reversas não solicitadas. Valide qualquer
estado de continuação e não deduza autorização com base em uma partição de fila.

A entrega pelo menos uma vez de um broker durável não torna uma ferramenta com efeitos colaterais
exatamente uma vez. Defina a idempotência da aplicação, a supressão de duplicatas, a retenção
limitada, os prazos, o cancelamento e o tratamento de mensagens inválidas. A reentrega
após um resultado incerto não deve executar silenciosamente duas vezes uma operação paga.

## Alternativa padrão com HTTP

O [exemplo de HTTP](../../../../05-AdvancedTopics/samples/http_server.py) usa o transporte oficial Streamable HTTP
e verificações de Host/e Origin no loopback. Execute-o a partir do diretório do módulo:

```powershell
python samples\http_server.py
```

As solicitações POST atuais incluem `Mcp-Method` e `Mcp-Name` quando necessário.
`MCP-Protocol-Version` e os metadados do corpo devem corresponder. Fluxos GET, IDs de eventos SSE,
reentrega `Last-Event-ID` e cabeçalhos de sessão de protocolo não fazem parte
do transporte atual. Notificações de alteração de longa duração usam um fluxo POST
`subscriptions/listen` com adesão explícita.

O servidor de aritmética local é deliberadamente não autenticado e não contém dados
protegidos. Use o [exemplo de OAuth](../mcp-oauth2-demo/README.md) antes de
projetar uma implantação remota protegida.

## Exercício de design do Event Grid e do Event Hubs

Mantenha um endpoint MCP padrão na borda e use o broker por trás de uma ferramenta,
a menos que o cliente e o servidor implementem intencionalmente o mesmo transporte
personalizado. Isso preserva a interoperabilidade do cliente e isola a entrega do broker
do comportamento do protocolo.

Para o Event Grid, decida como um webhook confirma o recebimento separadamente da
conclusão da ferramenta, como eventos duplicados são detectados e onde uma resposta pode ser
recuperada. Para o Event Hubs, defina as chaves de partição, os checkpoints do consumidor,
a ordenação e a retenção. Em ambos os designs, use credenciais gerenciadas, privilégio mínimo,
criptografia, telemetria segura e autorização por operação.

Teste a entrega fora de ordem, a entrega duplicada, mensagens grandes demais,
cancelamento, solicitações expiradas e respostas perdidas. Meça a latência e a profundidade da fila
sob uma carga de trabalho limitada. Os testes do exemplo de fila não comprovam a entrega
em um broker Azure ativo, nem a implantação ou o desempenho; esses aspectos exigem recursos provisionados
e testes separados.

## Verificação e recapitulação

O exemplo de fila em processo oferece entrega durável? Não. Suas filas limitadas
demonstram a troca de mensagens e a limpeza em um único processo. Um adaptador distribuído
precisa ter autenticação, entrega e comportamento de repetição verificados de forma independente,
preservando o contrato de solicitação e resposta do MCP.

## Referências

- [Requisitos de transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [SDK do Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## O que vem a seguir

**Anterior:** [engenharia de contexto](../mcp-contextengineering/README.md) ·
**Próximo:** [recursos do protocolo](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->