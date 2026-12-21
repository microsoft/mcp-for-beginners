# Quem emitiu este token e para quem ele foi emitido?

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Todo token de acesso responde a duas perguntas: quem o emitiu e para quem ele foi emitido. Neste
laboratório, você executa lado a lado três maneiras de obter um token para um servidor MCP,
usando fixtures locais. Depois, você lê o emissor (`iss`), o sujeito
(`sub`)e o público (`aud`)de cada token e observa os servidores rejeitarem tokens que
respondem incorretamente a qualquer uma das perguntas.

Imagine um prédio comercial. Um **crachá de visitante** é uma delegação de usuário: a recepção
o imprime para um convidado, para um andar, depois que o convidado faz login. Um **passe de
veículo de entrega** é o fluxo de credenciais do cliente: permite a entrada de um veículo, mas não há ninguém por trás
dele, então não pode abrir o escritório de ninguém. Um **crachá de funcionário** emitido pela matriz
é a Autorização Gerenciada pela Empresa (EMA): a matriz atesta a identidade do
funcionário, e a recepção local troca essa carta por um crachá de andar. Ninguém
usa a carta da matriz para abrir uma porta diretamente.

O laboratório aborda duas extensões de autorização estáveis, uma mudança na forma como os clientes
encontram metadados e as verificações que impedem o uso indevido de tokens:

- [Autorização Gerenciada pela Empresa](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, estável)
- [Credenciais do Cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, estável)
- [Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  para emissores com um caminho (SEP-2351)
- [Tokens de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  que um servidor de autorização pode optar por não emitir (SEP-2207)
- Verificações do emissor na resposta de autorização
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), e credenciais do cliente
  armazenadas por emissor

> [!IMPORTANT]
> Tudo aqui é uma fixture didática. O provedor de identidade, os servidores de
> autorização e os servidores MCP são objetos Python que assinam tokens com chaves ES256
> temporárias e um relógio fixo. As solicitações nunca saem do processo. Não copie as
> fixtures para produção. Use seu provedor de identidade e o SDK MCP.

## Objetivos de aprendizagem

- Desenhar os três fluxos: delegação de usuário com código de autorização e PKCE,
  de máquina para máquina (M2M) com a extensão de credenciais do cliente e a
  troca de uma declaração de identidade por um token de acesso.
- Identificar o emissor, o sujeito e o público de cada token em cada fluxo e
  explicar por que o token de ID, o ID-JAG e o token de acesso têm três
  públicos diferentes.
- Diferenciar uma identidade de serviço de um usuário delegado por meio do provedor de
  identidade empresarial (IdP).
- Detectar quando um servidor de autorização não anuncia uma extensão e recorrer
  ao fluxo principal ou falhar de forma adequada.
- Montar as URLs de metadados para um emissor com um caminho, na ordem exigida pelo MCP.
- Lidar com um servidor de autorização que opta por não emitir um token de atualização,
  sem solicitar mais acesso.
- Distinguir as três verificações de emissor: emissor dos metadados, emissor da resposta de autorização
  e emissor do token de acesso.
- Manter as credenciais do cliente associadas ao emissor do servidor de autorização e registrar na
  ordem recomendada.

## Pré-requisitos

Leia as seções sobre OAuth de [Segurança do MCP](../../02-Security/README.md). A
[lição sobre Entra ID](../mcp-security-entra/README.md) e a
[demonstração de OAuth 2.0](../mcp-oauth2-demo/README.md) mostram um tenant real e um servidor de autorização Spring.
Este laboratório não precisa de nenhum dos dois.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nenhum; TypeScript `6.0.3` para a compilação | [Solução em TypeScript](solution/typescript/README.md) |
| HTTP | Qualquer visualizador de Markdown | Nenhum | [Transcrições](#run-the-lab) |

Não são necessários recursos de nuvem, contas ou acesso à rede. A versão em TypeScript
executa o contrato principal com os mesmos emissores locais. Ela não repete
todos os testes em Python; consulte o README.

Reserve de 60 a 90 minutos.

## Conheça as partes envolvidas

| Parte | Identificador | Função |
| --- | --- | --- |
| IdP empresarial | `https://idp.example.com` | Autentica usuários e emite tokens de ID e ID-JAG |
| Servidor de autorização MCP, tenant 1 | `https://auth.example.com/tenant1` | Emite tokens de acesso para os dois servidores MCP. Seu emissor tem um caminho. |
| Servidor de autorização MCP, tenant 2 | `https://auth.example.com/tenant2` | Usado somente quando o servidor de notas é movido |
| Servidor MCP A | `https://mcp.example.com/notes` | Ferramentas de notas: `list_my_notes`, `create_note`, `index_stats` |
| Servidor MCP B | `https://mcp.example.com/reports` | Ferramenta de relatórios: `nightly_summary` |
| Usuários | `00u-alice` (finanças), `00u-bob` (vendas) | A política empresarial permite leitura e gravação para finanças e somente leitura para vendas |

Os clientes são `notes-desktop` (um aplicativo para computador no qual um usuário faz login),
`notes-agent` (um agente de IA cuja identidade é atestada pelo IdP empresarial), e dois serviços
sem usuário: `notes-indexer` e `nightly-report-bot`.

## Três maneiras de obter um token de acesso

### Delegação de usuário com código de autorização e PKCE

Este é o fluxo principal do MCP. Alice usa um aplicativo para computador. O aplicativo envia o navegador dela
ao servidor de autorização MCP com um desafio PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) e um `resource`
parâmetro ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) que identifica o
servidor MCP. O token de acesso retornado diz respeito a Alice e é destinado àquele único
servidor.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Quando `create_note` retorna `403 insufficient_scope`, o aplicativo executa o
[fluxo de elevação de acesso](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
e solicita a união do que havia solicitado antes com o que o desafio
especifica (SEP-2350). Veja a [transcrição 01](transcripts/01-user-delegation.md).

### De máquina para máquina com a extensão de credenciais do cliente

Uma tarefa noturna não tem usuário. Ela comprova sua própria identidade com uma declaração de cliente
assinada ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) e usa a
concessão `client_credentials` . Não há navegador nem tela de consentimento.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Veja a [transcrição 02](transcripts/02-client-credentials.md). Ela também mostra
`notes-indexer`, um segundo serviço que se autentica com um segredo do cliente.

### Autorização gerenciada pela empresa

Alice já fez login em um agente de IA usando o IdP da empresa, então o agente
tem o token de ID dela. O agente pede ao IdP que troque esse token de ID por uma
concessão JWT de autorização por declaração de identidade (ID-JAG) usando a troca de tokens
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Em seguida, apresenta
o ID-JAG ao servidor de autorização MCP com a concessão de portador JWT. Alice não vê
nenhuma tela de consentimento, e a política do IdP determina o que o agente pode fazer.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Veja a [transcrição 03](transcripts/03-enterprise-managed-authorization.md). Sua
última solicitação envia o ID-JAG diretamente ao servidor MCP, que o rejeita.

## Leia o emissor e o público de cada token

### Emissores e públicos na troca de ID-JAG

Três tokens, dois emissores, três públicos. Cada token só é válido na
próxima etapa. Os rótulos são os valores reais das declarações na fixture, e um teste
os compara com os tokens transmitidos.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- O **token de ID**'tem como público o cliente SSO (`notes-agent-sso`). Ele comprova que
  Alice fez login no agente. Não serve para nenhum outro lugar.
- O **ID-JAG**'tem como público o emissor do servidor de autorização MCP. A
  especificação EMA determina que a troca de tokens `audience` "**DEVE** ser o identificador do emissor
  do Servidor de Autorização de Recursos", e que o `resource`, se definido,
  "**DEVE** ser o Identificador de Recurso do Servidor MCP"
  ([seção 4 da EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- O **token de acesso**'tem como público o servidor MCP. O servidor de autorização
  "**DEVE**" restringi-lo "ao Servidor MCP identificado pela declaração `resource` no
  ID-JAG" (seção 5.1 da EMA).

O servidor MCP aceita somente `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) do próprio servidor de
autorização, tendo a si mesmo como público. Por isso, nunca aceita
um ID-JAG, embora Alice seja o sujeito de ambos.

### Emissores e públicos no contrato de credenciais do cliente

Em M2M, o cliente emite sua própria declaração e não há usuário envolvido.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

A extensão de credenciais do cliente determina que o `iss` e o `sub` da declaração sejam o
ID do cliente, e que o `aud` seja o identificador do emissor do servidor de autorização "como
único valor", não a URL do endpoint de token
([Credenciais do Cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
A fixture rejeita uma declaração endereçada ao endpoint de token e também
rejeita uma declaração reproduzida.

### Todos os tokens do laboratório

| Token | Emissor (`iss`) | Sujeito (`sub`) | Público (`aud`) | Atua em nome de | Verificado por |
| --- | --- | --- | --- | --- | --- |
| Token de acesso de delegação de usuário | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, por meio do `notes-desktop` | servidor MCP A |
| Declaração do cliente | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ninguém. Ela comprova a identidade do cliente. | Servidor de autorização MCP |
| Token de acesso de credenciais do cliente | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | O próprio serviço | servidor MCP B |
| Token de ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, fazendo login no agente | O agente |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, por meio do `notes-agent` | servidor de autorização MCP |
| Token de acesso EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, por meio do `notes-agent` | servidor MCP A |

Um token destinado ao servidor B é rejeitado pelo servidor A, assim como um token com os dois
servidores em seu público, um token do tenant 2, um token que identifica o emissor raiz
`https://auth.example.com`e um token expirado. Cada um é
`401 invalid_token`.

## Identidade de serviço versus delegação de usuário

As duas extensões ignoram o navegador, então é fácil confundi-las. A diferença está em
a quem o token se refere. Aqui, `notes-indexer` usa credenciais do cliente e
`notes-agent` usa EMA para acessar o mesmo servidor de notas.

| Pergunta | Credenciais do cliente (identidade de serviço) | Autorização gerenciada pela empresa (delegação de usuário) |
| --- | --- | --- |
| Extensão | `io.modelcontextprotocol/oauth-client-credentials` (Estável) | `io.modelcontextprotocol/enterprise-managed-authorization` (Estável) |
| Quem inicia | Uma tarefa agendada, sem nenhum usuário presente | Alice, por meio de um agente de IA no qual ela fez login |
| Quem atesta a identidade de quem faz a solicitação | O próprio cliente, com um segredo ou uma declaração assinada | O IdP empresarial, com um ID-JAG sobre Alice |
| Concessão no servidor de autorização MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Redirecionamento do navegador | Nenhum | Nenhum. O agente nunca acessa o endpoint de autorização do servidor de autorização MCP. |
| Token de acesso `sub` | `notes-indexer`, o cliente | `00u-alice`, o usuário |
| Token de acesso `client_id` | `notes-indexer` | `notes-agent` |
| Token de acesso `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Quem limita os escopos | A permissão concedida pelo servidor de autorização para aquele cliente (`notes:read`) | Política do IdP para o grupo do usuário e, depois, o servidor de autorização |
| `list_my_notes` (atua em nome de um usuário) | 403 `user_delegation_required` | 200, atuando em nome de `00u-alice` |
| `index_stats` (ferramenta de serviço) | 200, sem usuário: o serviço atua como ele mesmo | 200, atuando em nome de `00u-alice` |
| Token de atualização | Nenhum. Solicite um novo token com as mesmas credenciais. | Nenhum. Obtenha um novo ID-JAG do IdP. |

Um token de credenciais do cliente tem `sub` igual a `client_id`. O servidor de notas
interpreta isso como “nenhum usuário” e recusa ferramentas que atuem em nome de alguém. Essa é uma política do servidor neste laboratório, não uma regra da extensão. Seu servidor decide quais
ferramentas um serviço pode chamar. Nunca permita que um ID de cliente que por acaso corresponda ao
sujeito de um usuário atue como esse usuário; o servidor de autorização neste laboratório se recusa a
registrar esse tipo de cliente.
registrar esse tipo de cliente.

A política funciona da mesma forma por meio do EMA. Bob trabalha em vendas, então o IdP concede a ele
`notes:read` somente. Quando `create_note` solicita `notes:write`, o agente tenta
novamente, o IdP continua permitindo apenas leitura e o agente para com
`403 insufficient_scope` em vez de tentar novamente.

## Negocie a extensão e use uma alternativa quando ela estiver ausente

As extensões são opcionais: “As extensões são opcionais e nunca ficam ativas por padrão”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Cada lado declara o que oferece suporte:

- O cliente lista a extensão em cada
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. As
  transcrições mostram isso em cada `tools/call`.
- Para o EMA, o cliente verifica os metadados do servidor de autorização MCP em busca de
  `urn:ietf:params:oauth:grant-profile:id-jag` em
  `authorization_grant_profiles_supported` (seção 6 do EMA), e os metadados do IdP em busca de
  metadados para `urn:ietf:params:oauth:token-type:id-jag` em
  `identity_chaining_requested_token_types_supported`.
- Para credenciais do cliente, o servidor de autorização lista `client_credentials`
  em `grant_types_supported`. Um servidor MCP também pode anunciar a extensão em
  seus `server/discover` recursos, que a extensão considera opcional, mas
  recomendado.

Quando um dos lados não oferece suporte a uma extensão, “o lado que oferece suporte precisa
usar o comportamento do protocolo principal como alternativa ou rejeitar a solicitação com um
erro apropriado se a extensão for obrigatória”
([Degradação gradual](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
O laboratório testa os dois resultados:

| Situação | O que o cliente faz | Acesso concedido |
| --- | --- | --- |
| O servidor de autorização não anuncia o perfil ID-JAG, e o agente tem uma alternativa | Usa o fluxo de código de autorização principal. Nunca chama o IdP. | O mesmo `notes:read` que teria solicitado |
| O mesmo, mas o agente exige EMA | Gera `ExtensionUnavailable` antes de enviar qualquer solicitação de token | Nada |
| O servidor de autorização não oferece suporte a `client_credentials` | Gera `ExtensionUnavailable`. Nenhuma credencial é enviada. | Nada |
| O servidor MCP não anuncia a extensão de credenciais do cliente | Ainda funciona: os metadados do servidor de autorização determinam | `reports:read` somente |

Usar uma alternativa nunca significa solicitar mais. O cliente alternativo solicita os
escopos indicados pelo servidor MCP, não qualquer coisa que a extensão pudesse permitir. Consulte a
[transcrição 04](transcripts/04-extension-not-advertised.md).

## Descubra os metadados de um emissor com caminho

O emissor do tenant 1 tem um caminho: `https://auth.example.com/tenant1`. Há duas
maneiras de inserir um `/.well-known/` nome em uma URL como essa:

- **Inserção no caminho** coloca o nome conhecido entre o host e o caminho.
- **Anexação ao caminho** adiciona o nome conhecido depois do caminho.

Para URLs de emissor com componentes de caminho, “os clientes **DEVEM** tentar os endpoints na seguinte
ordem de prioridade”
([Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadados do servidor de autorização OAuth 2.0 com inserção no caminho:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Descoberta do OpenID Connect com inserção no caminho:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Descoberta do OpenID Connect com anexação ao caminho:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Para um emissor sem caminho, como o IdP, o cliente tenta
`/.well-known/oauth-authorization-server` e depois
`/.well-known/openid-configuration` na raiz.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

O fixture pode disponibilizar os metadados do tenant 1 em qualquer uma das três URLs. Ele também
disponibiliza um chamariz na raiz do host que indica o emissor `https://auth.example.com`
e oferece um `notes:admin` escopo. O cliente para na primeira `200`, nunca
solicita a URL raiz e recusa qualquer documento cujo `issuer` não seja exatamente
o emissor que consultou. A especificação diz que, se os emissores forem diferentes,
“o cliente **NÃO DEVE** usar os metadados”. O SDK Python do MCP constrói a mesma
lista, e um teste compara as duas. Consulte a
[transcrição 05](transcripts/05-pathful-issuer-discovery.md), em que as duas primeiras
URLs retornam `404`.

## Não conte com um token de atualização

As [regras para tokens de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) dão permissão aos clientes, não uma garantia. Um cliente "**PODE** adicionar
`offline_access` ao parâmetro `scope` quando o servidor de autorização listar
isso em `scopes_supported`, e ele "**NÃO DEVE** presumir que tokens de atualização serão
emitidos; o AS mantém a discricionariedade”. Os servidores MCP "**NÃO DEVEM**" listar
`offline_access` nos metadados dos recursos protegidos.

O tenant 1 lista `offline_access` e a concessão `refresh_token` , mas, neste
cenário, ele opta por não emitir um. Ele concede `notes:read` e descarta
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

O cliente não tenta novamente com escopos adicionais e não envia uma solicitação de atualização
sem ter um token para isso. Quando o token de acesso expira, ele autoriza novamente
exatamente com os escopos solicitados da primeira vez. Consulte a
[transcrição 06](transcripts/06-refresh-token-declined.md).

Duas regras relacionadas valem em todo o laboratório:

- Uma atualização nunca amplia o escopo. Uma solicitação de atualização que pede mais do que a
  concessão original resulta em `invalid_scope`
  ([seção 6 da RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  um token de atualização não pode ser usado com outro recurso, e cada token de atualização rotacionado
  só pode ser usado uma vez. Para obter mais escopos, sempre é necessário solicitar novamente ao usuário.
- Os tokens de acesso EMA não vêm acompanhados de token de atualização. O servidor de autorização
  “NÃO DEVE retornar um token de atualização” para um ID-JAG, e o cliente obtém um novo
  ID-JAG quando o token de acesso expira
  ([seção 4.4.3 do ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Verifique três emissores diferentes

“Emissor” aparece em três verificações distintas, e cada uma impede um ataque diferente
:

| Verificação | Comparação | Com | Regra | Em caso de incompatibilidade |
| --- | --- | --- | --- | --- |
| Emissor dos metadados | `issuer` nos metadados do documento | O emissor usado para construir a URL | [seção 3.3 da RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Não use os metadados |
| Emissor da resposta de autorização | `iss` na resposta de redirecionamento de volta ao seu aplicativo | O emissor para o qual você enviou o usuário | [seção 2.4 da RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Não troque o código e não mostre o erro |
| Emissor do token de acesso | `iss` declaração no token | O próprio servidor de autorização do servidor MCP | [seção 4 da RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

A segunda verificação impede um ataque de confusão, no qual um servidor de autorização malicioso
engana seu aplicativo para que ele lhe envie o código de outro servidor. Os clientes MCP "**DEVEM**
aplicar a validação da seção 2.4 da RFC 9207 antes de transmitir o
código de autorização para qualquer endpoint de token” e comparar usando uma comparação simples de strings,
sem ignorar diferenças entre maiúsculas e minúsculas nem normalizar barras finais
([Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` na resposta | Ação do cliente |
| --- | --- | --- |
| `true` | Presente | Comparar com o emissor registrado |
| `true` | Ausente | Rejeitar a resposta |
| `false` ou ausente | Presente | Comparar com o emissor registrado |
| `false` ou ausente | Ausente | Continuar |

Os testes do laboratório executam cada linha dessa tabela em relação ao
`validate_authorization_response_iss`SDK Python do MCP e verificam que uma incompatibilidade interrompe o
cliente antes de qualquer solicitação de token. O exemplo em TypeScript em
[Segurança do MCP](../../02-Security/samples/cimd-dcr-auth/README.md) tem as mesmas
verificações em
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“a incompatibilidade do emissor deve interromper o processo antes da troca do token”.

> [!WARNING]
> O sujeito de um token não informa quem o emitiu. O ID-JAG e o token de acesso
> são ambos referentes a `00u-alice`. Sempre verifique `iss`, `aud`, e `typ`
> em conjunto, e confie apenas nos emissores que você configurou.

## Registre uma vez por servidor de autorização

Os clientes que oferecem suporte a todas as opções "**DEVEM**" registrar nesta ordem
([Registro do cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Informações de cliente pré-registradas para esse servidor de autorização.
2. Um documento de metadados de ID de cliente (CIMD), quando o servidor de autorização define
   `client_id_metadata_document_supported`.
3. Registro dinâmico de clientes (DCR), que está obsoleto e é mantido para
   compatibilidade com versões anteriores.
4. Pergunte ao usuário.

As credenciais pertencem ao servidor de autorização que as emitiu. Os clientes
"**DEVEM** associar essas credenciais ao servidor de autorização específico
que as emitiu, usando como chave o `issuer` identificador do servidor de autorização”, e
"**NÃO DEVEM** reutilizar credenciais de cliente de outro servidor de autorização”
(mesma página, Associação ao servidor de autorização).

Na [transcrição 07](transcripts/07-client-registration.md), o servidor de notas
muda do tenant 1 para o tenant 2. Três clientes de desktop têm `notes-desktop`,
emitidos pelo tenant 1, então nenhum os envia ao tenant 2:

- O cliente CIMD usa seu ID de cliente HTTPS, que funciona em qualquer servidor de autorização
  com suporte a CIMD. Ele nunca chama o endpoint de registro.
- Um cliente DCR que omite `application_type` é rejeitado, porque o OIDC
  considera isso `web` e um aplicativo `web` não pode usar uma URI de redirecionamento de loopback. Os clientes DCR
  clientes "**DEVEM** especificar um `application_type`".
- Um cliente DCR que envia `application_type: "native"` é aprovado e armazena o
  novo ID de cliente sob o emissor do tenant 2.

O DCR também não pode criar uma identidade de serviço. O servidor de autorização neste
laboratório registra apenas clientes públicos com as concessões `authorization_code` e
`refresh_token` , e um documento CIMD não pode conceder a si mesmo
`client_credentials`.

## Envie metadados de solicitação que o servidor possa verificar

Cada solicitação MCP nas transcrições inclui `Mcp-Method` e `Mcp-Name`
cabeçalhos junto com o corpo JSON-RPC
([HTTP com fluxo](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
O servidor MCP do fixture verifica o token e, em seguida, rejeita uma solicitação cujos cabeçalhos
discordem do corpo, com HTTP `400` e erro JSON-RPC `-32020`, antes de
executar qualquer ferramenta. O
cliente também envia a versão do protocolo e as informações do cliente em `_meta` cada
solicitação, porque nenhuma sessão as mantém.

## Execute o laboratório

Siga a [solução em Python](solution/python/README.md) para configurar e, em seguida, execute a
demonstração a partir de `solution/python`:

```powershell
python -W error demo.py
```

A demonstração executa oito cenários e imprime um relatório JSON. As transcrições HTTP
incluídas no repositório mostram as mesmas solicitações na rede:

| Transcrição | O que observar |
| --- | --- |
| [01 Delegação do usuário](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` na resposta de redirecionamento, elevação de privilégio para `notes:read notes:write` |
| [02 Credenciais do cliente](transcripts/02-client-credentials.md) | Asserção do cliente, `sub` é igual a `client_id`, `403 user_delegation_required` |
| [03 Autorização gerenciada pela empresa](transcripts/03-enterprise-managed-authorization.md) | Troca de token `audience`, concessão JWT bearer, ID-JAG rejeitado pelo servidor MCP |
| [04 Extensão não anunciada](transcripts/04-extension-not-advertised.md) | Nenhuma solicitação ao IdP; alternativa pelo fluxo de código de autorização |
| [05 Descoberta de emissor com caminho](transcripts/05-pathful-issuer-discovery.md) | Duas `404` respostas; em seguida, metadados na terceira URL |
| [06 Token de atualização recusado](transcripts/06-refresh-token-declined.md) | `offline_access` solicitado, `notes:read` concedido, reautorização |
| [07 Registro do cliente](transcripts/07-client-registration.md) | CIMD, uma solicitação DCR rejeitada e, em seguida, `application_type` `native` |

### Resultado esperado

O relatório está resumido aqui: algumas chaves foram omitidas, e cada valor exibido
corresponde exatamente à demonstração. Um teste verifica este bloco em relação a `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Verificar o comportamento

De `solution/python`, execute:

```powershell
python -W error -m pytest -q
```

Esperam-se 33 testes aprovados. Cada teste termina com uma auditoria que lê o registro de solicitações,
verifica cada token emitido ou aceito e o compara com
os limites definidos na configuração: os escopos definidos por cada servidor MCP, a permissão de cada
serviço e a política do IdP de cada grupo. Uma atualização também é verificada
em relação à concessão de origem. Assim, nenhum teste pode ser aprovado enquanto algum fluxo amplia silenciosamente
o acesso, e um metateste comprova que a auditoria detecta cada tipo de ampliação.

| Critério | Teste |
| --- | --- |
| Emissores e públicos no diagrama de troca ID-JAG correspondem a tokens reais | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Emissores e públicos no diagrama do contrato de credenciais do cliente correspondem a tokens reais | `test_c1_client_credentials_contract_issuers_and_audiences` |
| A tabela de identidade do serviço versus delegação do usuário corresponde aos fixtures | `test_c2_service_identity_versus_user_delegation_table` |
| Somente metadados locais, com sockets desativados | `test_c3_all_metadata_comes_from_local_fixtures` |
| Emissor com caminho: inserção e, em seguida, acréscimo, na ordem SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| O servidor de autorização recusa um token de atualização, e o cliente se reautoriza com os mesmos escopos | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegação de usuário com PKCE e `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Três públicos distintos, e o servidor MCP nunca aceita um ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Um token com público incorreto é rejeitado | `test_wrong_audience_token_rejected` |
| Alternativa quando EMA não é anunciada | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Credenciais do cliente não são compatíveis | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` a incompatibilidade é rejeitada antes da solicitação do token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Três verificações distintas do emissor | `test_three_issuer_checks_are_distinct` |
| Uma atualização nunca amplia o escopo | `test_refresh_never_broadens_scope` |
| EMA renova com um novo ID-JAG, não com um token de atualização | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| O servidor de autorização rejeita ID-JAGs inválidos: `aud`, `resource`, `client_id`, `typ`incorreto, ou chave de assinatura, expirado, sem assunto ou com escopo além do ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| O IdP aplica a política de grupo e as regras de público na troca de tokens | `test_idp_enforces_policy_on_token_exchange` |
| As credenciais do cliente respeitam a permissão de cada serviço | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Os dois endpoints de token rejeitam vários métodos de autenticação do cliente com HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` e `Mcp-Name` devem corresponder ao corpo | `test_mcp_request_headers_must_match_body` |
| Credenciais vinculadas ao emissor | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ordem de registro, CIMD e DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Os provedores do SDK Python para MCP funcionam com os fixtures | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| A auditoria detecta a ampliação | `test_audit_detects_each_kind_of_broadening` |
| As transcrições e este README correspondem aos fixtures | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

A [versão em TypeScript](solution/typescript/README.md) executa os testes com a
mesma auditoria. Em `solution/typescript`, execute `npm ci`, `npm run build`, e
`npm test`. Eles abrangem os três públicos, a rejeição de público incorreto, a
alternativa e sua falha adequada, a incompatibilidade `iss` RFC 9207, o token de atualização
recusado, a descoberta com caminho e as credenciais vinculadas ao emissor.

## Experimente com um tenant real

Para repetir o laboratório com um provedor de identidade real, verifique primeiro os metadados
publicados. Procure `authorization_grant_profiles_supported` no servidor de autorização do MCP
no IdP. Se algum deles estiver ausente, o provedor não é compatível com EMA e seu `identity_chaining_requested_token_types_supported`
cliente deve usar a alternativa, como na transcrição 04. Em seguida, compare os tokens decodificados
com a tabela em
Cada token do laboratório [Cada token do laboratório](#every-token-in-the-lab).

> [!NOTE]
> Este laboratório não foi executado com Microsoft Entra ID, Okta ou qualquer outro
> IdP hospedado. Não está verificado se um determinado provedor emite ID-JAGs e com quais declarações.
> **NÃO VERIFICADO** aqui. A [lição sobre Entra ID](../mcp-security-entra/README.md)
> mostra uma configuração funcional de delegação de usuário com um tenant real.

## O que este laboratório não verifica

Estes aspectos estão fora do escopo dos testes executados, e cada um está marcado como **NÃO VERIFICADO**:

- Comportamento de provedores de identidade reais, incluindo Microsoft Entra ID e Okta.
- Rede e TLS reais. Todas as solicitações são chamadas de função em processo.
- Partes do laboratório Python que a versão em TypeScript não reproduz, como
  os testes de provedores do SDK e o registro CIMD e DCR. O README lista esses itens.
- Verificação de lint do Markdown e renderização do Mermaid neste README.
- Conformidade completa do servidor MCP. O servidor fixture responde `tools/call` somente.
  O objeto de recursos dele é o que um resultado de `server/discover` carregaria,
  mas ele não disponibiliza o método `server/discover` método.
- Asserções SAML ou tokens de atualização do IdP como assunto da troca de tokens.
- Gerenciamento de chaves em produção. Os fixtures geram chaves descartáveis na inicialização.

## Relação com outras lições

- [Segurança do MCP](../../02-Security/README.md) apresenta OAuth para MCP e inclui
  o exemplo TypeScript de CIMD e DCR.
- [Entra ID](../mcp-security-entra/README.md) emite tokens de acesso genéricos do Entra
  para delegação de usuário. Não mostra a troca ID-JAG.
- [A demonstração de OAuth 2.0](../mcp-oauth2-demo/README.md) executa um servidor de autorização Spring
  com `client_credentials`. Ela é anterior ao contrato da extensão de credenciais do cliente,
  como o público da asserção do cliente.

## Procedência das fontes

Verificado em 2026-12-03 com base nas páginas publicadas abaixo. As duas extensões de
autorização estão listadas como **Estável** na
[visão geral das extensões](https://modelcontextprotocol.io/extensions/overview).

### Fontes normativas

| Tópico | Fonte | Status |
| --- | --- | --- |
| EMA: troca de tokens `audience` e `resource` (MUST), público do token de acesso (MUST), descoberta por meio de `authorization_grant_profiles_supported` | [Visão geral da EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Especificação da EMA, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) seções 4, 5.1, 6 | SEP-990, Estável |
| Formato ID-JAG, `typ` `oauth-id-jag+jwt`, sem token de atualização (SHOULD NOT), metadados do IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) seções 4.4.1, 4.4.3, 7 | Internet-Draft do IETF |
| Credenciais do cliente: asserção `iss`, `sub`, e `aud` (somente emissor), capacidade do cliente em `_meta`, anúncio opcional do servidor | [Credenciais do cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [especificação, 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Estável |
| As extensões são opcionais; use uma alternativa ou rejeite quando não houver suporte | [Visão geral das extensões](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Atual |
| Ordem de descoberta do emissor com caminho (MUST), emissor exato nos metadados (MUST) | [Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), nenhum token de atualização presumido (MUST NOT), não consta nos metadados do recurso (SHOULD NOT) | [Tokens de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| A solicitação de elevação de privilégio pede a união dos escopos | [Fluxo de autorização para elevação de privilégio](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validação da resposta de autorização `iss` validação (MUST), sem normalização (MUST NOT) | [Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ordem de registro (SHOULD), `application_type` (MUST), credenciais vinculadas ao emissor (MUST) | [Registro do cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR obsoleto |
| A atualização não pode ampliar o escopo | [RFC 6749, seção 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URLs de metadados e correspondência do emissor | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) seções 3.1 e 3.3 | RFC |
| Token de acesso `typ` `at+jwt` e `iss` e `aud` verificações | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) seção 4 | RFC |
| Troca de tokens, concessão JWT bearer e asserções do cliente, PKCE, indicadores de recursos, metadados de recursos protegidos | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Práticas do laboratório, não especificações

- O `user_delegation_required` erro e a regra de que tokens de serviço não podem
  chamar ferramentas de usuário são políticas do servidor deste laboratório.
- A política de grupo do IdP, as permissões de escopo por serviço e a
  decisão do servidor de autorização de descartar `offline_access` são configurações dos fixtures.
- Reautorizar com os mesmos escopos após a recusa de um token de atualização é uma prática segura
  decorrente do MUST NOT acima. A especificação não
  determina o que o cliente faz em seguida.
- Recusar um ID de cliente que corresponda a um assunto de usuário, rejeitar asserções
  repetidas e limitar a validade da asserção a 300 segundos são opções de
  reforço de segurança.
- `X-Fixture-User` simula uma sessão do navegador. Servidores de autorização reais
  usam cookies e uma página de login.

Voltar para [Tópicos avançados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->