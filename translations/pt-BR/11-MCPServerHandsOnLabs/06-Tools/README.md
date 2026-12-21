# Desenvolvimento de ferramentas

Esta lição tem como alvo [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Todas as ferramentas ficam no [servidor canônico](../../../../11-MCPServerHandsOnLabs/solution/server.py); não monte
um segundo aplicativo a partir de trechos parciais.
Reserve de 45 a 90 minutos, sem contar a configuração. Conclua
[implementação do servidor](../05-MCP-Server/README.md) e instale os
[requisitos de teste](../solution/README.md#run-without-external-services).

## Objetivos de aprendizagem

- Projetar ferramentas com parâmetros validados.
- Implementar acesso ao banco de dados resistente a injeções de SQL.
- Disponibilizar introspecção útil do esquema.
- Criar análises de vendas personalizadas.
- Expor erros explicitamente e degradar sem inventar dados.
- Limitar o trabalho das ferramentas e medir o desempenho.

## Escolha um contrato restrito

| Ferramenta | Argumentos de negócio obrigatórios | Resultado |
| --- | --- | --- |
| `health` | `store_id` | Disponibilidade do banco de dados |
| `schema` | `store_id` | Tabela de varejo visível/metadados das colunas |
| `sales_summary` | `start`, `end`; `store_id` fornecidos ou selecionados por meio do MRTR | Agregados de receita dos 50 principais produtos |
| `search_products` | `store_id`, `query`; opcional e limitado `limit`, `mode` | Correspondências semânticas ou híbridas de produtos |
| `recommend_products` | `store_id`, positivos `product_id`; opcional e limitado `limit` | Produtos semelhantes autorizados, excluindo a semente |

As datas descrevem um intervalo semiaberto `[start, end)` de no máximo 366 dias. O texto da busca
contém de 1 a 1.000 caracteres; os limites de resultados vão de 1 a 50. Os identificadores das lojas têm um
formato limitado, mas **é a lista de permissões do principal,**, e não esse formato, que concede acesso.

Anotações de ferramentas somente leitura ajudam os hosts a tomar decisões. Elas não impõem
permissões. Autorização, transações somente leitura, permissões apenas de SELECT, RLS
e parametrização é que impõem.

## Substitua SQL arbitrário por consultas nomeadas

O aplicativo oferece descoberta de esquema e análise de receita por meio de operações
explícitas. O modelo não pode enviar SQL, escolher uma função de conexão
definir diretamente o contexto de RLS nem fornecer identificadores arbitrários.

Revise `SALES_SQL` e `SEARCH_SQL` em [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
IDs de lojas, datas, vetores, texto e limites são valores vinculados. Uma lista de bloqueio de palavras-chave
ou uma verificação de texto “somente SELECT” não é um analisador de SQL nem uma barreira de segurança.

Para adicionar um novo relatório, especifique seus parâmetros de negócio, escreva uma consulta fixa,
delimite os joins de tenant e teste a autorização e a parametrização SQL antes de registrar
a ferramenta. Se os identificadores precisarem variar, mapeie uma pequena enumeração explícita para fragmentos SQL fixos
; placeholders vinculam valores, não sintaxe SQL.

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
O SDK adiciona os metadados da solicitação atual.

O servidor retorna `input_required` com uma `inputRequests.store` entrada cujo
método é `elicitation/create` e cujo `params.requestedSchema` é um esquema de objeto
compatível. Um cliente compatível coleta a escolha e, em seguida, tenta novamente a mesma ferramenta
e os argumentos com `inputResponses`. Reenvie os valores opacos `requestState` sem alterações se
o SDK tiver retornado um.

O manipulador usa `ctx.input_responses` e `types.ElicitResult` em Python,
não suposições sobre atributos camelCase no estilo do protocolo. Ele verifica aceitar/recusar/cancelar,
valida o valor selecionado e autoriza novamente antes de consultar. Nenhum trabalho no banco de dados
ocorre na rodada da pergunta ou no cancelamento.

O fluxo atual não precisa de um identificador de continuação do aplicativo: as datas permanecem
explícitas, e a resposta sobre a loja não é uma capacidade. Não confie em respostas de entrada repetidas ou
não solicitadas como autorização. Se um exercício posterior adicionar
trabalho sujeito à aprovação, vincule o estado da aprovação/ao chamador autenticado e à
ação exata; este exemplo de seleção de loja não é aprovação para efeitos colaterais.

## Retorne fatos e falhas úteis

O relatório usa um `CallToolResult` com conteúdo legível por humanos e
`structured_content`. Outras ferramentas retornam dicionários que o SDK envolve em
resultados atuais. Uma loja com acesso negado, um intervalo inválido, um embedding ausente ou uma falha de dependência
é um erro, nunca uma resposta vazia apresentada como sucesso.

A busca não retorna silenciosamente resultados por palavra-chave se o serviço de embedding falhar.
Torne a falha visível para que o host possa explicá-la, tentar novamente segundo uma política explicitamente
limitada ou escolher outra ferramenta. Não exponha respostas do provedor nem
detalhes da conexão com o banco de dados ao modelo.

## Exercício

Em `solution`, execute os testes de MRTR e validação:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Compare as chamadas sem loja, com loja cancelada e com loja não autorizada no
[código-fonte dos testes](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirme
que uma seleção de Redmond sob um principal autorizado apenas para Seattle não acessa nem
o repositório nem o provedor.

Projete um relatório de estoque limitado usando a coluna existente de estoque do produto.
Defina o contrato de autorização e de saída antes de adicioná-lo. Meça a
consulta com dados reais, em vez de tratar tempos curtos de testes offline como resultados de
testes de carga.

Verifique sua compreensão: solicitar uma loja por meio do MRTR fornece entrada,
não permissão. O servidor precisa autorizar a loja selecionada antes de acessar
o repositório ou o provedor.

## O que você aprendeu

Boas ferramentas expõem operações de negócio, não autoridade bruta.
[Anterior: implementação do servidor](../05-MCP-Server/README.md) |
[Próximo: busca semântica](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->