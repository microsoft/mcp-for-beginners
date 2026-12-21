# Integração de pesquisa semântica

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Os [adaptadores de provedor e repositório](../../../../11-MCPServerHandsOnLabs/solution/retail.py) e o
[comando de ingestão](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) são o código-fonte executável desta etapa.
Reserve de 45 a 90 minutos, sem contar a configuração e o provisionamento na nuvem. Conclua o
[desenvolvimento de ferramentas](../06-Tools/README.md). A ingestão e a pesquisa ao vivo exigem
o banco de dados do laboratório 04 e a configuração opcional do provedor do laboratório 03;
os testes do adaptador não exigem nenhum desses serviços.

## Objetivos de aprendizagem

- Integrar embeddings do Azure OpenAI no Microsoft Foundry.
- Usar similaridade de cosseno com pgvector.
- Criar pesquisa de produtos em linguagem natural.
- Combinar sinais de texto completo e vetoriais.
- Medir e otimizar consultas vetoriais.
- Gerar recomendações com base na similaridade entre produtos.

## Manter a ingestão e a recuperação compatíveis

Um embedding é uma representação numérica, não um identificador de documento nem uma
permissão. Compare vetores somente quando eles tiverem sido produzidos com configurações compatíveis de
modelo/e implantação e dimensões. Este exemplo solicita 1536 dimensões
e armazena `vector(1536)`. Selecione uma implantação que dê suporte a essa solicitação;
não deduza a compatibilidade pelo nome da implantação escolhido pelo usuário.

O adaptador de provedor do aplicativo usa o endpoint do recurso mais
`/openai/v1/embeddings`. O `model` é o nome real da implantação.
Ele obtém um token de acesso do Entra separado para o provedor e não encaminha
um token MCP. Consulte o [guia oficial de embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Não há fallback para vetores aleatórios ou classificações inventadas. Falhas HTTP são
erros visíveis; vetores malformados, não finitos, nulos ou com comprimento incorreto são rejeitados.
O teste do provedor injetado verifica a solicitação enviada e o formato da resposta,
mas a verificação de uma implantação e identidade reais exige uma chamada ao vivo com
credenciais apropriadas.

## Gerar vetores de produtos

Conclua a [configuração do banco de dados](../04-Database/README.md) e a
[configuração do provedor](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Revise as descrições antes de enviá-las a qualquer provedor externo. Os
registros incluídos são sintéticos; os dados reais do/catálogo e dos clientes podem ter requisitos adicionais de
residência de dados e confidencialidade.

Forneça `INGEST_DATABASE_URL` somente ao processo de ingestão do operador, usando
o login restrito separado que herda as permissões `mcp_ingest` do laboratório 04. Ele pode ler
descrições de produtos e inserir embeddings com políticas de escopo por loja, mas não
modificar dados de vendas ou de clientes. Isso é separado do login de execução. A ingestão
não recebe texto arbitrário de um chamador MCP e não é exposta como ferramenta.

Em `solution`, execute:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Forneça também `DATABASE_URL` e `ALLOWED_STORES` conforme descrito na
[configuração da solução](../solution/README.md#run-against-real-dependencies), e
as configurações do provedor do laboratório 03. O programa de ingestão não exibe uma mensagem de sucesso:
uma saída normal significa que ele terminou; um erro é exibido se houver falha. Limpe o
DSN de ingestão do terminal depois, usando `Remove-Item Env:INGEST_DATABASE_URL`.

A ingestão aplica escopo por loja a cada transação, chama o provedor real fora
da transação e, em seguida, vincula o vetor retornado como um valor SQL. Ela não
mantém uma transação do banco de dados aberta enquanto aguarda uma solicitação externa de embedding.
Executar novamente atualiza os `(store_id, product_id)` embeddings existentes.

O pequeno laboratório usa uma implantação configurada e não mantém cache de embeddings. Para uma
migração de modelo, recrie o corpus de vetores em uma tabela e índice versionados/e
alterne as consultas atomicamente; não misture vetores antigos e/novos. Uma chave de cache de produção
deve incluir o locatário, a/classificação dos dados, a versão do modelo, as dimensões e o
texto normalizado, com tamanho limitado, expiração e invalidação.

## Comparar recuperação semântica e híbrida

Chame `search_products` por meio de um host compatível, como a
[configuração opcional do VS Code](../09-VS-Code/README.md), com:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Este é o objeto de argumentos da ferramenta. A ferramenta verifica a autorização **antes**
de chamar o provedor, portanto lojas com acesso negado não consomem recursos do provedor nem
leituras do banco de dados. O `client.py` fornecido demonstra `sales_summary` apenas;
ele não executa esta pesquisa. Sem um host compatível, use os testes offline do
provedor e do protocolo; eles não exercitam a pesquisa ao vivo.

O modo semântico classifica por `1 - cosine_distance`. O modo híbrido combina essa pontuação
com a classificação de texto completo do PostgreSQL usando pesos explícitos do exemplo: 0,7 e 0,3.
Essas pontuações não são probabilidades de relevância calibradas, e os pesos não são
um valor ótimo respaldado por evidências. Um desempate determinístico pelo ID do produto estabiliza a
classificação quando as pontuações são iguais.

A consulta híbrida fixa prioriza a clareza e a avaliação exata em um conjunto de dados pequeno.
Ela não afirma oferecer recuperação eficiente de candidatos por HNSW. Para dados maiores, compare
conjuntos de candidatos filtrados por locatário, fusão de classificação recíproca e referências exatas
antes de alterar o comportamento da recuperação. A fusão de classificação recíproca combina classificações
usando a posição de cada item nas listas; a revocação mede quantos itens relevantes
uma pesquisa encontra. Avalie a revocação após a filtragem por RLS.

## Recomendar produtos relacionados

`recommend_products(store_id, product_id, limit)` lê o vetor do produto de origem
no mesmo contexto de loja, consulta produtos semelhantes e exclui o produto de origem.
Um ID de produto de outra loja não contorna a RLS nem a verificação de loja
do aplicativo. A ausência de embeddings gera erros explícitos.

A pesquisa retorna IDs, nomes, descrições e similaridade dos produtos de origem. Um host
pode usar esses dados como contexto de geração aumentada por recuperação, com citações
e separação entre instruções e/dados. Este exemplo não inventa uma implantação de modelo de chat
nem envia silenciosamente os resultados da pesquisa a um segundo provedor.

## Praticar

Prepare um pequeno conjunto de relevância: texto da consulta, loja autorizada, produtos esperados
e itens deliberadamente irrelevantes. Compare a revocação semântica e híbrida com um
limite fixo, a latência e o custo do provedor. Inclua resultados vazios e uma loja sem
vetores. Nunca alegue que essas medições foram feitas com respostas simuladas do provedor.

Execute primeiro os testes do adaptador de provedor em `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Os testes devem terminar sem falhas; eles usam um provedor injetado.
Após a ingestão ao vivo, verifique a quantidade de vetores e as/dimensões por loja e execute a pesquisa
usando a função de execução. Registre o modelo real, a/implantação, a/versão e as datas com
suas medições.

Verifique sua compreensão: se os embeddings do provedor falharem, a pesquisa retornará um
erro em vez de resultados fabricados. Uma comparação de relevância ao vivo exige
vetores reais gerados com configurações compatíveis de modelo e dimensões.

## O que você aprendeu

Uma recuperação útil exige vetores compatíveis, isolamento entre locatários e relevância
medida. [Anterior: desenvolvimento de ferramentas](../06-Tools/README.md) |
[Próximo: testes e depuração](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->