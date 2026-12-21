# Desenvolvimento de ferramentas

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize o CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Todas as ferramentas encontram-se no [servidor canónico](../../../../11-MCPServerHandsOnLabs/solution/server.py); não construa
uma segunda aplicação a partir de fragmentos parciais.
Reserve 45–90 minutos, sem contar com a configuração. Conclua a
[implementação do servidor](../05-MCP-Server/README.md) e instale os
[requisitos de teste](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Conceber ferramentas com parâmetros validados.
- Implementar acesso à base de dados resistente a injeção de SQL.
- Disponibilizar introspeção útil do esquema.
- Criar análises de vendas personalizadas.
- Apresentar erros explicitamente e degradar sem inventar dados.
- Limitar o trabalho das ferramentas e medir o desempenho.

## Escolha um contrato restrito

| Ferramenta | Argumentos de negócio obrigatórios | Resultado |
| --- | --- | --- |
| `health` | `store_id` | Estado da base de dados |
| `schema` | `store_id` | Tabela de retalho visível/metadados das colunas |
| `sales_summary` | `start`, `end`; `store_id` fornecida ou selecionada através de MRTR | Agregados de receitas dos 50 principais produtos |
| `search_products` | `store_id`, `query`; opcional e limitado `limit`, `mode` | Correspondências de produtos semânticas ou híbridas |
| `recommend_products` | `store_id`, positivas `product_id`; opcional e limitado `limit` | Produtos semelhantes autorizados, excluindo o produto inicial |

As datas definem um intervalo semiaberto `[start, end)` com, no máximo, 366 dias. O texto de pesquisa
tem entre 1 e 1000 caracteres; os limites dos resultados são de 1 a 50. Os identificadores de loja têm um
formato limitado, mas é **a lista de permissões do principal**, e não esse formato, que concede acesso.

As anotações de ferramentas só de leitura ajudam os anfitriões a tomar decisões. Não impõem
permissões. A autorização, as transações só de leitura, as permissões apenas de SELECT, o RLS
e a parametrização é que o fazem.

## Substitua SQL arbitrário por consultas com nomes definidos

A aplicação suporta a descoberta do esquema e a análise de receitas através de operações
explícitas. O modelo não pode enviar SQL, escolher uma função de ligação,
definir diretamente o contexto de RLS ou fornecer identificadores arbitrários.

Consulte `SALES_SQL` e `SEARCH_SQL` em [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Os IDs das lojas, as datas, os vetores, o texto e os limites são valores vinculados. Uma lista de bloqueio de palavras-chave
ou uma verificação de texto do tipo «apenas SELECT» não é um analisador SQL nem uma fronteira de segurança.

Para adicionar um novo relatório, especifique os respetivos parâmetros de negócio, escreva uma consulta fixa,
restrinja as junções por inquilino e teste a autorização e a vinculação SQL antes de registar
a ferramenta. Se os identificadores tiverem de variar, associe uma pequena enumeração explícita a fragmentos SQL
fixos; os marcadores de posição vinculam valores, não sintaxe SQL.

## Siga o fluxo MRTR

Chame `sales_summary` com datas, mas sem uma loja:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Este é um objeto de parâmetros de chamada de ferramenta, não um envelope JSON-RPC bruto completo.
O SDK acrescenta os metadados do pedido atual.

O servidor devolve `input_required` com uma entrada `inputRequests.store` cujo
método é `elicitation/create` e cujo `params.requestedSchema` é um esquema
de objeto. Um cliente compatível recolhe a escolha e, em seguida, volta a tentar a mesma ferramenta
e os mesmos argumentos com `inputResponses`. Reflita os dados opacos `requestState` sem alterações, caso
o SDK tenha devolvido um.

O processador utiliza `ctx.input_responses` e `types.ElicitResult` em Python,
e não suposições sobre atributos em camelCase, típicas do formato de transmissão. Verifica a aceitação,/a recusa,/o cancelamento,
valida o valor selecionado e volta a autorizar antes de consultar. Não ocorre qualquer operação na base de dados
durante a ronda de perguntas nem após o cancelamento.

O fluxo atual não precisa de um identificador de continuação da aplicação: as datas continuam
explícitas e a resposta da loja não é uma capacidade. Não confie em respostas de entrada reproduzidas ou
não solicitadas como autorização. Se um exercício posterior acrescentar trabalho sujeito a
aprovação, associe o estado de aprovação/ao chamador autenticado e à
ação exata; este exemplo de seleção de loja não constitui aprovação para efeitos secundários.

## Devolva factos e erros úteis

O relatório utiliza um `CallToolResult` com conteúdo legível por pessoas e
`structured_content`. As outras ferramentas devolvem dicionários, que o SDK envolve nos
resultados atuais. Uma loja não autorizada, um intervalo inválido, uma incorporação em falta ou uma falha de dependência
constituem um erro, nunca um resultado vazio apresentado como sucesso.

A pesquisa não devolve silenciosamente resultados por palavras-chave se o serviço de incorporação falhar.
Torne a falha visível para que o anfitrião a possa explicar, repetir segundo uma política
limitada e explícita, ou escolher outra ferramenta. Não divulgue ao modelo respostas do fornecedor nem
detalhes da ligação à base de dados.

## Pratique

Em `solution`, execute os testes de MRTR e de validação:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Compare chamadas com loja em falta, loja cancelada e loja não autorizada no
[código-fonte dos testes](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirme
que uma seleção de Redmond por parte de um principal autorizado apenas para Seattle não acede nem ao
repositório nem ao fornecedor.

Conceba um relatório de inventário limitado, utilizando a coluna existente de stock dos produtos.
Defina o contrato de autorização e de saída antes de o adicionar. Meça a
consulta com dados reais, em vez de considerar os tempos reduzidos dos testes offline como resultados de
testes de carga.

Verifique a sua compreensão: pedir uma loja através de MRTR fornece dados de entrada,
não permissão. O servidor tem de autorizar a loja selecionada antes de aceder
ao repositório ou ao fornecedor.

## O que aprendeu

As boas ferramentas expõem operações de negócio, não autoridade bruta.
[Anterior: implementação do servidor](../05-MCP-Server/README.md) |
[Seguinte: pesquisa semântica](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->