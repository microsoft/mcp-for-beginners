# Segurança e multitenancy

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Leia os requisitos atuais de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [melhores práticas de segurança](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
juntamente com a [aplicação executável](../solution/README.md).
Reserve 45–90 minutos, excluindo a configuração e as transferências. Leia primeiro o
[laboratório de arquitetura](../01-Architecture/README.md) ; a verificação de isolamento em execução também requer a base de dados dedicada do
laboratório 04 [Leia](../04-Database/README.md).

## Objetivos de aprendizagem

- Implementar e verificar RLS para o isolamento de dados entre tenants.
- Conceber a autenticação e a autorização com o Microsoft Entra ID.
- Configurar o registo de auditoria com proteção de dados adequada.
- Aplicar defesa em profundidade na aplicação e na base de dados.
- Validar os controlos através de testes sistemáticos.
- Monitorizar eventos de segurança e definir um procedimento de resposta.

## Estabelecer o limite de confiança

A aplicação fornecida é **apenas stdio**. O operador local de confiança fornece
`DATABASE_URL` e `ALLOWED_STORES`. Os argumentos das ferramentas, as respostas de elicitação,
os metadados do cliente e o texto de produtos obtido não são fidedignos. Nenhum deles pode adicionar uma loja à lista de permissões do principal. Utilize um processo separado e credenciais restritas da base de dados
para cada limite de segurança local.
As políticas

`Principal.authorize` são executadas para cada operação de ferramenta antes do acesso ao fornecedor da base de dados/fornecedor
da base de dados. O MRTR apenas obtém uma escolha de loja em falta; nunca concede acesso. O autor da chamada pode enviar uma resposta de elicitação arbitrária, pelo que a autorização é novamente executada após a seleção. Nenhuma chamada de ferramenta anterior, resposta de descoberta, ligação ou estado de continuação opaco constitui prova de identidade.
O autor da chamada pode enviar uma resposta de elicitação arbitrária, pelo que a autorização é novamente executada após a seleção. Nenhuma chamada de ferramenta anterior, resposta de descoberta, ligação
ou estado de continuação opaco constitui prova de identidade.
ou estado de continuação opaco constitui prova de identidade.

## Aplicar controlos na base de dados

Reveja [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) e
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Utilize um início de sessão de tempo de execução sem privilégios de proprietário nem de superutilizador, que herde `mcp_reader`,
   não tem `BYPASSRLS`, e não tem privilégios de escrita nem de criação de esquemas.
1. Ative e force RLS em todas as tabelas pertencentes a tenants, incluindo embeddings
   e itens de linha. As chaves estrangeiras compostas incluem a chave do tenant.
1. Utilize políticas SELECT com uma configuração em falta que falhe de forma segura,/com uma loja vazia.
1. Abra uma transação só de leitura antes de definir o contexto com
   `set_config('app.store_id', $1, true)`.
1. Associe cada valor de consulta. Exponha operações nomeadas, não SQL fornecido pelo autor da chamada nem identificadores arbitrários de
   tabela/ou coluna.
1. Limite o intervalo de datas, o número de resultados, o tamanho do conjunto de ligações e o tempo de execução.

Uma configuração personalizada do PostgreSQL **não é um mecanismo de autenticação**. Qualquer pessoa que tenha
as credenciais de início de sessão da base de dados poderá conseguir defini-la. A aplicação tem de manter as suas credenciais da base de dados privadas, rejeitar lojas não autorizadas e não expor qualquer rota SQL arbitrária. Para uma proteção mais robusta contra uma aplicação comprometida, utilize
credenciais de tenant separadas,
bases de dados ou um mapeamento de identidade imposto pela base de dados.
credenciais de tenant separadas/bases de dados ou um mapeamento de identidade imposto pela base de dados.

`FORCE ROW LEVEL SECURITY` não restringe superutilizadores nem `BYPASSRLS` funções.
O aprovisionamento e a ingestão utilizam uma autoridade de operador separada. Nunca inclua essas credenciais na configuração do anfitrião MCP. O exemplo lê apenas nomes de clientes sintéticos; a inclusão de dados pessoais exige uma análise da classificação e da retenção de dados.
O aprovisionamento e a ingestão utilizam uma autoridade de operador separada. Nunca inclua essas credenciais na configuração do anfitrião MCP. O exemplo lê apenas nomes de clientes sintéticos; a inclusão de dados pessoais exige uma análise da classificação e da retenção de dados.
O aprovisionamento e a ingestão utilizam uma autoridade de operador separada. Nunca inclua essas credenciais na configuração do anfitrião MCP. O exemplo lê apenas nomes de clientes sintéticos; a inclusão de dados pessoais exige uma análise da classificação e da retenção de dados.

## Conceber um limite de autorização HTTP remoto

O principal local não é suficiente para o Azure Container Apps nem para um servidor HTTP partilhado.
O OAuth delega o acesso através de tokens; um **emissor** cria um token e a
respetiva **audiência** identifica o destinatário pretendido. O Proof Key for Code
Exchange (PKCE) associa um código de autorização ao cliente que o solicitou.
A falsificação de pedidos entre sites (CSRF) leva um navegador a efetuar um pedido indesejado; a
falsificação de pedidos do lado do servidor (SSRF) leva um servidor a obter um destino indesejado. A reatribuição de DNS altera os resultados da resolução de nomes para redirecionar um
pedido para um endereço não pretendido. A Segurança da Camada de Transporte
(TLS) (TLS) protege o
tráfego de rede. Implemente estes controlos antes de expor um ponto final:

| Área | Conceção necessária |
| --- | --- |
| Descoberta de recursos protegidos | Publique metadados RFC 9728 e um desafio `WWW-Authenticate` úteis; os clientes descobrem os metadados de servidores de autorização fidedignos através da RFC 8414 ou da descoberta OpenID Connect. |
| Fluxo de código de autorização | Utilize OAuth 2.1, PKCE com S256, correspondência exata do URI de redirecionamento, proteção contra CSRF e estado de utilização única e de curta duração. |
| Indicadores de recursos | Inclua a RFC 8707 `resource` nos pedidos de autorização e de token, identificando o URI canónico do servidor MCP. |
| Verificação de tokens | Em cada pedido, valide a assinatura,/o algoritmo, o emissor fidedigno, a audiência do servidor MCP, a validade/e o momento de ativação, e associe a identidade verificada às lojas no lado do servidor. |
| Validação da resposta do emissor | Registe o emissor esperado validado com o pedido PKCE. Compare qualquer valor presente `iss` exatamente, incluindo nas respostas de erro, antes de enviar o código para um ponto final de tokens. Rejeite a ausência de `iss` se os metadados o anunciarem `authorization_response_iss_parameter_supported=true`; se não for anunciado e estiver ausente, a especificação permite prosseguir. Não normalize a cadeia do emissor. |
| Registo de clientes | Prefira Client ID Metadata Documents ((CIMD)) ou o pré-registo, conforme suportado. O Dynamic Client Registration está obsoleto e não é a opção predefinida do novo exemplo. Trate os metadados obtidos como não fidedignos e proteja-se contra SSRF e reatribuição de DNS. |
| Credenciais para sistemas a jusante | Nunca encaminhe o token de acesso MCP do cliente para o PostgreSQL ou o Foundry. Obtenha um token separado para sistemas a jusante, com o âmbito adequado, ou uma/credencial. |
| Limite de rede | Utilize TLS, valide Host e Origin face a listas de permissões explícitas, rejeite origens inválidas, proteja a resolução de DNS e mantenha os ouvintes locais em loopback. A ausência de Origin não é autenticação. |
| Consentimento e âmbito | Solicite o mínimo de privilégios e exija uma elevação apenas para a operação atual. Um proxy requer o consentimento do utilizador por cliente antes da autorização de terceiros. |

Utilize o suporte atual do SDK para Streamable HTTP sem estado e clientes que suportem o protocolo atual.
Os pedidos HTTP não processados requerem cabeçalhos de encaminhamento correspondentes (`Mcp-Method`,
e `Mcp-Name` para operações nomeadas), metadados de versão e Authorization em
cada pedido. Não reintroduza um handshake, um ID de sessão, um ponto final SSE legado
ou uma configuração `logging/setLevel` persistente.

Esta lição descreve o limite remoto; a aplicação não inclui um verificador de tokens
nem um ponto final na cloud. Teste a interoperabilidade com servidores de autorização, gateways e o Entra
numa implementação real, incluindo testes negativos.

## Auditar e validar

Mantenha eventos de auditoria do operador relativos a recusas de autorização, resultados das ferramentas, duração
e um identificador de correlação não sensível. Restrinja o acesso e a retenção.
Não registe tokens bearer, cadeias de ligação, argumentos completos, embeddings de produtos
nem dados de clientes. Uma mensagem de registo é uma prova para investigação,
não uma prova de que o acesso foi recusado pelo PostgreSQL.

Execute os [testes offline](../solution/README.md#run-without-external-services)
para lojas recusadas e cancelamento do MRTR. Execute o
[teste da base de dados em funcionamento](../solution/README.md#verify-real-postgresql-isolation)
para testar RLS real, reutilização do conjunto de ligações, reversão e privilégios só de leitura. Os mocks testam apenas o contrato da aplicação; os testes de análise sintática de SQL testam apenas a sintaxe.
Os mocks testam apenas o contrato da aplicação; os testes de análise sintática de SQL testam apenas a sintaxe.

## Exercício

Crie uma tabela de ameaças que inclua um autor de chamada não fidedigno de ferramentas, um anfitrião comprometido, uma descrição de produto maliciosa, credenciais da base de dados divulgadas e uma função de operador atribuída por engano.
Para cada ameaça, identifique a prevenção, a deteção, o risco residual e um responsável.
Para cada ameaça, identifique a prevenção, a deteção, o risco residual e um responsável.

Para a autorização remota, acrescente planos de testes negativos para audiência incorreta, token expirado, emissor incorreto,
um `iss`emissor anunciado em falta, `iss`,
Origin não fidedigno, acesso à loja revogado e reutilização de identificadores entre tenants. Registe
a falha de protocolo HTTP/esperada e confirme que não ocorreu qualquer chamada a sistemas a jusante.

Verifique a tabela de ameaças: a divulgação de credenciais da base de dados de tempo de execução é um risco residual
porque uma configuração da base de dados, por si só, não autentica uma loja. Uma chamada de ferramenta recusada
não deve chegar ao repositório nem ao fornecedor.

Em caso de incidente, restrinja o acesso, preserve provas expurgadas de dados sensíveis e revogue as
credenciais/e os identificadores afetados através do processo aprovado; verifique os limites entre tenants,
e siga a [política de segurança](../../SECURITY.md). Não publique
publicamente detalhes de vulnerabilidades ainda não divulgadas.

## O que aprendeu

A autenticação estabelece quem está a efetuar a chamada; a autorização limita as operações;
a RLS constitui um controlo adicional da base de dados.
[Anterior: arquitetura](../01-Architecture/README.md) |
[Seguinte: configuração do ambiente](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->