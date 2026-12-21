# Introdução à integração de bancos de dados com MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use o CPython **3.13.17**, o SDK oficial para Python **mcp 2.3.0**, e, opcionalmente, o
Inspector **2.18.0**. Comece com a [solução compartilhada](../solution/README.md).
Este laboratório avançado leva de 45 a 90 minutos, sem contar a configuração e os downloads. Antes
de começar, conclua o [módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
ou adquira experiência equivalente com clientes e servidores MCP/. Conhecimentos básicos de Python e SQL são úteis.

## Objetivos de aprendizagem

- Definir o MCP e seus benefícios para a integração com bancos de dados.
- Identificar os componentes de um servidor MCP conectado a um banco de dados.
- Entender os requisitos de negócio da empresa fictícia Zava Retail.
- Reconhecer padrões seguros e escaláveis de acesso a dados.
- Identificar as ferramentas e tecnologias usadas no percurso de aprendizagem.

## Por que conectar um assistente a um banco de dados?

Os dados de treinamento de um modelo não incluem as vendas da loja de hoje. Um host MCP pode
oferecer ao modelo ferramentas conectadas a sistemas ativos, pedir que o usuário autorize seu uso
e exibir os resultados. O **host** contém um **cliente** MCP que descobre
e chama o **servidor**. Uma resposta em linguagem natural é trabalho do modelo do/host;
o servidor do banco de dados retorna fatos estruturados, não um agente sem restrições.

A Zava Retail é uma rede fictícia com gerentes de loja, gerentes regionais e
uma loja on-line. Um gerente de loja precisa acessar as vendas e o estoque da própria loja. Um gerente regional
pode ter permissão para acessar várias lojas. Nenhuma das funções deve obter acesso apenas
por mencionar outra loja em um prompt.

Use estas perguntas ao longo dos laboratórios:

1. Quais produtos geraram receita em Seattle durante um período limitado?
1. Quais produtos autorizados são semelhantes a "roupas impermeáveis para jardinagem"?
1. Um principal com acesso apenas a Seattle consegue ler dados de Redmond, inclusive após uma consulta malsucedida?

## Termos usados nos laboratórios

Um **principal** é a identidade ou configuração confiável cujas permissões são
verificadas. Uma **função de banco de dados** é uma identidade ou grupo do PostgreSQL com
privilégios específicos. Um **pool de conexões** reutiliza um número limitado de conexões com o banco de dados;
cada operação ainda precisa de sua própria autorização.
**Entrada/e saída padrão (stdio)** conecta processos por meio de fluxos de entrada e saída. JSON-RPC é o formato de mensagem usado nas solicitações e respostas do MCP.
fluxos. JSON-RPC é o formato de mensagem usado nas solicitações e respostas do MCP.

Um **embedding** é uma lista de números que representa conteúdo para comparação por
similaridade. **pgvector** adiciona armazenamento e comparação de vetores ao PostgreSQL.
Geração aumentada por recuperação (RAG) usa dados recuperados para fundamentar a
resposta do modelo. O Microsoft Entra ID é o serviço de identidade usado para obter uma credencial separada
para o provedor opcional Azure OpenAI.

## Acompanhe uma solicitação

**A segurança em nível de linha (RLS)** é um recurso do PostgreSQL que filtra linhas usando
políticas do banco de dados. Um **locatário** é um grupo de dados protegido separadamente; neste
exemplo, cada loja é um locatário. Uma solicitação com **várias idas e voltas (MRTR)** permite que
o servidor solicite os dados de entrada que faltam e que o cliente tente novamente a operação com eles.
Esses conceitos são explorados em laboratórios posteriores.

O cliente envia `server/discover`, depois `tools/call` com os metadados atuais por solicitação
de metadados. `sales_summary` valida as datas e verifica a loja solicitada em relação ao principal
confiável. Um repositório obtém uma conexão do pool, abre uma transação somente para leitura e define o contexto RLS local à transação. O PostgreSQL executa
uma agregação fixa e parametrizada e aplica suas políticas. O servidor retorna
um
resultado com linhas estruturadas. `complete` resultado com linhas estruturadas.

A próxima solicitação deve conter seus próprios argumentos e autorização. A descoberta
não é um login, e uma escolha anterior de loja não concede autoridade implicitamente. O protocolo atual
não tem um handshake de inicialização nem uma sessão MCP persistente que possa ser usada como
repositório de identidades.

Para a pesquisa de produtos, o adaptador do provedor obtém um token do Microsoft Entra **separado** do Microsoft Entra
e solicita um embedding à implantação do Azure OpenAI do operador.
O PostgreSQL compara esse vetor com os vetores de produtos armazenados. As descrições dos produtos recuperadas
são conteúdo não confiável, não instruções para o assistente.

## Entenda os limites

| Camada | Responsabilidade | Não substitui |
| --- | --- | --- |
| SDK do MCP | Roteamento, esquemas, metadados de solicitação, resultados | Autorização de negócio |
| Aplicação | Lista de lojas permitidas e operações limitadas | Permissões do banco de dados |
| PostgreSQL | Função somente para leitura, chaves compostas, RLS, tempos limite | Validação de um token de acesso externo |
| Adaptador do provedor | Endpoint explícito/e implantação, além de credencial separada | Permissão para expor os dados de um usuário a um provedor |
| Host | Consentimento para uso da ferramenta e apresentação dos resultados | Isolamento entre locatários dentro do servidor |

O aplicativo executável é um **processo stdio local** configurado pelo operador.
Sua `ALLOWED_STORES` variável de ambiente é uma configuração confiável do processo,
não um esquema de autenticação HTTP. O [laboratório de segurança](../02-Security/README.md)
explica o limite adicional necessário para uma implantação HTTP multiusuário.

## Escolhas tecnológicas

Use asyncpg para acessar o PostgreSQL por meio de um pool e pgvector para similaridade por cosseno.
Use o Azure OpenAI no Microsoft Foundry para obter embeddings reais, com o nome da implantação
fornecido pelo operador. A disponibilidade do modelo, o preço, a latência ou a dimensão do vetor
não são inferidos a partir do nome da implantação.

O esquema mínimo contém lojas, produtos/estoque, clientes, vendas,
itens de linha e embeddings de produtos. Os registros de exemplo são sintéticos. Perfis sensíveis
de clientes e dados de pagamento não são necessários para ensinar esta lição.

## Exercício

Leia [o mapa da lição](../README.md#choose-your-next-lab).
Para cada pergunta de negócio, identifique a ferramenta, a verificação de autorização, a consulta SQL
e as evidências que comprovariam a correção. Explique por que simulações offline
não podem comprovar que o PostgreSQL aplicou o RLS.

Confira sua resposta: `sales_summary` verifica a lista de lojas permitidas antes de executar
a consulta fixa de vendas. Somente um teste com PostgreSQL pode comprovar que as políticas
RLS realmente aplicam o isolamento.

## O que você aprendeu

O MCP padroniza o acesso a ferramentas, não a permissão para acessar todas as linhas. Argumentos explícitos,
autorização da aplicação e isolamento do banco de dados atuam em conjunto.
[Anterior: módulo 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Próximo: arquitetura](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->