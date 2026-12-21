# Conceitos fundamentais de arquitetura

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e, opcionalmente, o Inspector **2.18.0**.
Esta é uma lição de arquitetura para a [aplicação partilhada](../solution/README.md),
não para um segundo servidor autónomo.
Reserve 45 a 90 minutos, excluindo a configuração e as transferências. Leia primeiro a
[introdução](../00-Introduction/README.md) ; o exercício offline
também requer a [configuração da solução](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Analisar as camadas de protocolo, negócio, dados e infraestrutura.
- Explicar a responsabilidade de cada componente.
- Conceber um esquema relacional multi-inquilino.
- Implementar a gestão de pools e do ciclo de vida dos recursos.
- Aplicar padrões de tratamento de erros e de registo.
- Avaliar os compromissos arquiteturais.

## Siga o grafo de dependências

| Ficheiro | Responsabilidade | Leia-o para compreender |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, ferramentas, verificações de principal, MRTR | Limites dos pedidos |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Definições, protocolos de repositório e de geração de embeddings, adaptadores reais | Ciclo de vida dos recursos e SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabelas de retalho, chaves, RLS e índices | Integridade dos dados |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Cliente oficial, descoberta e chamadas explícitas | Fluxo do protocolo no anfitrião |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Ingestão de embeddings reservada ao operador | Separação das permissões de leitura e escrita |

`create_server(repository, embedder, principal)` combina o SDK oficial com
dependências externas injetadas. Em produção, são criados adaptadores reais em
`dependencies`; os testes criam objetos simulados no pacote de testes. Não existe nenhuma variável de ambiente de produção
que desative a segurança ou substitua a base de dados por dados simulados.

O ciclo de vida em produção abre um pool e um cliente HTTP uma vez e fecha-os
no encerramento. Cada operação na base de dados obtém a sua própria ligação e transação.
Nunca mantenha uma ligação obtida do pool, uma seleção de loja ou um token bearer num
objeto «utilizador atual» global ao processo.

## Separe o ciclo de vida do transporte da autoridade

Os pedidos MCP 2026-07-28 são autónomos. Reutilizar uma ligação HTTP ou um pipe
stdio não autentica uma nova operação. O principal do processo local é
definido pelo seu operador de confiança, enquanto cada chamada de ferramenta fornece a sua loja e os
parâmetros de consulta.

Para operações remotas com vários utilizadores, obtenha um principal a partir de um token validado em
**cada pedido HTTP**, e utilize depois esse principal, limitado ao âmbito do pedido, na mesma
fronteira de serviço. Não permita que `ALLOWED_STORES` seja controlado pelo cliente nem utilize um cabeçalho reencaminhado
como identidade sem um contrato de gateway protegido e autenticado.

Estas consultas delimitadas não necessitam de um identificador de aplicação partilhado entre chamadas. Se
adicionar paginação ou uma tarefa de relatório, torne o identificador explícito, opaco, de curta duração,
revogável e associado ao autor da chamada autenticado, ao inquilino, à operação e aos
argumentos normalizados. Verifique novamente a autorização em cada consulta. Um identificador não é uma
credencial bearer nem uma permissão para mudar de loja.

## Conceba a camada de base de dados

Cada tabela pertencente a um inquilino inclui `store_id`. As chaves estrangeiras compostas impedem
que um item de linha de uma loja aponte para um produto ou uma venda de outra loja.
As consultas incluem um predicado explícito para a loja **e** utilizam RLS como defesa em profundidade.

`PostgresRepository.connection` abre `transaction(readonly=True)` e chama
`set_config('app.store_id', $1, true)`. O último `true` torna o contexto
local à transação. A confirmação, a reversão e o cancelamento têm todos de libertar a
ligação sem deixar associada a loja do autor da chamada anterior.

A função de execução não é proprietária da tabela, superutilizador nem uma função `BYPASSRLS` . Tem
apenas privilégios SELECT. O pool limita as ligações simultâneas a cinco e
impõe um tempo limite de dez segundos para comandos/instruções. Estes limites são exemplos,
não recomendações universais de dimensionamento.

## Escolha erros e telemetria úteis

As falhas esperadas de entrada, autorização e dependências tornam-se erros da ferramenta,
não relatórios vazios e bem-sucedidos. Os detalhes da base de dados/do fornecedor ficam apenas nos
diagnósticos do operador, sob a forma de tipos de falha expurgados. Os nomes das ferramentas e o tempo decorrido são
identificadores operacionais seguros; os prompts originais, valores SQL, tokens e linhas de dados de clientes
não o são.

A ferramenta de relatórios escreve uma contagem de linhas expurgada no stderr através do módulo
`logging` do Python. Não envia notificações de registo MCP: o registo no protocolo
(`logging/setLevel`, `notifications/message`) está obsoleto em 2026-07-28, pelo que
o exemplo não depende do auxiliar de registo obsoleto do SDK. Um pedido que
forneça a chave de metadados `io.modelcontextprotocol/logLevel` continua a não receber qualquer
notificação de registo do protocolo. Os registos do operador permanecem no stderr para que o stdout fique reservado ao
JSON-RPC do MCP.

## Exercício

Execute [a suite de testes offline](../solution/README.md#run-without-external-services).
Acompanhe no código-fonte e nos testes um relatório bem-sucedido e uma falha da base de dados.
Em seguida, desenhe a sua própria fronteira entre camadas para um principal remoto autenticado
por token, sem alterar a interface do repositório.

Compare uma arquitetura RLS com esquema partilhado com bases de dados separadas por inquilino. Analise
o número de ligações, as migrações, a recuperação de cópias de segurança, os erros do operador e o alcance
do impacto. Explique por que razão forçar pesquisas por índice ou aumentar um pool sem medições
pode piorar o desempenho.

Verifique a sua resposta: uma definição de loja local à transação termina com a transação,
enquanto o pool pode reutilizar a ligação. Uma base de dados separada por inquilino proporciona
uma fronteira de isolamento diferente, mas acrescenta trabalho de provisionamento e migração.

## O que aprendeu

Partilhe a infraestrutura, não a autoridade implícita dos utilizadores.
[Anterior: introdução](../00-Introduction/README.md) |
[Seguinte: segurança e multi-inquilinato](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->