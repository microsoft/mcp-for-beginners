# Design de banco de dados e esquema

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O SQL desta lição serve para configurar o banco de dados, não para criar um servidor MCP independente.
Reserve de 45 a 90 minutos, sem contar a instalação e o provisionamento. Conclua a
[configuração](../03-Setup/README.md); o exercício prático também exige uma instalação descartável do PostgreSQL,
pgvector e uma função de provisionamento `psql`.

## Objetivos de aprendizagem

- Projetar um esquema de varejo multi-inquilino.
- Usar PostgreSQL com pgvector.
- Configurar RLS para isolamento de dados.
- Gerar dados de teste sintéticos.
- Otimizar consultas de varejo com base em planos medidos.
- Implementar e verificar procedimentos de backup/e recuperação.

## Criar um modelo de varejo coerente

Leia [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) do início ao fim antes de aplicá-lo.
Ele cria seis tabelas com chaves de inquilino:

| Tabela | Finalidade | Relacionamento importante |
| --- | --- | --- |
| `stores` | Registro de inquilinos | `store_id` chave primária |
| `products` | Catálogo, preço e estoque | `(store_id, product_id)` |
| `customers` | Registros sintéticos de clientes | `(store_id, customer_id)` |
| `sales` | Compras de clientes com data | Chave estrangeira composta de cliente |
| `sale_items` | Quantidade e preço do produto no momento da venda | Chaves estrangeiras compostas de venda e produto |
| `product_embeddings` | Vetores de busca | Chave estrangeira composta de produto |

O preço no momento da venda pertence ao item da linha, para que alterações posteriores nos preços do catálogo não reescrevam
a receita histórica. Restrições numéricas impedem preços e níveis de
estoque negativos, bem como quantidades de venda não positivas. Chaves compostas impedem referências entre lojas
mesmo quando as lojas reutilizam os mesmos IDs numéricos de produto ou de/cliente.

As seis tabelas habilitam e forçam RLS. A política SELECT compara `store_id`
com uma configuração local da transação e não retorna nenhuma linha se essa configuração estiver
ausente/ou vazia. A função `mcp_reader` recebe apenas SELECT.

## Provisionar um banco de dados de laboratório descartável

Use uma instalação isolada do PostgreSQL com pgvector disponível e um listener local protegido por senha ou um serviço privado aprovado. Não habilite
autenticação trust, não exponha um host compartilhado nem reutilize um banco de dados de produção.
Não habilite autenticação trust, não exponha um host compartilhado nem reutilize um banco de dados de produção.

Como operador, crie um **novo banco de dados dedicado e vazio** usando as ferramentas
aprovadas para seu banco de dados. Por exemplo, com as ferramentas `createdb` e `psql` do PostgreSQL
instaladas, primeiro selecione o host pretendido e o usuário de provisionamento usando uma configuração libpq protegida. A identidade de provisionamento precisa ter permissão para
criar o banco de dados, as funções e a extensão. Em um cluster compartilhado, verifique primeiro se os nomes das funções
já
e `mcp_reader` não estão em uso: as funções são `mcp_ingest` válidas em todo o cluster.
no cluster inteiro.

Os comandos a seguir são executados a partir de `solution`. Use um prompt de senha ou um arquivo de credenciais protegido, em vez de incluir uma senha em um comando:
arquivo de credenciais protegido, em vez de incluir uma senha em um comando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` normalmente não exibe nada quando é executado com sucesso; cada `psql` comando termina com
`COMMIT`. Interrompa o processo se algum comando falhar. Os arquivos criam objetos; eles não excluem bancos de dados existentes nem sobrescrevem silenciosamente um laboratório anterior.
O seed exige um superusuário de provisionamento porque a RLS forçada se aplica aos proprietários comuns.
O seed exige um superusuário de provisionamento porque a RLS forçada se aplica aos proprietários comuns.

Nesse cluster dedicado, provisione um login que não seja proprietário e que herde
`mcp_reader`. Use um prompt interativo de senha, não uma senha SQL salva no repositório:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

No psql, execute `\password zava_app`, depois conceda CONNECT ao banco de dados dedicado do laboratório conforme necessário, de acordo com a política de acesso ao banco de dados. Mantenha a função de provisionamento
e a função de ingestão separadas de
. Verifique se o login de execução não pode `zava_app`criar objetos em
nem em `public` ; revogue os privilégios de criação no esquema public `retail`se os padrões do seu cluster ainda os concederem.
se os padrões do seu cluster ainda os concederem.

Para a etapa de embeddings, crie um login **diferente** que herde `mcp_ingest`
e defina sua senha interativamente:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

O esquema concede a esse grupo acesso de leitura, além de INSERT/e UPDATE somente em embeddings, com políticas de gravação restritas à loja. Ele não concede permissão de gravação em vendas
nem em clientes, ou associação à função, ao login de execução. Use esse login somente para/Use esse login somente para
Use esse login somente para `INGEST_DATABASE_URL`.

O arquivo seed contém duas lojas, três produtos, clientes sintéticos e vendas com totais conhecidos. Ele contém
O arquivo seed contém duas lojas, três produtos, clientes sintéticos e vendas com totais conhecidos. Ele contém **nenhum embedding inventado**. Execute-o como
o superusuário dedicado de provisionamento; a RLS forçada não é justificativa para conceder permissões de gravação à função de execução.
a RLS forçada não é justificativa para conceder permissões de gravação à função de execução.

## Verificar o isolamento real

Configure `TEST_DATABASE_URL` com o login de execução restrito e execute o
[teste prático de RLS](../solution/README.md#verify-real-postgresql-isolation).
Ele verifica a ausência de contexto, as duas lojas em um pool de uma conexão, solicitações simultâneas, a limpeza após rollback e gravações negadas.
Mocks de transação offline não comprovam a RLS. Um parser do PostgreSQL não comprova que a extensão pgvector existe nem que as concessões e políticas das funções funcionam. Execute o

Mocks de transação offline não comprovam a RLS. Um parser do PostgreSQL não comprova que a extensão pgvector existe nem que as concessões e políticas das funções funcionam. Execute o
teste prático no seu próprio banco de dados para verificar essas propriedades.
teste prático no seu próprio banco de dados para verificar essas propriedades.

## Entender o armazenamento e os índices de vetores

O exemplo usa `vector(1536)`, distância cosseno e um índice HNSW. Essa é uma escolha explícita de esquema, não uma afirmação sobre a saída de todos os modelos. Os embeddings de ingestão e
de consulta precisam usar a mesma configuração de
modelo de implantação e dimensão./modelo de implantação e dimensão.
Revise [a busca semântica](../07-Semantic-Search/README.md) antes de gerar vetores.
A distância cosseno compara as direções dos vetores. Hierarchical Navigable Small World
(HNSW) é um índice para encontrar vetores próximos com eficiência.

A consulta limitada de vendas tem um `(store_id, sold_on)` índice. As descrições dos produtos
têm um índice invertido generalizado (GIN) para busca de texto completo. A consulta simples de classificação
híbrida combinada talvez não
use de forma ideal nenhum dos índices de texto/ou de vetores; mantenha a classificação exata para laboratórios pequenos,
depois avalie a recuperação de candidatos/e a fusão de resultados, além dos planos seletivos por inquilino, com dados reais.

Use `EXPLAIN (ANALYZE, BUFFERS)` em consultas somente de leitura representativas em um banco de dados de teste
. Compare planos e resultados antes/e depois da indexação. Não force
`enable_seqscan=off`, não defina configurações privilegiadas do servidor em conexões comuns do pool
nem alegue números de capacidade sem medições.

## Exercício de backup e recuperação

Usando ferramentas `pg_dump`aprovadas, faça backup somente do banco de dados dedicado do laboratório no formato customizado. Restaure-o em um
outro banco de dados descartável e vazio **com** e interrompa em caso de erros. As funções são objetos no nível do cluster; recrie deliberadamente a associação da função restrita `pg_restore`
e revise as concessões após a restauração.
e revise as concessões após a restauração.

Verifique as contagens de linhas, os totais de receita conhecidos, as dimensões dos vetores, a negação de RLS sem contexto e os resultados das lojas autorizadas no banco de dados restaurado. Um arquivo
existente no disco não significa que o teste de recuperação foi bem-sucedido. Proteja os arquivos de backup como
dados confidenciais e siga a política de retenção da sua organização.
dados confidenciais e siga a política de retenção da sua organização.

Verifique sua compreensão: o login de execução não deve ser proprietário das tabelas nem ignorar a RLS. O seed inclui receita de Seattle de
para duas jaquetas de chuva; `"160.00"` o teste prático verifica esse valor no banco de dados real.
o teste prático verifica esse valor no banco de dados real.

## O que você aprendeu

A integridade do esquema, o privilégio mínimo, a RLS e o escopo da transação se reforçam mutuamente.
A integridade do esquema, o privilégio mínimo, a RLS e o escopo da transação se reforçam mutuamente. [Anterior: configuração](../03-Setup/README.md) |
[Próximo: implementação do servidor](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->