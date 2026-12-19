# Escale uma aplicação MCP sem estado

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos executáveis usam Python **3.13.17**, `mcp` **2.3.0**, e as
[dependências fixadas do módulo](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem contar configuração, downloads,
e provisionamento na nuvem. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
Escalar aumenta a capacidade adicionando recursos ou cópias do serviço (réplicas).
A latência p95 é o tempo de resposta dentro do qual 95% das
solicitações medidas foram concluídas.
Tempo de vida (TTL) é o intervalo durante o qual um resultado armazenado em cache pode ser reutilizado.
Uma operação idempotente pode ser repetida sem causar um efeito adicional.
Eventos enviados pelo servidor (SSE) transporta eventos do servidor por HTTP. JSON-RPC é o
formato de mensagem usado para solicitações e respostas.

## Objetivos de aprendizagem

- Escale réplicas sem depender do estado da conexão MCP.
- Limite o uso de CPU, I/O, a concorrência e os custos do provedor.
- Use dicas de cache sem ultrapassar limites de autorização.
- Projete o tratamento de falhas e meça a taxa de transferência e a latência de cauda.

## Comece pelo protocolo real

Use [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Ele expõe uma ferramenta de aritmética,
usa HTTP Streamable e
se vincula apenas ao loopback, com verificações de Host e Origin.

Do `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

O servidor escuta em `http://127.0.0.1:8000` e permanece em execução até você
pressionar Ctrl+C. Um processo em execução, por si só, não demonstra escalabilidade. Se a
porta já estiver em uso, pare o outro serviço local ou escolha uma porta livre em
uma cópia do exemplo antes de tentar novamente.

Esta é uma fixture de dados públicos **local**, não uma implantação autenticada.
Para cargas de trabalho protegidas, comece pelo
[exemplo OAuth](../mcp-oauth2-demo/README.md) e pelos
[requisitos de segurança](../mcp-security/README.md) antes de expor um serviço.

## Escalonamento horizontal e vertical

Cada solicitação atual carrega a versão do protocolo e os recursos do cliente;
não há handshake de inicialização nem `Mcp-Session-Id`. As réplicas sem estado
podem atender solicitações independentes. A descoberta não cria sessões persistentes,
e as listas de catálogo não variam por conexão.

Mantenha o estado da aplicação em um serviço compartilhado autorizado, referenciado por
identificadores explícitos emitidos pelo servidor. A
[fixture de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) armazena deliberadamente seus
identificadores de curta duração em um único processo: ela demonstra propriedade e expiração,
**não** um armazenamento distribuído. Colocá-la atrás de um balanceador de carga sem
substituir esse armazenamento tornaria os identificadores indisponíveis em outras réplicas.

Para o escalonamento vertical, reutilize conexões de provedores, torne I//O ciente de cancelamento,
evite bloquear o loop de eventos e limite o trabalho por chamada. O servidor de busca
reutiliza um único cliente HTTP; `stream_observations` aceita somente de 1 a 10 registros.
Use um pool limitado de workers para trabalhos intensivos em CPU, em vez de criar
tarefas ilimitadas.

## Armazenamento em cache

A descoberta, as listas e as leituras de recursos incluem `ttlMs` e `cacheScope`.
Respeite um TTL zero e a distinção entre dados públicos e privados em cache.
As chaves de cache para conteúdo protegido devem incluir o contexto de autorização e
os parâmetros relevantes; um URI compartilhado, por si só, não basta.

Retorne ferramentas em uma ordem estável e invalide os dados em cache deliberadamente.
Nunca armazene em cache um tempo limite de upstream ou uma falha de autorização como um resultado vazio
bem-sucedido. Respeite o frescor dos dados e as restrições de licenciamento do provedor.

## Confiabilidade e observabilidade

Defina prazos de ponta a ponta e tempos limite por provedor. Limite as tentativas, adicione jitter
quando apropriado e exija idempotência na aplicação para efeitos colaterais
repetidos. Uma resposta desconectada não prova que uma operação não foi executada.
Os IDs de eventos SSE e `Last-Event-ID` a reentrega não fazem parte do transporte
atual; reemita uma solicitação apropriada com um novo ID JSON-RPC.

Meça a taxa de solicitações, a taxa de erros, a profundidade da fila, o uso de recursos e os percentis p50/p95/p99
de latência. Mantenha tokens e dados privados de ferramentas fora da telemetria. Separe
falhas de admissão, falhas de provedores e erros de protocolo.

## Testes e evidências

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Estas são verificações funcionais, não um benchmark de capacidade. Projete um teste de carga
com uma carga de trabalho fixa, um limite de concorrência, uma latência-alvo e um orçamento de falhas.
Execute-o em duas réplicas protegidas e em um armazenamento de contexto compartilhado. As
verificações locais não comprovam carga distribuída, escalonamento automático ou failover na nuvem; isso
exige uma implantação provisionada e medições.

## Verificação e resumo

Duas réplicas podem compartilhar com segurança os identificadores de contexto desta fixture como está? Não.
Os identificadores ficam em um único processo. Uma implantação com várias réplicas precisa de um
armazenamento compartilhado autorizado, verificações a cada uso e capacidade medida, em vez de
presumir que testes funcionais comprovem uma meta de taxa de transferência.

## Próximos passos

**Anterior:** [chamar um modelo diretamente](../mcp-sampling/README.md) ·
**Próximo:** [segurança](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->