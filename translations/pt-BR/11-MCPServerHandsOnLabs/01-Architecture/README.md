# Conceitos básicos de arquitetura

Esta lição tem como público-alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Esta é uma lição de arquitetura para o [app compartilhado](../solution/README.md),
não um segundo servidor independente.
Reserve de 45 a 90 minutos, sem contar a configuração e os downloads. Leia a
[introdução](../00-Introduction/README.md) primeiro; o exercício offline
também exige a [configuração da solução](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Analise as camadas de protocolo, negócios, dados e infraestrutura.
- Explique a responsabilidade de cada componente.
- Projete um esquema relacional multi-inquilino.
- Implemente o gerenciamento do pool e do ciclo de vida dos recursos.
- Aplique padrões de tratamento de erros e registro de logs.
- Avalie as compensações arquiteturais.

## Siga o grafo de dependências

| Arquivo | Responsabilidade | Leia para entender |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, ferramentas, verificações de principal, MRTR | Limites das solicitações |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Configurações, protocolos de repositório e embedder, adaptadores reais | Ciclo de vida dos recursos e SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabelas de varejo, chaves, RLS e índices | Integridade dos dados |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Cliente oficial, descoberta e chamadas explícitas | Fluxo do protocolo no lado do host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestão de embeddings exclusiva para operadores | Separação das permissões de leitura e gravação |

`create_server(repository, embedder, principal)` compõe o SDK oficial com
dependências externas injetadas. Em produção, são construídos adaptadores reais em
`dependencies`; os testes constroem dublês no pacote de testes. Não há uma variável de ambiente de produção
que desative a segurança ou substitua o banco de dados por dados falsos.

O ciclo de vida de produção abre um pool e um cliente HTTP uma única vez e os fecha durante o
encerramento. Cada operação de banco de dados obtém sua própria conexão e transação.
Nunca mantenha uma conexão emprestada, seleção de loja ou token bearer em um
objeto global do processo de "usuário atual".

## Separe o ciclo de vida do transporte da autoridade

As solicitações MCP 2026-07-28 são autocontidas. Reutilizar uma conexão HTTP ou um canal
stdio não autentica uma nova operação. O principal do processo local é
definido pelo operador confiável, enquanto cada chamada de ferramenta fornece sua loja e
os parâmetros da consulta.

Para operações remotas com vários usuários, derive um principal de um token validado em
**cada solicitação HTTP**, e use esse principal, associado ao escopo da solicitação, no mesmo limite de
serviço. Não o torne `ALLOWED_STORES` controlado pelo cliente nem use um cabeçalho encaminhado
como identidade sem um contrato protegido e autenticado com o gateway.

Essas consultas limitadas não precisam de um identificador de aplicação entre chamadas. Se você
adicionar paginação ou um trabalho de relatório, torne o identificador explícito, opaco, de curta duração,
revogável e vinculado ao chamador autenticado, ao locatário, à operação e aos
argumentos normalizados. Reautorize cada consulta. Um identificador não é uma credencial
bearer nem uma permissão para alterar a loja.

## Projete a camada de banco de dados

Todas as tabelas pertencentes a um locatário incluem `store_id`. Chaves estrangeiras compostas impedem
que um item de linha em uma loja aponte para um produto ou uma venda de outra loja.
As consultas incluem uma condição explícita para a loja **e** usam RLS como defesa em profundidade.

`PostgresRepository.connection` abre `transaction(readonly=True)` e chama
`set_config('app.store_id', $1, true)`. O último `true` torna o contexto
local à transação. O commit, o rollback e o cancelamento devem liberar a
conexão sem deixar a loja do próximo chamador associada a ela.

A função de execução não é proprietária de tabela, superusuária nem `BYPASSRLS` função. Ela tem apenas privilégios de
SELECT. O pool limita a cinco as conexões simultâneas e
impõe um tempo limite de dez segundos para o comando/statement. Esses são limites de exemplo,
não recomendações universais de dimensionamento.

## Escolha erros e telemetria úteis

Falhas esperadas de entrada, autorização e dependências se tornam erros de ferramenta,
não relatórios bem-sucedidos vazios. Os detalhes do banco de dados e do/provedor ficam apenas nos diagnósticos do operador,
como tipos de falha sanitizados. Os nomes das ferramentas e o tempo decorrido são
rótulos operacionais seguros; prompts brutos, valores SQL, tokens e linhas de clientes
não são.

A ferramenta de relatório grava uma contagem de linhas sanitizada em stderr por meio do módulo
`logging` do Python. Ela não envia notificações de log MCP: o registro de logs do protocolo
(`logging/setLevel`, `notifications/message`) está obsoleto em 2026-07-28, portanto
o exemplo não depende do auxiliar de logs obsoleto do SDK. Uma solicitação que
fornece a chave de `io.modelcontextprotocol/logLevel` metadados ainda não recebe nenhuma notificação de log do
protocolo. Os logs do operador permanecem em stderr para que stdout continue contendo apenas
JSON-RPC do MCP.

## Exercício

Execute [o conjunto de testes offline](../solution/README.md#run-without-external-services).
Acompanhe, no código-fonte e nos testes, um relatório bem-sucedido e uma falha no banco de dados.
Em seguida, desenhe seu próprio limite de camadas para um principal remoto autenticado por token,
sem alterar a interface do repositório.

Compare um projeto com RLS em esquema compartilhado a bancos de dados separados por locatário. Discuta
a quantidade de conexões, as migrações, a recuperação de backups, os erros dos operadores e o raio de
impacto. Explique por que forçar varreduras de índice ou aumentar o pool sem medições
pode piorar o desempenho.

Confira sua resposta: uma configuração de loja local à transação termina com a transação,
enquanto o pool pode reutilizar a conexão. Um banco de dados separado por locatário oferece
um limite de isolamento diferente, mas exige mais trabalho de provisionamento e migração.

## O que você aprendeu

Compartilhe a infraestrutura, não a autoridade implícita do usuário.
[Anterior: introdução](../00-Introduction/README.md) |
[Próximo: segurança e multilocação](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->