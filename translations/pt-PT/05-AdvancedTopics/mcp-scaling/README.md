# Escalar uma aplicação MCP sem estado

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos executáveis utilizam Python **3.13.17**, `mcp` **2.3.0**, e as
[dependências fixadas do módulo](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa: 60–120 minutos**, sem contar a configuração, as transferências
e o aprovisionamento na cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
A escalabilidade aumenta a capacidade adicionando recursos ou cópias do serviço (réplicas).
Por exemplo, a latência p95 é o tempo de resposta dentro do qual 95% dos
pedidos medidos foram concluídos.
O tempo de vida (TTL) é o intervalo durante o qual um resultado em cache pode ser reutilizado.
Uma operação idempotente pode ser repetida sem provocar um efeito adicional.
Eventos enviados pelo servidor (SSE) transportam eventos do servidor através de HTTP. JSON-RPC é o
formato de mensagens utilizado para pedidos e respostas.

## Objetivos de aprendizagem

- Escalar réplicas sem depender do estado da ligação MCP.
- Limitar CPU, I/O, concorrência e custo do fornecedor.
- Utilizar indicações de cache sem ultrapassar os limites de autorização.
- Conceber o tratamento de falhas e medir o débito e a latência de cauda.

## Comece pelo protocolo efetivamente utilizado

Utilize [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Expõe uma ferramenta aritmética
e utiliza Streamable HTTP, e
liga-se apenas à interface de loopback, com verificações de Host e Origin.

A partir de `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

O servidor escuta em `http://127.0.0.1:8000` e permanece em execução até
premir Ctrl+C. Um processo em execução, por si só, não demonstra escalabilidade. Se a
porta já estiver a ser utilizada, pare o outro serviço local ou escolha uma porta livre numa
cópia do exemplo antes de tentar novamente.

Este é um exemplo local com dados públicos, **não uma implementação autenticada**, nem uma implementação autenticada.
Para cargas de trabalho protegidas, comece pelo
[exemplo OAuth](../mcp-oauth2-demo/README.md) e pelos
[requisitos de segurança](../mcp-security/README.md) antes de expor um serviço.

## Escalabilidade horizontal e vertical

Cada pedido atual inclui a versão do protocolo e as capacidades do cliente;
não existe uma negociação de inicialização nem `Mcp-Session-Id`. As réplicas sem estado
podem servir pedidos independentes. A descoberta não cria sessões persistentes,
e as listas de catálogo não variam consoante a ligação.

Mantenha o estado da aplicação num serviço partilhado autorizado, referenciado por
identificadores criados explicitamente pelo servidor. O
[exemplo de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) armazena deliberadamente os seus
identificadores de curta duração num único processo: demonstra a titularidade e a expiração,
**não** um armazenamento distribuído. Colocá-lo atrás de um balanceador de carga sem
substituir esse armazenamento faria com que os identificadores ficassem indisponíveis nas outras réplicas.

Para escalar verticalmente, reutilize as ligações ao fornecedor e torne I/O sensível ao cancelamento,
evite bloquear o ciclo de eventos e limite o trabalho por chamada. O servidor de pesquisa
reutiliza um único cliente HTTP; `stream_observations` aceita apenas 1-10 registos.
Utilize um conjunto limitado de trabalhadores para tarefas com utilização intensiva da CPU, em vez de criar um número ilimitado de
tarefas.

## Armazenamento em cache

A descoberta, as listas e as leituras de recursos incluem `ttlMs` e `cacheScope`.
Respeite um TTL igual a zero e a distinção entre dados de cache públicos e privados.
As chaves de cache para conteúdo protegido têm de incluir o contexto de autorização e os
parâmetros relevantes; um URI partilhado, por si só, não é suficiente.

Devolva as ferramentas por uma ordem estável e invalide deliberadamente os dados em cache.
Nunca coloque em cache um timeout do serviço a montante ou uma falha de autorização como um resultado vazio
bem-sucedido. Respeite a atualidade dos dados e as restrições de licenciamento do fornecedor.

## Fiabilidade e observabilidade

Defina prazos de ponta a ponta e timeouts por fornecedor. Limite as tentativas, introduza jitter
quando apropriado e exija idempotência da aplicação para efeitos secundários repetidos.
Uma resposta desligada não prova que uma operação não tenha sido executada.
Os IDs de eventos SSE e `Last-Event-ID` a repetição da entrega não fazem parte do transporte atual; volte a emitir um pedido adequado com um novo ID JSON-RPC.
com um novo ID JSON-RPC.

Meça a taxa de pedidos, a taxa de erros, a profundidade da fila, a utilização de recursos e a latência p50/p95/p99
. Mantenha os tokens e os dados privados das ferramentas fora da telemetria. Separe
falhas de admissão, falhas do fornecedor e erros de protocolo.

## Testes e evidências

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Estas são verificações funcionais, não um teste de capacidade. Conceba um teste de carga
com uma carga de trabalho fixa, um limite de concorrência, uma latência-alvo e um orçamento de falhas.
Execute-o em duas réplicas protegidas e num armazenamento de contexto partilhado. As verificações locais
não demonstram carga distribuída, escalabilidade automática nem tolerância a falhas na cloud; estas
exigem uma implementação aprovisionada e medições.

## Verificar e recapitular

Duas réplicas podem partilhar em segurança os identificadores de contexto deste exemplo tal como está? Não.
Os identificadores estão armazenados num único processo. Uma implementação com várias réplicas precisa de um
armazenamento partilhado autorizado, verificações em cada utilização e capacidade medida, em vez de
presumir que os testes funcionais demonstram um objetivo de débito.

## O que se segue

**Anterior:** [chamar um modelo diretamente](../mcp-sampling/README.md) ·
**Seguinte:** [segurança](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->