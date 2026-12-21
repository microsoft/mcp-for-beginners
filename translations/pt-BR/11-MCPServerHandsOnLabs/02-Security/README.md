# Segurança e multilocação

Esta lição tem como alvo [a especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, e o Inspector opcional **2.18.0**.
Leia os requisitos atuais de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e [práticas recomendadas de segurança](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
junto com o [app executável](../solution/README.md).
Reserve de 45 a 90 minutos, sem contar a configuração e os downloads. Leia primeiro o
[laboratório de arquitetura](../01-Architecture/README.md) ; a verificação de isolamento ao vivo também requer o banco de dados dedicado do
laboratório 04 [Aprendizagem](../04-Database/README.md).

## Objetivos de aprendizagem

- Implemente e verifique o RLS para o isolamento de dados entre locatários.
- Projete autenticação e autorização com o Microsoft Entra ID.
- Configure o registro de auditoria com proteção de dados adequada.
- Aplique defesa em profundidade no aplicativo e no banco de dados.
- Valide os controles por meio de testes sistemáticos.
- Monitore eventos de segurança e defina um procedimento de resposta.

## Estabeleça o limite de confiança

O aplicativo fornecido é **somente stdio**. Seu operador local confiável fornece
`DATABASE_URL` e `ALLOWED_STORES`. Os argumentos das ferramentas, as respostas de elicitação,
os metadados do cliente e o texto do produto recuperado não são confiáveis. Nenhum deles pode adicionar uma loja à lista de permissões do principal. Use um processo separado e uma credencial de banco de dados restrita
para cada limite de segurança local.
O

`Principal.authorize` é executado para cada operação de ferramenta antes do acesso ao banco de dados/provedor
. O MRTR apenas obtém uma escolha de loja ausente; ele nunca concede acesso.
O chamador pode enviar uma resposta de elicitação arbitrária, então a autorização é executada novamente após a seleção. Nenhuma chamada anterior de ferramenta, resposta de descoberta, conexão
ou estado de continuação opaco serve como prova de identidade.
Camada

## Aplique controles no banco de dados

Revise [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) e
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Use um login de execução que não seja proprietário nem superusuário e que herde `mcp_reader`,
   não tenha `BYPASSRLS`, e não tenha privilégios de gravação ou criação de esquema.
1. Habilite e force o RLS em todas as tabelas pertencentes a locatários, incluindo embeddings
   e itens de linha. As chaves estrangeiras compostas incluem a chave do locatário.
1. Use políticas SELECT com uma configuração de loja ausente que falhe de forma segura/e vazia.
1. Abra uma transação somente leitura antes de definir o contexto com
   `set_config('app.store_id', $1, true)`.
1. Vincule cada valor de consulta. Exponha operações nomeadas, não SQL do chamador nem identificadores arbitrários de
   tabela/ou coluna.
1. Limite o intervalo de datas, a quantidade de resultados, o tamanho do pool e o tempo de execução.

Uma configuração personalizada do PostgreSQL **não é um mecanismo de autenticação**. Qualquer pessoa com acesso
ao login do banco de dados talvez consiga defini-la. O aplicativo deve manter sua
credencial do banco de dados privada, rejeitar lojas não autorizadas e não expor nenhuma rota SQL arbitrária. Para uma proteção mais forte contra um aplicativo comprometido, use
credenciais separadas por locatário,
bancos de dados/ou um mapeamento de identidade imposto pelo banco de dados.

`FORCE ROW LEVEL SECURITY` não restringe superusuários nem `BYPASSRLS` funções.
O provisionamento e a ingestão usam autoridade de operador separada. Nunca coloque essas credenciais na configuração do host MCP. O exemplo lê apenas nomes sintéticos de clientes; a inclusão de informações de identificação pessoal exige uma revisão da classificação e retenção de dados.
O
provisionamento

## Projete um limite de autorização HTTP remoto

O principal local não é suficiente para o Azure Container Apps ou um servidor HTTP compartilhado. O OAuth delega acesso usando tokens; um
emissor **cria um token e** sua
audiência **identifica o destinatário pretendido. A Prova de Posse da Chave para Troca de Código** (Proof Key for Code Exchange)
PKCE (vincula um código de autorização ao cliente que o solicitou.) A falsificação de solicitação entre sites
(Cross-Site Request Forgery) (CSRF) engana um navegador para que faça uma solicitação indesejada; a
falsificação de solicitação do lado do servidor (SSRF) engana um servidor para que busque um
destino indesejado. O rebinding de DNS altera os resultados da resolução de nomes para redirecionar uma
solicitação para um endereço não pretendido. A Segurança da Camada de Transporte (TLS) protege
o tráfego de rede. Implemente estes controles antes de expor um endpoint:

| Área | Projeto obrigatório |
| --- | --- |
| Descoberta de recurso protegido | Publique metadados RFC 9728 e um desafio `WWW-Authenticate` útil; os clientes descobrem metadados confiáveis do servidor de autorização via RFC 8414 ou descoberta do OpenID Connect. |
| Fluxo de código de autorização | Use OAuth 2.1, PKCE com S256, correspondência exata de URI de redirecionamento, proteção contra CSRF e estado de uso único e curta duração. |
| Indicadores de recurso | Inclua RFC 8707 `resource` tanto nas solicitações de autorização quanto nas de token, identificando o URI canônico do servidor MCP. |
| Verificação de token | Em cada solicitação, valide a assinatura,/o algoritmo, o emissor confiável, a audiência do servidor MCP, a expiração,/o momento de início da validade e os escopos específicos da operação; mapeie a identidade verificada para as lojas no lado do servidor. |
| Validação da resposta do emissor | Registre o emissor esperado validado com a solicitação PKCE. Compare qualquer `iss` presente exatamente, inclusive em respostas de erro, antes de enviar o código a um endpoint de token. Rejeite a ausência de `iss` se os metadados anunciarem `authorization_response_iss_parameter_supported=true`; se não for anunciado e estiver ausente, a especificação permite prosseguir. Não normalize a string do emissor. |
| Registro de cliente | Prefira Documentos de Metadados de ID de Cliente ((CIMD)) ou pré-registro, conforme o suporte. O Registro Dinâmico de Clientes está obsoleto e não é o padrão do novo exemplo. Trate os metadados obtidos como não confiáveis e proteja-se contra SSRF e rebinding de DNS. |
| Credenciais para serviços downstream | Nunca repasse o token de acesso MCP do cliente ao PostgreSQL ou ao Foundry. Obtenha um token downstream separado e com escopo apropriado,/ou uma credencial. |
| Limite de rede | Use TLS, valide Host e Origin com listas de permissões explícitas, rejeite origens inválidas, proteja a resolução de DNS e mantenha os listeners locais em loopback. A ausência de Origin não é autenticação. |
| Consentimento e escopo | Solicite o menor privilégio e aumente-o somente para a operação atual. Um proxy precisa do consentimento do usuário por cliente antes da autorização de terceiros. |

Use o suporte atual do SDK para HTTP Streamable sem estado e clientes do protocolo atual. Solicitações HTTP brutas exigem cabeçalhos de roteamento correspondentes
de cliente. Solicitações HTTP brutas exigem cabeçalhos de roteamento correspondentes (`Mcp-Method`,
e `Mcp-Name` para operações nomeadas), metadados de versão e Authorization em
cada solicitação. Não reintroduza um handshake, um ID de sessão, um endpoint SSE legado
ou uma configuração persistente `logging/setLevel` .

Esta lição descreve o limite remoto; o aplicativo não inclui um verificador de token
nem um endpoint na nuvem. Teste a interoperabilidade entre o servidor de autorização, o gateway e o Entra
em uma implantação real, incluindo testes negativos.

## Audite e valide

Mantenha eventos de auditoria do operador para recusas de autorização, resultado da ferramenta, duração
e um identificador de correlação não sensível. Restrinja o acesso e o período de retenção.
Não registre tokens de portador, strings de conexão, argumentos completos, embeddings de produtos
ou dados de clientes. Uma mensagem de log é uma evidência para investigação,
não uma prova de que o acesso foi negado pelo PostgreSQL.

Execute os [testes offline](../solution/README.md#run-without-external-services)
para lojas negadas e cancelamento do MRTR. Execute o
[teste com banco de dados ao vivo](../solution/README.md#verify-real-postgresql-isolation)
para verificar RLS real, reutilização do pool, rollback e privilégios somente leitura. Mocks testam apenas o contrato do aplicativo; testes de análise de SQL verificam apenas a sintaxe.
Os

## Exercite

Crie uma tabela de ameaças com um chamador de ferramenta não confiável, um host comprometido, uma descrição maliciosa de produto, uma credencial de banco de dados vazada e uma função de operador atribuída incorretamente.
Para cada ameaça, identifique prevenção, detecção, risco residual e responsável.
Para autorização remota, acrescente planos de testes negativos para audiência incorreta, token expirado, emissor incorreto,

presente, mas incompatível,
token, emissor incorreto, presente, mas incompatível `iss`, ausência de `iss`,
Origin não confiável, acesso à loja revogado e reutilização de identificador entre locatários. Registre
a falha de protocolo HTTP/esperada e confirme que nenhuma chamada downstream ocorreu.

Verifique sua tabela de ameaças: uma credencial de banco de dados de execução vazada é um risco residual
porque uma configuração do banco de dados, por si só, não autentica uma loja. Uma chamada
de ferramenta negada não deve chegar ao repositório nem ao provedor.

Em caso de incidente, restrinja o acesso, preserve evidências sanitizadas, revogue as credenciais afetadas
e os identificadores/pelo processo aprovado, verifique os limites entre locatários
e siga a [política de segurança](../../SECURITY.md). Não publique
detalhes de vulnerabilidades ainda não divulgadas.

## O que você aprendeu

A autenticação estabelece quem está chamando; a autorização limita as operações;
o RLS oferece um controle adicional no banco de dados.
[Anterior: arquitetura](../01-Architecture/README.md) |
[Próximo: configuração do ambiente](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->