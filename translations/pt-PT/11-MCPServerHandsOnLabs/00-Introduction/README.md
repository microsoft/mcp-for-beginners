# Introdução à integração de bases de dados com MCP

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, o SDK oficial de Python **mcp 2.3.0**, e o opcional
Inspector **2.18.0**. Comece pela [solução partilhada](../solution/README.md).
Este laboratório avançado demora 45–90 minutos, sem contar a configuração e as transferências. Antes de
começar, conclua o [módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
ou adquira experiência equivalente com clientes MCP e/servidores. Conhecimentos básicos de Python e SQL são úteis.

## Objetivos de aprendizagem

- Definir MCP e as suas vantagens para a integração de bases de dados.
- Identificar os componentes de um servidor MCP com suporte de uma base de dados.
- Compreender os requisitos da empresa fictícia Zava Retail.
- Reconhecer padrões de acesso a dados seguros e escaláveis.
- Identificar as ferramentas e tecnologias utilizadas no percurso de aprendizagem.

## Porquê ligar um assistente a uma base de dados?

Os dados de treino de um modelo não incluem as vendas de hoje das lojas. Um anfitrião MCP pode
disponibilizar ao modelo ferramentas com suporte de sistemas ativos, pedir ao utilizador que aprove a sua utilização,
e apresentar os resultados. O **anfitrião** contém um **cliente MCP** que descobre
e chama o **servidor**. Uma resposta em linguagem natural é trabalho do modelo do/anfitrião;
o servidor da base de dados devolve factos estruturados, não um agente sem restrições.

A Zava Retail é uma cadeia fictícia com gerentes de loja, gerentes regionais e
uma loja online. Um gerente de loja precisa de aceder às próprias vendas e ao próprio inventário. Um gerente
regional pode ter autorização para aceder a várias lojas. Nenhum dos cargos deve obter acesso apenas
por indicar o nome de outra loja num pedido.

Utilize estas perguntas ao longo dos laboratórios:

1. Que produtos geraram receitas em Seattle durante um período delimitado?
1. Que produtos autorizados se assemelham a «roupa impermeável para jardinagem»?
1. Pode um principal com acesso apenas a Seattle ler dados de Redmond, inclusive após uma consulta falhada?

## Termos dos laboratórios

Um **principal** é a identidade ou configuração de confiança cujas permissões são
verificadas. Uma **função da base de dados** é uma identidade ou grupo PostgreSQL com
privilégios específicos. Um **conjunto de ligações** reutiliza um número limitado de ligações à base de dados; cada operação continua a precisar da sua própria
autorização.
**Entrada/e saída padrão (stdio)** liga processos através de fluxos de entrada e
saída. JSON-RPC é o formato de mensagens utilizado nos pedidos e respostas MCP.

Uma **incorporação** é uma lista de números que representa conteúdo para comparação por
similaridade. **pgvector** adiciona armazenamento e comparação de vetores ao PostgreSQL.
Geração aumentada por recuperação (RAG) utiliza dados recuperados para fundamentar a
resposta. Microsoft Entra ID é o serviço de identidade utilizado para obter uma credencial
separada para o fornecedor opcional Azure OpenAI.

## Rastrear um pedido

**A segurança ao nível da linha (RLS)** é uma funcionalidade do PostgreSQL que filtra linhas através de
políticas da base de dados. Um **inquilino** é um grupo de dados protegido separadamente; neste
exemplo, cada loja é um inquilino. Um **pedido com várias viagens de ida e volta (MRTR)** permite que
o servidor peça os dados em falta e que o cliente tente novamente a operação com esses dados.
Estes conceitos são explorados nos laboratórios seguintes.

O cliente envia `server/discover`, depois `tools/call` com metadados atuais para cada pedido
de metadados. `sales_summary` valida as datas e verifica se a loja solicitada está autorizada para o
principal de confiança. Um repositório obtém uma ligação do conjunto, abre uma
transação só de leitura e define o contexto RLS ao nível da transação. O PostgreSQL executa
uma agregação parametrizada fixa e aplica as respetivas políticas. O servidor devolve
um `complete` resultado com linhas estruturadas.

O pedido seguinte tem de incluir os próprios argumentos e a própria autorização. A descoberta
não é um início de sessão, e a escolha anterior de uma loja não é uma autoridade implícita. O protocolo atual
não tem uma negociação de inicialização nem uma sessão MCP persistente que possa ser utilizada como
repositório de identidades.

Para a pesquisa de produtos, o adaptador do fornecedor obtém um token Microsoft Entra **separado** do
Microsoft Entra e solicita uma incorporação à implementação Azure OpenAI do operador.
O PostgreSQL compara esse vetor com os vetores de produtos armazenados. As descrições dos produtos
recuperadas são conteúdo não fiável, não instruções para o assistente.

## Compreender os limites

| Camada | Responsabilidade | Não substitui |
| --- | --- | --- |
| SDK MCP | Encaminhamento, esquemas, metadados dos pedidos, resultados | Autorização empresarial |
| Aplicação | Lista de lojas permitidas e operações delimitadas | Permissões da base de dados |
| PostgreSQL | Função só de leitura, chaves compostas, RLS, limites de tempo | Validação de um token de acesso externo |
| Adaptador do fornecedor | Ponto final explícito/implementação e credencial separada | Permissão para expor os dados de um utilizador a um fornecedor |
| Anfitrião | Consentimento para ferramentas e apresentação de resultados | Isolamento de inquilinos dentro do servidor |

A aplicação executável é um processo **local stdio** configurado pelo operador.
A sua `ALLOWED_STORES` variável de ambiente é uma configuração de processo de confiança,
não um esquema de autenticação HTTP. O [laboratório de segurança](../02-Security/README.md)
explica o limite adicional necessário para uma implementação HTTP multiutilizador.

## Escolhas tecnológicas

Utilize asyncpg para o acesso agrupado ao PostgreSQL e pgvector para a semelhança do cosseno.
Utilize Azure OpenAI no Microsoft Foundry para obter incorporações reais, com um nome de implementação
fornecido pelo operador. Não se infere a disponibilidade do modelo, o preço, a latência ou a dimensão do vetor
a partir do nome de uma implementação.

O esquema mínimo contém lojas, produtos/inventário, clientes, vendas,
itens de linha e incorporações de produtos. Os registos de dados iniciais são sintéticos. Não são necessários perfis
sensíveis de clientes nem dados de pagamento para ensinar esta lição.

## Exercício

Leia [o mapa da lição](../README.md#choose-your-next-lab).
Para cada pergunta empresarial, identifique a ferramenta, a verificação de autorização, a consulta SQL
e as provas que demonstrariam a correção. Explique por que razão os mocks offline
não conseguem demonstrar que o PostgreSQL aplicou a RLS.

Verifique a sua resposta: `sales_summary` verifica a lista de lojas permitidas antes de executar
a consulta de vendas fixa. Só um teste no PostgreSQL pode demonstrar que as respetivas
políticas RLS aplicam efetivamente o isolamento.

## O que aprendeu

O MCP normaliza o acesso a ferramentas, não a permissão para aceder a todas as linhas. Argumentos explícitos,
autorização da aplicação e isolamento da base de dados funcionam em conjunto.
[Anterior: módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Seguinte: arquitetura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->