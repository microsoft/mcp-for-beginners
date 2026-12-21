# Integração da pesquisa semântica

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Os [adaptadores do fornecedor e do repositório](../../../../11-MCPServerHandsOnLabs/solution/retail.py) e o
[comando de ingestão](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) são o código-fonte executável desta etapa.
Reserve 45–90 minutos, excluindo a configuração e o aprovisionamento na cloud. Conclua
[o desenvolvimento de ferramentas](../06-Tools/README.md). A ingestão e a pesquisa em tempo real requerem
a base de dados do laboratório 04 e a configuração opcional do fornecedor do laboratório 03;
os testes do adaptador não requerem nenhum dos dois serviços.

## Objetivos de aprendizagem

- Integrar embeddings do Azure OpenAI no Microsoft Foundry.
- Utilizar a similaridade do cosseno do pgvector.
- Criar pesquisa de produtos em linguagem natural.
- Combinar sinais de pesquisa de texto integral e vetoriais.
- Medir e otimizar consultas vetoriais.
- Gerar recomendações com base na similaridade entre produtos.

## Manter a ingestão e a recuperação compatíveis

Um embedding é uma representação numérica, não um identificador de documento nem uma
permissão. Compare vetores apenas quando tiverem sido produzidos com definições de
modelo/e implementação compatíveis e com as mesmas dimensões. Este exemplo pede 1536 dimensões
e armazena `vector(1536)`. Selecione uma implementação que suporte esse pedido;
não deduza a compatibilidade a partir do nome da implementação escolhido pelo utilizador.

O adaptador do fornecedor da aplicação utiliza o ponto final do recurso, além de
`/openai/v1/embeddings`. O `model` é o nome real da implementação.
Obtém um token de acesso Entra separado para o fornecedor e não reencaminha
um token MCP. Consulte o [guia oficial de embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Não existe alternativa com vetores aleatórios ou classificações inventadas. As falhas HTTP são
erros visíveis; os vetores malformados, não finitos, nulos ou com comprimento incorreto são rejeitados.
O teste do fornecedor injetado verifica o pedido enviado e a estrutura da resposta,
mas a verificação de uma implementação e identidade reais requer uma chamada em tempo real com
credenciais adequadas.

## Gerar vetores de produtos

Conclua a [configuração da base de dados](../04-Database/README.md) e a
[configuração do fornecedor](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Reveja as descrições antes de as enviar a qualquer fornecedor externo. Os
registos incluídos são sintéticos; os dados reais do catálogo e dos/clientes podem estar sujeitos a requisitos adicionais de
residência dos dados e confidencialidade.

Forneça `INGEST_DATABASE_URL` apenas ao processo de ingestão do operador, utilizando
o início de sessão restrito separado que herda as permissões `mcp_ingest` do laboratório 04. Pode ler
descrições de produtos e inserir ou atualizar embeddings ao abrigo de políticas com âmbito por loja, mas não pode
modificar dados de vendas ou de clientes. É separado do início de sessão de execução. A ingestão
não recebe texto arbitrário de um chamador MCP nem é exposta como ferramenta.

Em `solution`, execute:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Forneça também `DATABASE_URL` e `ALLOWED_STORES` conforme descrito na
[configuração da solução](../solution/README.md#run-against-real-dependencies), bem como
as definições do fornecedor do laboratório 03. O programa de ingestão não apresenta uma mensagem de sucesso:
uma saída normal significa que terminou; em caso de falha, é apresentada uma mensagem de erro. Apague a
DSN de ingestão do terminal posteriormente com `Remove-Item Env:INGEST_DATABASE_URL`.

A ingestão aplica o âmbito da loja a cada transação, chama o fornecedor real fora
da transação e, em seguida, associa o vetor devolvido como um valor SQL. Não
mantém uma transação da base de dados aberta enquanto aguarda um pedido externo de embeddings.
Uma nova execução atualiza os `(store_id, product_id)` embeddings existentes.

O pequeno laboratório utiliza uma implementação configurada e não tem cache de embeddings. Para uma
migração de modelo, reconstrua o corpus de vetores numa tabela com índice/versionada e
altere as consultas atomicamente; não misture vetores antigos com/novos. A chave de uma cache de produção
tem de incluir o tenant, a/classificação dos dados, a versão do modelo, as dimensões e o
texto normalizado, com tamanho limitado, expiração e invalidação.

## Comparar a recuperação semântica e híbrida

Chame `search_products` através de um anfitrião compatível, como a configuração opcional do
[VS Code](../09-VS-Code/README.md), com:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Este é o objeto de argumentos da ferramenta. A ferramenta verifica a autorização **antes de**
chamar o fornecedor, pelo que as lojas cujo acesso é negado não consomem recursos do fornecedor nem
fazem leituras na base de dados. O `client.py` fornecido demonstra `sales_summary` apenas;
não executa esta pesquisa. Sem um anfitrião compatível, utilize antes os testes offline do
fornecedor e do protocolo; estes não exercitam a pesquisa em tempo real.

O modo semântico ordena por `1 - cosine_distance`. O modo híbrido combina essa pontuação
com a classificação da pesquisa de texto integral do PostgreSQL, utilizando ponderações de exemplo explícitas de 0,7 e 0,3.
Estas pontuações não são probabilidades de relevância calibradas, e as ponderações não são um
ótimo sustentado por evidências. Um desempate determinístico pelo ID do produto estabiliza a
ordenação quando as pontuações são iguais.

A consulta híbrida fixa privilegia a clareza e uma avaliação exata num conjunto de dados pequeno.
Não afirma permitir uma recuperação eficiente de candidatos HNSW. Para dados de maior dimensão, compare
conjuntos de candidatos filtrados por tenant, fusão de classificações recíprocas e linhas de base exatas
antes de alterar o comportamento da recuperação. A fusão de classificações recíprocas combina classificações
com base na posição de cada elemento nas listas; a revocação mede quantos elementos relevantes
uma pesquisa encontra. Avalie a revocação após a filtragem por RLS.

## Recomendar produtos relacionados

`recommend_products(store_id, product_id, limit)` lê o vetor do produto de origem
no mesmo contexto de loja, consulta produtos semelhantes e exclui o produto de origem.
Um ID de produto de outra loja não contorna a RLS nem a verificação da loja pela
aplicação. A ausência de embeddings é assinalada explicitamente como erro.

A pesquisa devolve os IDs, nomes e descrições dos produtos de origem, bem como a similaridade. Um anfitrião
pode utilizar esses factos como contexto de geração aumentada por recuperação, com citações
e separação entre instruções e/dados. Este exemplo não inventa uma implementação de modelo de conversação
nem envia silenciosamente os resultados da pesquisa para um segundo fornecedor.

## Praticar

Prepare um pequeno conjunto de relevância: texto da consulta, loja autorizada, produtos esperados
e itens deliberadamente irrelevantes. Compare a revocação semântica e híbrida com um
limite fixo, a latência e o custo do fornecedor. Inclua resultados vazios e uma loja sem
vetores. Nunca atribua estas medições a respostas simuladas do fornecedor.

Execute primeiro os testes do adaptador do fornecedor a partir de `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Os testes deverão terminar sem falhas; utilizam um fornecedor injetado.
Após a ingestão em tempo real, verifique a contagem de vetores e as/dimensões por loja e execute uma pesquisa
com a função de execução. Registe o modelo real, a/implementação, a/versão e as datas junto com
as suas medições.

Verifique a sua compreensão: se os embeddings do fornecedor falharem, a pesquisa devolve um
erro em vez de resultados fabricados. Uma comparação de relevância em tempo real requer
vetores reais gerados com definições compatíveis de modelo e dimensões.

## O que aprendeu

Uma recuperação útil requer vetores compatíveis, isolamento entre tenants e relevância
medida. [Anterior: desenvolvimento de ferramentas](../06-Tools/README.md) |
[Seguinte: testes e depuração](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->