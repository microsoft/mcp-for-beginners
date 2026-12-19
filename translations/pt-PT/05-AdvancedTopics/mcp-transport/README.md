# Adaptar um transporte sem alterar o MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e o `mcp` SDK **2.3.0**, oficial fixado em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · 60–120 minutos estimados**, sem contar a configuração, as transferências,
e o aprovisionamento na cloud. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Um transporte transporta mensagens MCP entre um cliente e um servidor.
Uma mensagem inválida falha repetidamente ao ser processada e requer uma política deliberada de
tratamento, em vez de um ciclo de tentativas interminável.
Uma operação idempotente pode ser repetida sem causar um efeito adicional.
Os eventos enviados pelo servidor (SSE) são uma forma de um servidor enviar eventos através de HTTP.
JSON-RPC é o formato de mensagem utilizado para pedidos e respostas.
Um pedido com várias rondas de ida e volta (MRTR) permite que um servidor peça dados antes de o cliente
repetir a operação com uma resposta.

## Objetivos de aprendizagem

- Separe a semântica JSON-RPC/MCP do mecanismo de entrega de um transporte.
- Implemente filas com limites, correlação de respostas e limpeza após o cancelamento.
- Preserve os metadados por pedido e o comportamento de descoberta atual.
- Avalie as conceções com Event Grid/Event Hubs sem inventar interfaces de SDK.
- Prefira os transportes padrão quando um cliente interoperável precisa de se ligar.

## Executar o exemplo

O [transporte em fila](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstra
o limite do adaptador. Utiliza `Server` callbacks públicos de baixo nível,
fluxos de memória do SDK oficial e `ClientSession`.

A partir de `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

O exemplo de fila apresenta uma `echo` ferramenta e imprime `Bounded queue transport`.
Os testes apresentam o resumo de aprovação/reprovação. Se `mcp` não puder ser importado, ative
o ambiente a partir da [configuração do módulo](../README.md#run-and-validate).

Duas filas limitadas, com uma mensagem cada, transportam `SessionMessage` objetos entre o
cliente e o servidor. O SDK trata dos IDs dos pedidos, da descoberta, dos metadados da versão, dos
esquemas e dos envelopes de resposta. O adaptador inicia o servidor num grupo de tarefas e cancela-o, aguardando a sua conclusão
quando a ligação é fechada. A validação do payload/limita a entrada do eco a 1 000 caracteres.
Este é um transporte didático executado no mesmo processo,

um **transporte didático em processo,**, não um formato de transmissão de um broker,
uma fila durável nem um mecanismo de autorização distribuído. Não afirma oferecer conectividade com
Event Grid, Event Hubs, Kafka ou Pulsar. Um adaptador de rede real
tem de serializar e validar os frames e autenticar os pares de forma independente.

## Preservar o contrato atual

Cada pedido é autónomo; a descoberta não cria uma sessão.
Use `server/discover`, a versão e as capacidades do cliente por pedido, e
`resultType` nos resultados. As listas estáveis incluem as indicações atuais da cache. Mantenha distinta a
identidade da mensagem do transporte e o ID do pedido JSON-RPC.

Envie as notificações de progresso e diagnóstico associadas ao pedido juntamente com a
operação de origem. Devolva resultados `input_required` MRTR e processe a
repetição do cliente, em vez de iniciar chamadas RPC inversas não solicitadas. Valide qualquer
estado de continuação e não deduza a autorização a partir de uma partição da fila.

A entrega pelo menos uma vez de um broker durável não garante que uma ferramenta com efeitos secundários seja executada exatamente uma vez. Defina a idempotência da aplicação, a supressão de duplicados, a retenção limitada, os prazos, o cancelamento e o tratamento de mensagens inválidas. A reentrega
após um resultado incerto não pode executar silenciosamente uma operação paga duas vezes.
A reentrega após um resultado incerto não pode executar silenciosamente uma operação paga duas vezes.
A reentrega após um resultado incerto não pode executar silenciosamente uma operação paga duas vezes.

## Alternativa HTTP padrão

O [exemplo HTTP](../../../../05-AdvancedTopics/samples/http_server.py) utiliza o transporte HTTP Streamable oficial e as verificações
do transporte e de Host em loopback/de Origin. Execute-o a partir do diretório do módulo:

```powershell
python samples\http_server.py
```

Os pedidos POST atuais incluem `Mcp-Method` e `Mcp-Name` quando necessário.
`MCP-Protocol-Version` Os metadados do corpo têm de coincidir. Os fluxos GET, os IDs de eventos SSE,
a `Last-Event-ID` reentrega e os cabeçalhos de sessão do protocolo não fazem parte do transporte atual. As notificações de alterações de longa duração utilizam um fluxo POST
atual. As notificações de alterações de longa duração utilizam um fluxo POST
`subscriptions/listen` mediante adesão explícita.

O servidor de aritmética local não tem autenticação, intencionalmente, e não contém dados
protegidos. Utilize o exemplo [OAuth](../mcp-oauth2-demo/README.md) antes de
conceber uma implementação remota protegida.

## Exercício de conceção: Event Grid e Event Hubs

Mantenha um ponto de acesso MCP padrão na periferia e utilize o broker por trás de uma ferramenta,
a menos que tanto o cliente como o servidor implementem intencionalmente o mesmo transporte personalizado. Isto preserva a interoperabilidade do cliente e isola a
semântica de entrega do broker do comportamento do protocolo.
semântica de entrega do broker do comportamento do protocolo.

Para o Event Grid, decida como um webhook confirma a receção separadamente da
conclusão da ferramenta, como são detetados os eventos duplicados e onde pode ser
obtida uma resposta. Para o Event Hubs, defina as chaves de partição, os pontos de verificação dos consumidores,
a ordenação e a retenção. Em ambas as conceções, utilize credenciais geridas, o princípio do menor
privilégio, encriptação, telemetria segura e autorização por operação.

Teste a entrega fora de ordem, a entrega duplicada, as mensagens demasiado grandes,
o cancelamento, os pedidos expirados e as respostas perdidas. Meça a latência e a profundidade da fila
com uma carga de trabalho limitada. Os testes do exemplo de fila não comprovam a entrega, a implementação ou o desempenho de um broker Azure em funcionamento; estes exigem recursos aprovisionados e
testes separados.
testes separados.

## Verificar e recapitular

O exemplo de fila em processo oferece entrega durável? Não. As filas limitadas demonstram
a troca de mensagens e a limpeza num único processo. Um adaptador distribuído
requer autenticação, entrega e comportamento de repetição verificados de forma independente,
preservando o contrato de pedidos e respostas do MCP.

## Referências

- [Requisitos de transporte](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## O que se segue

**Anterior:** [engenharia de contexto](../mcp-contextengineering/README.md) ·
**Seguinte:** [funcionalidades do protocolo](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->