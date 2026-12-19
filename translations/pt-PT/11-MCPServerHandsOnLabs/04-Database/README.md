# Conceção da base de dados e do esquema

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
O SQL nesta lição serve para configurar a base de dados, não um servidor MCP autónomo.
Reserve 45–90 minutos, sem contar com a instalação e o aprovisionamento. Conclua a
[configuração](../03-Setup/README.md); o exercício prático também requer
uma instalação PostgreSQL descartável, pgvector, `psql`e uma função de aprovisionamento.

## Objetivos de aprendizagem

- Conceber um esquema retalhista multi-inquilino.
- Utilizar PostgreSQL com pgvector.
- Configurar RLS para isolamento de dados.
- Gerar dados de teste sintéticos.
- Otimizar consultas retalhistas com base em planos medidos.
- Implementar e verificar procedimentos de cópia de segurança/e recuperação.

## Criar um modelo retalhista coerente

Leia o ficheiro [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) do princípio ao fim antes de o aplicar.
Cria seis tabelas com chaves de inquilino:

| Tabela | Finalidade | Relação importante |
| --- | --- | --- |
| `stores` | Registo de inquilinos | `store_id` chave primária |
| `products` | Catálogo, preços e inventário | `(store_id, product_id)` |
| `customers` | Registos sintéticos de clientes | `(store_id, customer_id)` |
| `sales` | Compras de clientes datadas | Chave externa composta de cliente |
| `sale_items` | Quantidade e preço do produto no momento da venda | Chaves externas compostas de venda e produto |
| `product_embeddings` | Vetores de pesquisa | Chave externa composta de produto |

O preço no momento da venda pertence ao artigo da venda, para que alterações posteriores aos preços do catálogo não
reescrevam as receitas históricas. As restrições numéricas impedem preços e
níveis de inventário negativos e quantidades de venda não positivas. As chaves compostas impedem
referências entre lojas, mesmo quando estas reutilizam os mesmos IDs numéricos de produto/e de cliente.

As seis tabelas ativam e impõem RLS. A política SELECT compara `store_id`
com uma definição local à transação e não devolve linhas se essa definição estiver
em falta/ou vazia. A `mcp_reader` função recebe apenas permissões SELECT.

## Aprovisionar uma base de dados de laboratório descartável

Utilize uma instalação PostgreSQL isolada, com pgvector disponível, e um serviço
protegido por palavra-passe, acessível apenas por loopback, ou um serviço privado aprovado. Não ative
a autenticação trust, não exponha um anfitrião partilhado nem reutilize uma base de dados de produção.

Como operador, crie uma **nova base de dados dedicada e vazia** utilizando as ferramentas
de base de dados aprovadas. Por exemplo, com as ferramentas `createdb` e `psql` do PostgreSQL
instaladas, selecione primeiro o anfitrião pretendido e o utilizador de aprovisionamento através da
configuração protegida do libpq. A identidade de aprovisionamento precisa de permissão para
criar a base de dados, as funções e a extensão. Num cluster partilhado, confirme primeiro que
os nomes das funções `mcp_reader` e `mcp_ingest` ainda não estão a ser utilizados: as funções são
globais ao cluster.

Os comandos seguintes são executados a partir de `solution`. Utilize uma solicitação de palavra-passe ou um ficheiro de credenciais
protegido, em vez de incluir uma palavra-passe num comando:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` normalmente não apresenta nada se a execução for bem-sucedida; cada `psql` comando termina com
`COMMIT`. Pare se algum comando falhar. Os ficheiros criam objetos; não eliminam
bases de dados existentes nem substituem silenciosamente um laboratório anterior. Os dados de exemplo requerem um
superutilizador de aprovisionamento, porque a RLS forçada também se aplica aos proprietários comuns.

Nesse cluster dedicado, aprovisione um início de sessão não proprietário que herde
`mcp_reader`. Utilize uma solicitação interativa de palavra-passe, não uma palavra-passe SQL guardada no código:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

No psql, execute `\password zava_app`, e depois conceda CONNECT à base de dados de laboratório dedicada
conforme exigido pela política de acesso à base de dados. Mantenha a função de aprovisionamento
e a função de ingestão separadas de `zava_app`. Verifique que o início de sessão de execução não consegue
criar objetos em `public` nem em `retail`; revogue os privilégios de criação no esquema public
se as predefinições do cluster ainda os concederem.

Para a fase de incorporação, crie um início de sessão **diferente** que herde `mcp_ingest`
e defina a respetiva palavra-passe interativamente:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

O esquema concede a este grupo acesso de leitura, além de INSERT/e UPDATE apenas nas incorporações,
com políticas de escrita limitadas à loja. Não concede permissões de escrita em vendas,/clientes ou
associação ao início de sessão de execução. Utilize este início de sessão apenas para `INGEST_DATABASE_URL`.

O ficheiro de dados de exemplo contém duas lojas, três produtos, clientes sintéticos e
vendas com totais conhecidos. Não contém **incorporações inventadas**. Execute-o como
o superutilizador de aprovisionamento dedicado; a RLS forçada não é uma justificação para
conceder permissões de escrita à função de execução.

## Verificar o isolamento real

Configure `TEST_DATABASE_URL` com o início de sessão de execução com permissões restritas e execute o
[teste RLS prático](../solution/README.md#verify-real-postgresql-isolation).
Verifica a ausência de contexto, ambas as lojas num conjunto de ligações de uma só ligação, pedidos concorrentes,
limpeza após reversão e escritas recusadas.

As simulações de transações offline não comprovam a RLS. Um analisador PostgreSQL não comprova
que a extensão pgvector existe nem que as concessões de funções e as políticas funcionam. Execute o
teste prático na sua própria base de dados para verificar essas propriedades.

## Compreender o armazenamento e os índices de vetores

O exemplo utiliza `vector(1536)`, distância de cosseno e um índice HNSW. Esta é uma
escolha explícita de esquema, não uma afirmação sobre os resultados de todos os modelos. As incorporações de ingestão e de
consulta têm de utilizar a mesma configuração do modelo de/implementação e a mesma dimensão.
Consulte [a pesquisa semântica](../07-Semantic-Search/README.md) antes de gerar vetores.
A distância de cosseno compara as direções dos vetores. Hierarchical Navigable Small World
((HNSW)) é um índice que permite encontrar eficientemente vetores próximos.

A consulta limitada de vendas tem um índice `(store_id, sold_on)` . As descrições dos produtos
têm um índice Generalized Inverted Index ((GIN)) para pesquisa de texto integral. A consulta simples de
classificação híbrida combinada pode não
utilizar otimamente nenhum dos índices de texto ou de/vetores; mantenha a classificação exata para laboratórios pequenos,
e depois avalie a recuperação de candidatos,/a fusão e os planos seletivos por inquilino com dados reais.

Utilize `EXPLAIN (ANALYZE, BUFFERS)` em consultas representativas, só de leitura, numa base de dados de
teste. Compare os planos e os resultados antes e/depois da indexação. Não force
`enable_seqscan=off`, não defina parâmetros privilegiados do servidor em ligações normais do conjunto
nem alegue valores de débito sem medições.

## Exercício de cópia de segurança e recuperação

Utilizando ferramentas `pg_dump`aprovadas, faça uma cópia de segurança apenas da base de dados dedicada do laboratório, em formato
personalizado. Restaure para uma **base de dados descartável diferente e vazia** com `pg_restore`
e interrompa a execução em caso de erro. As funções são objetos ao nível do cluster; recrie deliberadamente
a associação da função restrita e reveja as concessões após a restauração.

Verifique as contagens de linhas, os totais de receitas conhecidos, as dimensões dos vetores, a recusa de RLS sem
contexto e os resultados das lojas autorizadas na base de dados restaurada. A existência de um ficheiro
no disco não significa que o teste de recuperação tenha sido bem-sucedido. Proteja os ficheiros de cópia de segurança como
dados sensíveis e aplique a política de retenção da sua organização.

Verifique a sua compreensão: o início de sessão de execução não pode ser proprietário das tabelas nem contornar
a RLS. Os dados de exemplo incluem receitas de Seattle de `"160.00"` para dois impermeáveis;
o teste prático verifica este valor na base de dados real.

## O que aprendeu

A integridade do esquema, o princípio do menor privilégio, a RLS e o âmbito das transações reforçam-se
mutuamente. [Anterior: configuração](../03-Setup/README.md) |
[Seguinte: implementação do servidor](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->