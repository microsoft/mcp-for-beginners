# Proteja uma aplicação MCP avançada

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos em Python usam **3.13.17** e `mcp` **2.3.0**. O exemplo protegido em Java
usa Java **25.0.5.1+2**, Spring AI **2.1.0**, e o MCP Java SDK **2.2.0**.
Consulte [as versões fixadas do Python](../../../../05-AdvancedTopics/requirements.txt) e
[o exemplo de OAuth](../mcp-oauth2-demo/README.md) para ver a configuração completa.

**Etapa 5 · Avançado · Estimativa: 60–120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua primeiro [o Módulo 02 sobre segurança](../../02-Security/README.md),
[autenticação simples](../../03-GettingStarted/11-simple-auth/README.md),
e as [lições sobre OAuth](../mcp-oauth2-demo/README.md) e
[Entra ID](../mcp-security-entra/README.md) na Etapa 3.

Uma decisão de autorização determina se uma pessoa autenticada pode realizar
uma operação. O consentimento registra a permissão de uma pessoa; ele não substitui
a verificação de autorização no servidor. A falsificação de solicitação do lado do servidor (SSRF) ocorre
quando um invasor faz com que um servidor acesse um destino de rede não pretendido.
A falsificação de solicitação entre sites (CSRF) induz um navegador a enviar uma
solicitação indesejada usando as credenciais existentes de uma pessoa.
Uma solicitação com várias idas e voltas (MRTR) permite que um servidor solicite dados antes que o cliente
tente novamente a operação com uma resposta.

## Objetivos de aprendizagem

- Diferencie autenticação, autorização, consentimento e segurança de modelos.
- Aplique os requisitos atuais de descoberta OAuth e de tokens vinculados a recursos.
- Evite comportamento de agente confuso, repasse de tokens, SSRF e uso indevido de identificadores.
- Limite a execução de ferramentas e trate as instruções recuperadas como dados não confiáveis.
- Planeje o monitoramento operacional e os controles da cadeia de suprimentos sem exagerar a cobertura.

## Identifique os limites de confiança

Um host MCP contém componentes cliente que se comunicam com servidores. Um modelo pode
sugerir uma chamada de ferramenta, mas o host e o servidor continuam responsáveis pelas políticas.
Descrições de ferramentas, prompts e anotações de saída não são autorizações.
Autentique quem faz a chamada, verifique as permissões da operação, valide os
argumentos, obtenha o consentimento necessário e só então execute a operação.

No stdio, o host inicia um processo local e fornece credenciais por meio
do ambiente ou de um mecanismo de segredos. Fluxos OAuth HTTP não são o mecanismo de autenticação
do stdio. Um processo local ainda precisa de isolamento do sistema de arquivos,
privilégios mínimos e uma configuração de inicialização revisada.

## Lista de verificação de autorização HTTP

Use a
[especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
normativa, além das
[práticas recomendadas de segurança](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Limite | Comportamento de implementação obrigatório |
| --- | --- |
| Descoberta de recursos | Metadados RFC 9728 e um desafio 401 público |
| Descoberta do emissor | Valide os metadados RFC 8414/do emissor do OpenID Connect |
| Fluxo do navegador | PKCE S256, state e URIs de redirecionamento registrados exatos |
| Direcionamento do token | RFC 8707 `resource` para o recurso MCP canônico |
| Resposta de autorização | Vincule o emissor esperado; valide o suporte `iss` |
| anunciado `iss` disponível | Rejeite a ausência de `iss` quando o suporte for anunciado |
| Validação do token | Assinatura, emissor, público, expiração, escopos ou funções |
| Armazenamento de credenciais | Isole as credenciais por emissor do servidor de autorização |
| Registro do cliente | CIMD ou pré-registro; DCR está obsoleto |

Use o fluxo de código de autorização com PKCE S256 para clientes interativos. Envie
RFC 8707 `resource` nas solicitações de autorização e de token. Registre o
emissor esperado com a transação PKCE e compare qualquer emissor presente na resposta
`iss` por correspondência exata de strings antes de resgatar o código. Se os metadados definirem
`authorization_response_iss_parameter_supported: true`, rejeite a ausência de
`iss` também. Valide o token e as permissões específicas da operação em cada
solicitação ao recurso, não apenas durante a descoberta.

Prefira os Documentos de Metadados de ID do Cliente (CIMD) quando houver suporte, ou
o pré-registro. Não reutilize as credenciais do cliente após uma alteração de emissor.

O CIMD não torna seguros metadados HTTPS arbitrários. Limite o tamanho e o tempo de busca,
valide redirecionamentos, resolva e revalide os endereços de destino e bloqueie
destinos privados, de loopback, de link-local e de metadados de nuvem, a menos que sejam explicitamente
autorizados por uma política separada de desenvolvimento local. Aplique os mesmos controles de SSRF
aos metadados de recursos, aos metadados de emissores e às buscas de URLs acionadas por ferramentas.

Clientes públicos não podem manter um segredo de cliente em sigilo. Clientes confidenciais devem proteger
suas credenciais, de preferência por meio de identidade gerenciada ou de um repositório seguro de
credenciais. Não use a capacidade de um modelo de repetir um segredo como autenticação.

## Não repasse tokens

O servidor MCP deve rejeitar tokens que não tenham sido emitidos para o público do próprio recurso.
Não aceite um token destinado ao Microsoft Graph ou ao Foundry e o encaminhe
sem alterações. Obtenha uma credencial separada para o serviço subsequente por meio de uma troca
explicitamente autorizada, de um fluxo delegado ou de uma identidade de carga de trabalho. Imponha tanto a
autorização da operação MCP quanto a autorização da API subsequente.

Ao atuar como proxy OAuth, obtenha **o consentimento de cada cliente antes** de iniciar
o fluxo upstream. Vincule o consentimento à pessoa, ao ID do cliente, aos escopos e à URI de redirecionamento exata. O cookie de consentimento existente de um provedor upstream não autoriza
um cliente MCP recém-registrado. Use proteção contra CSRF, state de uso único, cookies
seguros e controles contra incorporação em quadros para o consentimento no navegador.
Use proteção contra CSRF, state de uso único, cookies seguros e controles contra incorporação em quadros para o consentimento no navegador.

## Sem estado não significa sem permissões

Não há uma sessão de protocolo nem uma negociação de inicialização no núcleo atual.
Cada solicitação inclui a versão e os recursos em `_meta`; o roteamento HTTP usa
`Mcp-Method` e `Mcp-Name` quando necessário. Esses campos são metadados não confiáveis,
não identidade. Nunca autorize com base no nome do cliente, em um ID de conexão ou em uma
sessão lembrada.

O [exemplo de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) demonstra explicitamente
identificadores emitidos pelo servidor, com expiração, revogação e verificações de propriedade. A vinculação ao usuário do sistema operacional
serve apenas para stdio local. Um servidor remoto deve vincular os identificadores à
entidade principal validada e reautorizar cada uso com um repositório compartilhado. A resistência a adivinhações
por si só não é autorização.

MRTR `requestState` é controlado pelo invasor quando retornado pelo cliente.
Proteja o estado que afeta a lógica de negócios vinculando-o à integridade, à entidade principal, à operação,
aos parâmetros e à expiração. Implemente no servidor a garantia de uso único para
ações únicas. Não interprete a solicitação de informações em formulário como substituta da
autenticação ou da aprovação de um efeito colateral.

## Controles de transporte local

O [servidor de teste HTTP](../../../../05-AdvancedTopics/samples/http_server.py) é vinculado a `127.0.0.1`
e habilita listas de permissões explícitas de Host e Origin. Ele expõe apenas operações aritméticas
e não é **um** endpoint de produção protegido. As verificações de loopback e Origin
mitigam o rebinding de DNS; não substituem a autenticação.

Use a [saudação OAuth](../mcp-oauth2-demo/README.md) para o fluxo local protegido de
máquina para máquina. Os testes exercitam a emissão real de tokens, a rejeição de recursos incorretos,
as verificações de emissor e público e as chamadas de ferramentas do SDK oficial.
Ele não é um servidor de autorização de produção nem uma implementação de login no navegador.

## Segurança de modelos e ferramentas

Trate trechos de pesquisa, documentos, saídas de ferramentas e argumentos de agentes como
dados não confiáveis. Mantenha as instruções separadas, preserve a procedência, permita apenas
ferramentas e destinos aprovados e exija aprovação explícita para ações sensíveis.
Limite o tamanho da entrada e da saída, a simultaneidade, o tempo de execução e o custo do provedor.
Use isolamento de processos/em contêineres para cargas de trabalho executáveis; não exponha um
shell irrestrito ou uma ferramenta de gravação de arquivos como exemplo para iniciantes.

O Microsoft Prompt Shields e o Azure AI Content Safety podem acrescentar sinais
de detecção; eles não são prova contra injeção de prompt nem constituem um
limite de autorização. Teste falsos positivos, falsos negativos, indisponibilidades e requisitos de retenção de dados
antes de habilitá-los. Não se afirma aqui que haja integração ativa com o Content Safety.
Não se afirma aqui que haja integração ativa com o Content Safety.

## Monitoramento e cadeia de suprimentos

Grave os logs do stdio em stderr e use OpenTelemetry ou o pipeline de telemetria aprovado
para implantações. Remova tokens, chaves de API em strings de consulta, conteúdo pessoal
e exceções brutas de provedores. Registre nomes de operações, códigos de status seguros,
durações, identificadores de correlação e decisões de política. Restrinja
o acesso à telemetria e defina a retenção deliberadamente.

Fixe as versões das dependências, revise as versões upstream, execute a análise nativa de dependências
e mantenha arquivos de lock testados quando o ecossistema os utilizar. Um teste de unidade aprovado
não comprova a cobertura de uma análise de dependências. Analise as descobertas de segurança
relatadas usando o processo de segurança privado do repositório.

## Exercícios e evidências

No diretório `05-AdvancedTopics`execute:

```powershell
python -m pytest tests -q
```

Inspecione os testes específicos para identificadores de proprietário incorreto/e expirados, Host e
Origin inválidos, erros de versão de protocolo, falhas do provedor e aprovação explícita do Foundry.
Execute os testes separados do exemplo Java no diretório dele, conforme documentado.
Essas são verificações de comportamento, não um teste de penetração nem uma certificação de segurança.
Essas verificações não exercitam o Entra ativo, OAuth externo, implantação do Azure nem
chamadas a serviços de segurança; isso requer recursos e credenciais configurados.

## Verificação e resumo

Um token OAuth para outra API basta para chamar este recurso MCP? Não.
Valide o público pretendido do token e a permissão para cada operação.
Metadados de descoberta e um identificador fornecido pelo cliente não comprovam a identidade.

## Próximos passos

**Anterior:** [escalabilidade](../mcp-scaling/README.md) ·
**Próximo:** [pesquisa na web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->