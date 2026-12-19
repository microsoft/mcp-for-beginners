# Quem emitiu este token e para quem se destina?

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Todos os tokens de acesso respondem a duas perguntas: quem os emitiu e para quem se destinam. Neste
laboratório, executa lado a lado três formas de obter um token para um servidor MCP,
com exemplos locais. Depois, lê o emissor, (`iss`), o sujeito
(`sub`)e o público-alvo (`aud`)de cada token e observa os servidores rejeitarem tokens que
respondem incorretamente a qualquer uma das perguntas.

Imagina um edifício de escritórios. Um **crachá de visitante** é uma delegação de utilizador: a receção
emite-o para um visitante, para um piso, depois de este iniciar sessão. Uma **carrinha de
entregas** é como as credenciais de cliente: permite a entrada de um veículo, mas não há ninguém ao volante
e, por isso, não pode abrir o escritório de ninguém. Um **crachá de funcionário** emitido pela sede
é a Autorização Gerida pela Empresa (EMA): a sede atesta a identidade do
funcionário, e a receção local troca essa carta por um crachá de acesso a um piso. Ninguém
usa a carta da sede para abrir diretamente uma porta.

O laboratório aborda duas extensões de autorização estáveis, uma alteração à forma como os clientes
descobrem metadados e as verificações que impedem a utilização indevida de tokens:

- [Autorização Gerida pela Empresa](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, estável)
- [Credenciais de Cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, estável)
- [Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  para emissores com um caminho (SEP-2351)
- [Tokens de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  que um servidor de autorização pode optar por não emitir (SEP-2207)
- Verificações do emissor na resposta de autorização
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), e credenciais de cliente
  armazenadas por emissor

> [!IMPORTANT]
> Tudo o que se encontra aqui são exemplos didáticos. O fornecedor de identidade, os servidores de
> autorização e os servidores MCP são objetos Python que assinam tokens com chaves ES256 descartáveis
> e um relógio fixo. Os pedidos nunca saem do processo. Não copies os
> exemplos para produção. Utiliza o teu fornecedor de identidade e o SDK MCP.

## Objetivos de aprendizagem

- Desenhar os três fluxos: delegação de utilizador com código de autorização e PKCE,
  máquina a máquina (M2M) com a extensão de credenciais de cliente e a
  troca de uma asserção de identidade por um token de acesso.
- Identificar o emissor, o sujeito e o público-alvo de cada token em cada fluxo e
  explicar por que motivo o token de ID, o ID-JAG e o token de acesso têm três
  públicos-alvo diferentes.
- Distinguir uma identidade de serviço de um utilizador delegado através do fornecedor de identidade
  empresarial (IdP).
- Detetar quando um servidor de autorização não anuncia uma extensão e recuar para o fluxo
  principal ou falhar corretamente.
- Construir os URLs de metadados para um emissor com um caminho, pela ordem exigida pelo MCP.
- Lidar com um servidor de autorização que opta por não emitir um token de atualização,
  sem pedir mais acesso.
- Distinguir as três verificações do emissor: emissor dos metadados, emissor da resposta de autorização
  e emissor do token de acesso.
- Manter as credenciais de cliente associadas ao emissor do servidor de autorização e registá-las pela
  ordem recomendada.

## Pré-requisitos

Lê as secções sobre OAuth de [segurança do MCP](../../02-Security/README.md). A
[lição sobre o Entra ID](../mcp-security-entra/README.md) e a
[demonstração do OAuth 2.0](../mcp-oauth2-demo/README.md) mostram um inquilino real e um servidor de autorização Spring.
Este laboratório não precisa de nenhum deles.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Nenhum; TypeScript `6.0.3` para a compilação | [Solução em TypeScript](solution/typescript/README.md) |
| HTTP | Qualquer visualizador de Markdown | Nenhum | [Transcrições](#run-the-lab) |

Não são necessários recursos na cloud, contas ou acesso à rede. A versão em TypeScript
executa o contrato principal com os mesmos emissores locais. Não repete
todos os testes de Python; consulta o respetivo README.

Reserva 60 a 90 minutos.

## Conhece as partes envolvidas

| Parte | Identificador | Função |
| --- | --- | --- |
| IdP empresarial | `https://idp.example.com` | Autentica utilizadores e emite tokens de ID e ID-JAG |
| Servidor de autorização MCP, inquilino 1 | `https://auth.example.com/tenant1` | Emite tokens de acesso para ambos os servidores MCP. O emissor tem um caminho. |
| Servidor de autorização MCP, inquilino 2 | `https://auth.example.com/tenant2` | Utilizado apenas quando o servidor de notas é movido |
| Servidor MCP A | `https://mcp.example.com/notes` | Ferramentas de notas: `list_my_notes`, `create_note`, `index_stats` |
| Servidor MCP B | `https://mcp.example.com/reports` | Ferramenta de relatórios: `nightly_summary` |
| Utilizadores | `00u-alice` (finanças), `00u-bob` (vendas) | A política empresarial permite leitura e escrita para finanças e apenas leitura para vendas |

Os clientes são `notes-desktop` (uma aplicação de ambiente de trabalho na qual um utilizador inicia sessão),
`notes-agent` (um agente de IA ao qual o IdP empresarial dá credibilidade), e dois serviços
sem utilizador: `notes-indexer` e `nightly-report-bot`.

## Três formas de obter um token de acesso

### Delegação de utilizador com código de autorização e PKCE

Este é o fluxo principal do MCP. A Alice utiliza uma aplicação de ambiente de trabalho. A aplicação encaminha o navegador dela
para o servidor de autorização MCP com um desafio PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) e um `resource`
parâmetro ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) que identifica o
servidor MCP. O token de acesso devolvido diz respeito à Alice e destina-se apenas a esse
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

Quando `create_note` devolve `403 insufficient_scope`, a aplicação executa o
[fluxo de acesso progressivo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
e pede a união do que tinha pedido anteriormente com o que o desafio
identifica (SEP-2350). Consulta a [transcrição 01](transcripts/01-user-delegation.md).

### Máquina a máquina com a extensão de credenciais de cliente

Uma tarefa noturna não tem utilizador. Prova a sua própria identidade com uma asserção de cliente
assinada ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) e utiliza a
concessão `client_credentials` . Não há navegador nem ecrã de consentimento.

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

Consulta a [transcrição 02](transcripts/02-client-credentials.md). Também mostra
`notes-indexer`, um segundo serviço que se autentica com um segredo de cliente.

### Autorização gerida pela empresa

A Alice já iniciou sessão num agente de IA através do IdP da empresa, pelo que o agente
tem o token de ID dela. O agente pede ao IdP que troque esse token de ID por uma concessão
de autorização JWT de asserção de identidade (ID-JAG) utilizando a troca de tokens
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Depois, apresenta
o ID-JAG ao servidor de autorização MCP com a concessão de portador JWT. A Alice não vê
nenhum ecrã de consentimento, e a política do IdP determina o que o agente pode fazer.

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

Consulta a [transcrição 03](transcripts/03-enterprise-managed-authorization.md). O
último pedido envia o ID-JAG diretamente ao servidor MCP, que o rejeita.

## Lê o emissor e o público-alvo de cada token

### Emissores e públicos-alvo na troca de ID-JAG

Três tokens, dois emissores, três públicos-alvo. Cada token só é válido no
salto seguinte. Os rótulos são os valores reais das declarações do exemplo, e um teste
compara-os com os tokens transmitidos.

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

- O **token de ID**'tem como público-alvo o cliente SSO (`notes-agent-sso`). Prova que
  a Alice iniciou sessão no agente. Não é válido em mais nenhum lado.
- O **ID-JAG**'tem como público-alvo o emissor do servidor de autorização MCP. A especificação EMA
  estipula que a troca de tokens `audience` "**TEM DE** ter como emissor o
  identificador do Servidor de Autorização do Recurso", e o `resource`, se definido,
  "**TEM DE** ser o Identificador do Recurso do Servidor MCP"
  ([secção 4 da EMA](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- O **token de acesso**'tem como público-alvo o servidor MCP. O servidor de autorização
  "**TEM DE**" restringi-lo «ao Servidor MCP identificado pela declaração `resource` de público-alvo
  no ID-JAG» (secção 5.1 da EMA).

O servidor MCP só aceita `at+jwt` tokens
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) do seu próprio servidor de
autorização, tendo-se a si próprio como público-alvo. É por isso que nunca aceita
um ID-JAG, embora a Alice seja o sujeito de ambos.

### Emissores e públicos-alvo no contrato de credenciais de cliente

Em M2M, o cliente emite a sua própria asserção, e não há nenhum utilizador.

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

A extensão de credenciais de cliente estipula que o `iss` e o `sub` da asserção são o
ID do cliente, e que o seu `aud` é o identificador do emissor do servidor de autorização, «como
único valor», e não o URL do ponto final do token
([Credenciais de Cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
O exemplo rejeita uma asserção dirigida ao ponto final do token e também
rejeita uma asserção reproduzida.

### Todos os tokens do laboratório

| Token | Emissor (`iss`) | Sujeito (`sub`) | Público-alvo (`aud`) | Atua em nome de | Verificado por |
| --- | --- | --- | --- | --- | --- |
| Token de acesso de delegação de utilizador | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, através de `notes-desktop` | Servidor MCP A |
| Asserção de cliente | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Ninguém. Prova a identidade do cliente. | Servidor de autorização MCP |
| Token de acesso de credenciais de cliente | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | O próprio serviço | Servidor MCP B |
| Token de ID | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, a iniciar sessão no agente | O agente |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, através de `notes-agent` | Servidor de autorização MCP |
| Token de acesso EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, através de `notes-agent` | Servidor MCP A |

Um token destinado ao servidor B é rejeitado pelo servidor A, tal como um token que tenha ambos os
servidores no público-alvo, um token do inquilino 2, um token que identifique o emissor raiz
`https://auth.example.com`e um token expirado. Todos são
`401 invalid_token`.

## Identidade de serviço versus delegação de utilizador

Ambas as extensões dispensam o navegador, pelo que é fácil confundi-las. A diferença está em
quem é o sujeito do token. Aqui, `notes-indexer` utiliza credenciais de cliente e
`notes-agent` utiliza EMA com o mesmo servidor de notas.

| Pergunta | Credenciais de cliente (identidade de serviço) | Autorização gerida pela empresa (delegação de utilizador) |
| --- | --- | --- |
| Extensão | `io.modelcontextprotocol/oauth-client-credentials` (Estável) | `io.modelcontextprotocol/enterprise-managed-authorization` (Estável) |
| Quem inicia | Uma tarefa agendada, sem nenhum utilizador presente | A Alice, através de um agente de IA em que iniciou sessão |
| Quem atesta a identidade de quem faz o pedido | O próprio cliente, com um segredo ou uma asserção assinada | O IdP empresarial, com um ID-JAG referente à Alice |
| Concessão no servidor de autorização MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Redirecionamento do navegador | Nenhum | Nenhum. O agente nunca visita o ponto final de autorização do servidor de autorização MCP. |
| Token de acesso `sub` | `notes-indexer`, o cliente | `00u-alice`, o utilizador |
| Token de acesso `client_id` | `notes-indexer` | `notes-agent` |
| Token de acesso `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Quem limita os âmbitos | As permissões do servidor de autorização para esse cliente (`notes:read`) | A política do IdP para o grupo do utilizador e, depois, o servidor de autorização |
| `list_my_notes` (atua em nome de um utilizador) | 403 `user_delegation_required` | 200, a atuar em nome de `00u-alice` |
| `index_stats` (ferramenta de serviço) | 200, sem utilizador: o serviço atua por si próprio | 200, atuando em nome de `00u-alice` |
| Token de atualização | Nenhum. Peça um novo token com as mesmas credenciais. | Nenhum. Obtenha um ID-JAG novo junto do IdP. |

Um token de credenciais de cliente tem `sub` igual a `client_id`. O servidor de notas
interpreta isso como «sem utilizador» e recusa ferramentas que atuem em nome de alguém. Esta é uma política do servidor
neste laboratório, não uma regra da extensão. O seu servidor decide que
ferramentas um serviço pode chamar. Nunca permita que um ID de cliente que, por acaso, corresponda ao
sujeito de um utilizador atue como esse utilizador; o servidor de autorização neste laboratório recusa-se a
registar um cliente assim.

A política funciona da mesma forma através de EMA. Bob trabalha nas vendas, por isso o IdP só lhe dá
`notes:read` apenas. Quando `create_note` pede `notes:write`, o agente tenta obter mais permissões,
mas o IdP continua a permitir apenas leitura e o agente termina com
`403 insufficient_scope` em vez de tentar novamente.

## Negociar a extensão e recorrer a uma alternativa quando esta não estiver disponível

As extensões são opcionais: «As extensões são opcionais e nunca estão ativas por predefinição»
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Cada lado indica aquilo que suporta:

- O cliente inclui a extensão em cada pedido
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. As
  transcrições mostram-na em cada `tools/call`.
- Para EMA, o cliente verifica os metadados do servidor de autorização MCP à procura de
  `urn:ietf:params:oauth:grant-profile:id-jag` em
  `authorization_grant_profiles_supported` (na secção 6 de EMA), e os
  metadados do IdP à procura de `urn:ietf:params:oauth:token-type:id-jag` em
  `identity_chaining_requested_token_types_supported`.
- Para credenciais de cliente, o servidor de autorização indica `client_credentials`
  em `grant_types_supported`. Um servidor MCP também pode anunciar a extensão nas
  suas `server/discover` capacidades, algo que a extensão considera opcional, mas
  recomendado.

Quando um dos lados não suporta uma extensão, «o lado que a suporta tem de
recorrer ao comportamento do protocolo principal ou rejeitar o pedido com um
erro adequado, caso a extensão seja obrigatória»
([Degradação graciosa](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
O laboratório testa ambos os resultados:

| Situação | Ação do cliente | Acesso concedido |
| --- | --- | --- |
| O servidor de autorização não anuncia o perfil ID-JAG e o agente tem uma alternativa | Utiliza o fluxo de código de autorização principal. Nunca contacta o IdP. | O mesmo `notes:read` que teria pedido para |
| O mesmo, mas o agente exige EMA | Gera `ExtensionUnavailable` antes de enviar qualquer pedido de token | Nada |
| O servidor de autorização não suporta `client_credentials` | Gera `ExtensionUnavailable`. Não são enviadas credenciais. | Nada |
| O servidor MCP não anuncia a extensão de credenciais de cliente | Continua a funcionar: os metadados do servidor de autorização determinam | `reports:read` apenas |

Recorrer a uma alternativa nunca significa pedir mais. O cliente alternativo pede os
âmbitos indicados pelo servidor MCP, não quaisquer outros que a extensão pudesse permitir. Consulte a
[transcrição 04](transcripts/04-extension-not-advertised.md).

## Localizar os metadados de um emissor com caminho

O emissor do inquilino 1 tem um caminho: `https://auth.example.com/tenant1`. Há duas
formas de inserir um `/.well-known/` nome num URL como esse:

- **Inserção no caminho** coloca o nome conhecido entre o anfitrião e o caminho.
- **Anexação ao caminho** acrescenta o nome conhecido depois do caminho.

Para URLs de emissores com componentes de caminho, os «clientes **TÊM** de experimentar os pontos finais pela seguinte
ordem de prioridade»
([Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Metadados do servidor de autorização OAuth 2.0 com inserção no caminho:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Descoberta do OpenID Connect com inserção no caminho:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Descoberta do OpenID Connect com anexação ao caminho:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Para um emissor sem caminho, como o IdP, o cliente experimenta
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

O ambiente de teste pode disponibilizar os metadados do inquilino 1 em qualquer um dos três URLs. Também
disponibiliza um chamariz na raiz do anfitrião que indica o emissor `https://auth.example.com`
e oferece o âmbito `notes:admin` . O cliente pára no primeiro `200`, nunca
pede o URL da raiz e recusa qualquer documento cujo `issuer` não corresponda exatamente ao
emissor que procurou. A especificação diz que, se os emissores forem diferentes,
«o cliente **NÃO PODE** utilizar os metadados». O SDK Python do MCP cria a mesma
lista, e um teste compara as duas. Consulte a
[transcrição 05](transcripts/05-pathful-issuer-discovery.md), em que os dois primeiros
URLs devolvem `404`.

## Não conte com um token de atualização

As regras do [token de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) concedem permissão aos clientes, mas não constituem uma promessa. Um cliente "**PODE** acrescentar
`offline_access` a `scope` parâmetro» quando o servidor de autorização indica
essa possibilidade em `scopes_supported`, mas "**NÃO PODE** partir do princípio de que os tokens de atualização serão
emitidos; o AS mantém o poder de decisão». Os servidores MCP "**NÃO DEVEM**" indicar
`offline_access` nos metadados dos respetivos recursos protegidos.

O inquilino 1 indica `offline_access` e a concessão `refresh_token` , mas neste
cenário não emite um. Concede `notes:read` e descarta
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

O cliente não tenta novamente com âmbitos adicionais, nem envia um pedido de atualização
para o qual não tem token. Quando o token de acesso expira, autoriza novamente
exatamente com os âmbitos que pediu da primeira vez. Consulte a
[transcrição 06](transcripts/06-refresh-token-declined.md).

Duas regras relacionadas são válidas em todo o laboratório:

- Uma atualização nunca alarga o âmbito. Um pedido de atualização que peça mais do que a
  concessão original recebe `invalid_scope`
  ([a secção 6 do RFC 6749](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  um token de atualização não pode ser transferido para outro recurso, e cada token de atualização rodado só funciona uma vez. Para obter mais âmbito, é sempre necessário pedir novamente ao utilizador.
  Mais âmbito implica sempre voltar a pedir ao utilizador.
- Os tokens de acesso EMA não incluem token de atualização. O servidor de autorização
  «NÃO DEVE devolver um Refresh Token» para um ID-JAG, e o cliente obtém um novo
  ID-JAG quando o token de acesso expira
  ([secção 4.4.3 do ID-JAG](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Verificar três emissores diferentes

«Emissor» surge em três verificações distintas, cada uma das quais impede um
ataque diferente:

| Verificação | Comparar | Com | Regra | Em caso de divergência |
| --- | --- | --- | --- | --- |
| Emissor dos metadados | `issuer` nos metadados do documento | O emissor a partir do qual criou o URL | [secção 3.3 do RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Não utilizar os metadados |
| Emissor da resposta de autorização | `iss` na resposta de redirecionamento para a sua aplicação | O emissor para o qual enviou o utilizador | [secção 2.4 do RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Não resgatar o código nem mostrar o erro |
| Emissor do token de acesso | `iss` declaração no token | O próprio servidor de autorização do servidor MCP | [secção 4 do RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

A segunda verificação impede um ataque de confusão, no qual um servidor de autorização malicioso
leva a sua aplicação a enviar-lhe o código de outro servidor. Os clientes MCP "**TÊM**
de aplicar a validação da secção 2.4 do RFC 9207 antes de transmitir o
código de autorização a qualquer ponto final de token» e comparam através de uma comparação
simples de cadeias de caracteres, sem conversão de maiúsculas/minúsculas nem normalização de barras finais
([Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` na resposta | Ação do cliente |
| --- | --- | --- |
| `true` | Presente | Comparar com o emissor registado |
| `true` | Ausente | Rejeitar a resposta |
| `false` ou ausente | Presente | Comparar com o emissor registado |
| `false` ou ausente | Ausente | Prosseguir |

Os testes do laboratório abrangem todas as linhas dessa tabela com o
`validate_authorization_response_iss`do SDK Python do MCP e verificam que uma divergência interrompe o
cliente antes de qualquer pedido de token. O exemplo em TypeScript em
[Segurança do MCP](../../02-Security/samples/cimd-dcr-auth/README.md) tem as mesmas
verificações em
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
«uma divergência de emissor tem de interromper o processo antes da troca do token».

> [!WARNING]
> O sujeito de um token não indica quem o emitiu. O ID-JAG e o token de acesso dizem respeito ambos a
> . Verifique sempre `00u-alice`, bem como `iss`, `aud`, e confie apenas nos emissores que configurou. `typ`
> e confie apenas nos emissores que configurou.

## Registar uma vez por servidor de autorização

Os clientes que suportam todas as opções "**DEVEM**" registar-se por esta ordem
([Registo de cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Informações de cliente pré-registadas para esse servidor de autorização.
2. Um documento de metadados de ID de cliente (CIMD), quando o servidor de autorização define
   `client_id_metadata_document_supported`.
3. Registo dinâmico de clientes (DCR), que está obsoleto e é mantido por
   compatibilidade com versões anteriores.
4. Pergunte ao utilizador.

As credenciais pertencem ao servidor de autorização que as emitiu. Os clientes
"**TÊM** de associar essas credenciais ao servidor de autorização específico
que as emitiu, usando como chave o `issuer` identificador do servidor de autorização» e
"**NÃO PODEM** reutilizar credenciais de cliente de outro servidor de autorização»
(mesma página, Associação ao servidor de autorização).

Na [transcrição 07](transcripts/07-client-registration.md), o servidor de notas
passa do inquilino 1 para o inquilino 2. Três clientes de ambiente de trabalho têm `notes-desktop`,
emitidas pelo inquilino 1, pelo que nenhum as envia para o inquilino 2:

- O cliente CIMD utiliza o seu ID de cliente HTTPS, que funciona em qualquer servidor de autorização
  que suporte CIMD. Nunca chama o ponto final de registo.
- Um cliente DCR que omita `application_type` é rejeitado, porque o OIDC
  considera-o `web` e uma aplicação `web` não pode utilizar um URI de redirecionamento de loopback. Os clientes DCR
  de "**TÊM** de especificar um valor adequado para `application_type`".
- Um cliente DCR que envia `application_type: "native"` é aceite e guarda o
  novo ID de cliente sob o emissor do inquilino 2.

O DCR também não pode criar uma identidade de serviço. O servidor de autorização neste
laboratório só regista clientes públicos com as concessões `authorization_code` e
`refresh_token` e um documento CIMD não pode atribuir a si próprio
`client_credentials`.

## Enviar metadados do pedido que o servidor possa verificar

Todos os pedidos MCP nas transcrições incluem `Mcp-Method` e `Mcp-Name`
cabeçalhos juntamente com o corpo JSON-RPC
([HTTP transmissível em fluxo](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
O servidor MCP do ambiente de teste verifica o token e, em seguida, rejeita um pedido cujos cabeçalhos
não correspondam ao corpo, com HTTP `400` e erro JSON-RPC `-32020`, antes de
executar qualquer ferramenta. O
cliente também envia a versão do protocolo e as informações do cliente em `_meta` em cada
pedido, porque nenhuma sessão as guarda.

## Executar o laboratório

Siga a [solução Python](solution/python/README.md) para configurar e, em seguida, execute a
demonstração a partir de `solution/python`:

```powershell
python -W error demo.py
```

A demonstração executa oito cenários e imprime um relatório JSON. As transcrições HTTP incluídas
mostram os mesmos pedidos na rede:

| Transcrição | O que observar |
| --- | --- |
| [01 Delegação do utilizador](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` na redireção, aumento de permissões para `notes:read notes:write` |
| [02 Credenciais de cliente](transcripts/02-client-credentials.md) | Asserção de cliente, `sub` é igual a `client_id`, `403 user_delegation_required` |
| [03 Autorização gerida pela empresa](transcripts/03-enterprise-managed-authorization.md) | Troca de tokens `audience`, concessão JWT bearer, ID-JAG rejeitado pelo servidor MCP |
| [04 Extensão não anunciada](transcripts/04-extension-not-advertised.md) | Sem pedido ao IdP, alternativa através do fluxo de código de autorização |
| [05 Descoberta de emissor com caminho](transcripts/05-pathful-issuer-discovery.md) | Duas `404` respostas e, em seguida, metadados no terceiro URL |
| [06 Token de atualização recusado](transcripts/06-refresh-token-declined.md) | `offline_access` solicitado, `notes:read` concedido, reautorização |
| [07 Registo do cliente](transcripts/07-client-registration.md) | CIMD, um pedido DCR rejeitado e, em seguida, `application_type` `native` |

### Resultado esperado

O relatório é apresentado de forma abreviada: algumas chaves foram omitidas e cada valor apresentado
corresponde exatamente à demonstração. Um teste compara este bloco com `demo.py`.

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

A partir de `solution/python`, execute:

```powershell
python -W error -m pytest -q
```

São esperados 33 testes aprovados. Cada teste termina com uma auditoria que lê o registo
de pedidos, verifica cada token emitido ou aceite e compara-o com
os limites definidos na configuração: os âmbitos que cada servidor MCP define, o limite de cada
serviço e a política de IdP de cada grupo. A atualização também é verificada
em relação à concessão de que teve origem. Assim, nenhum teste pode ser aprovado se algum fluxo alargar silenciosamente
o acesso, e um metateste prova que a auditoria deteta cada tipo de alargamento.

| Critério | Teste |
| --- | --- |
| Os emissores e as audiências no diagrama de troca ID-JAG correspondem a tokens reais | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Os emissores e as audiências no diagrama do contrato de credenciais do cliente correspondem a tokens reais | `test_c1_client_credentials_contract_issuers_and_audiences` |
| A tabela de identidade do serviço versus delegação de utilizador corresponde aos dados de teste | `test_c2_service_identity_versus_user_delegation_table` |
| Apenas metadados locais, com sockets desativados | `test_c3_all_metadata_comes_from_local_fixtures` |
| Emissor com caminho: inserção e, em seguida, acrescento, pela ordem SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| O servidor de autorização recusa um token de atualização e o cliente volta a autorizar com os mesmos âmbitos | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Delegação de utilizador com PKCE e `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Três audiências distintas, e o servidor MCP nunca aceita um ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Um token com audiência incorreta é rejeitado | `test_wrong_audience_token_rejected` |
| Alternativa quando a EMA não é anunciada | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Credenciais do cliente não suportadas | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` a incompatibilidade é rejeitada antes do pedido de token | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Três verificações de emissor distintas | `test_three_issuer_checks_are_distinct` |
| Uma atualização nunca alarga o âmbito | `test_refresh_never_broadens_scope` |
| A EMA renova com um novo ID-JAG, não com um token de atualização | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| O servidor de autorização rejeita ID-JAG inválidos: emissor incorreto `aud`, `resource`, `client_id`, `typ`, ou chave de assinatura, expirado, sem assunto ou com um âmbito além do ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| O IdP aplica a política de grupo e as regras de audiência na troca de tokens | `test_idp_enforces_policy_on_token_exchange` |
| As credenciais do cliente mantêm-se dentro do limite de cada serviço | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Ambos os pontos finais de token rejeitam vários métodos de autenticação do cliente com HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` e `Mcp-Name` têm de corresponder ao corpo | `test_mcp_request_headers_must_match_body` |
| Credenciais associadas ao emissor | `test_credentials_keyed_by_issuer_after_server_moves` |
| Ordem de registo, CIMD e DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Os fornecedores do SDK Python do MCP funcionam com os dados de teste | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| A auditoria deteta o alargamento | `test_audit_detects_each_kind_of_broadening` |
| As transcrições e este README correspondem aos dados de teste | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

A [versão TypeScript](solution/typescript/README.md) executa testes com a
mesma auditoria. A partir de `solution/typescript`, execute `npm ci`, `npm run build`, e
`npm test`. Abrangem as três audiências, a rejeição de audiência incorreta, a
alternativa e a sua falha correta, a `iss` incompatibilidade RFC 9207, o token de
atualização recusado, a descoberta com caminho e as credenciais associadas ao emissor.

## Experimente com um inquilino real

Para repetir o laboratório com um fornecedor de identidade real, verifique primeiro os respetivos
metadados publicados. Procure `authorization_grant_profiles_supported` no servidor de autorização do MCP e
no IdP. Se faltar algum, o fornecedor não suporta EMA e o seu `identity_chaining_requested_token_types_supported`
cliente deverá recorrer à alternativa, como na transcrição 04. Em seguida, compare os tokens descodificados
com a tabela em
Cada token no laboratório [Este laboratório não foi executado com o Microsoft Entra ID, o Okta ou qualquer outro](#every-token-in-the-lab).

> [!NOTE]
> IdP alojado. Não foi verificado se um determinado fornecedor emite ID-JAGs, nem com que declarações o faz,
> neste caso. A
> **NÃO VERIFICADO** lição do [Entra ID](../mcp-security-entra/README.md)
> apresenta uma configuração funcional de delegação de utilizador com um inquilino real.

## O que este laboratório não verifica

Estes aspetos estão fora do âmbito dos testes executados e cada um está assinalado como **NÃO VERIFICADO**:

- Comportamento de fornecedores de identidade reais, incluindo Microsoft Entra ID e Okta.
- Rede real e TLS. Todos os pedidos são chamadas de funções no mesmo processo.
- Partes do laboratório Python que a versão TypeScript não repete, como
  os testes do fornecedor do SDK e o registo CIMD e DCR. O respetivo README enumera-os.
- Verificação de Markdown e apresentação de Mermaid neste README.
- Conformidade completa do servidor MCP. O servidor de teste responde `tools/call` apenas.
  O respetivo objeto de capacidades é o que um resultado `server/discover` teria,
  mas não disponibiliza o método `server/discover` .
- Asserções SAML ou tokens de atualização do IdP como assunto da troca de tokens.
- Gestão de chaves em produção. Os dados de teste geram chaves temporárias no arranque.

## Relação com outras lições

- [Segurança do MCP](../../02-Security/README.md) apresenta o OAuth para MCP e inclui o
  exemplo TypeScript de CIMD e DCR.
- [O](../mcp-security-entra/README.md) Entra ID
  emite tokens de acesso genéricos do Entra para delegação de utilizador. Não apresenta a troca ID-JAG.
- [A demonstração OAuth 2.0](../mcp-oauth2-demo/README.md) executa um servidor de autorização Spring
  com `client_credentials`. É anterior ao contrato da extensão de credenciais do cliente,
  como a audiência da asserção do cliente.

## Proveniência das fontes

Verificado em 2026-12-03 com base nas páginas publicadas abaixo. Ambas as extensões de
autorização estão listadas como **Estáveis** na
[visão geral das extensões](https://modelcontextprotocol.io/extensions/overview).

### Fontes normativas

| Tema | Fonte | Estado |
| --- | --- | --- |
| Troca de tokens EMA `audience` e `resource` (OBRIGATÓRIO), audiência do token de acesso (OBRIGATÓRIO), descoberta através da `authorization_grant_profiles_supported` | [Visão geral da EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Especificação EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) secções 4, 5.1, 6 | SEP-990, Estável |
| Formato ID-JAG, `typ` `oauth-id-jag+jwt`, sem token de atualização (NÃO DEVE), metadados do IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) secções 4.4.1, 4.4.3, 7 | Internet-Draft do IETF |
| Credenciais do cliente: asserção `iss`, `sub`e `aud` (apenas emissor), capacidade do cliente em `_meta`, anúncio opcional do servidor | [Credenciais do cliente OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [Especificação 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Estável |
| As extensões são opcionais; recorrer à alternativa ou rejeitar quando não são suportadas | [Visão geral das extensões](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Atual |
| Ordem de descoberta do emissor com caminho (OBRIGATÓRIO), emissor exato dos metadados (OBRIGATÓRIO) | [Descoberta do servidor de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (PODE), sem presumir a existência de um token de atualização (NÃO DEVE), não consta dos metadados do recurso (NÃO DEVERIA) | [Tokens de atualização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| O pedido de autenticação adicional solicita a união dos âmbitos | [Fluxo de autorização de autenticação adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Validação da `iss` resposta de autorização (OBRIGATÓRIO), sem normalização (NÃO DEVE) | [Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Ordem de registo (DEVERIA), `application_type` (OBRIGATÓRIO), credenciais associadas ao emissor (OBRIGATÓRIO) | [Registo do cliente](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR obsoleto |
| A atualização não pode alargar o âmbito | [RFC 6749, secção 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| Os URLs dos metadados e o emissor coincidem | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) secções 3.1 e 3.3 | RFC |
| Token de acesso `typ` `at+jwt` e `iss` e `aud` verificações | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) secção 4 | RFC |
| Troca de tokens, concessão JWT bearer e asserções de cliente, PKCE, indicadores de recurso, metadados de recursos protegidos | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Práticas do laboratório, não especificação

- O erro `user_delegation_required` e a regra segundo a qual os tokens de serviço não podem
  invocar ferramentas de utilizador são políticas do servidor deste laboratório.
- A política de grupo do IdP, os limites de âmbito por serviço e a
  decisão do servidor de autorização de descartar `offline_access` são definições dos dados de teste.
- Voltar a autorizar com os mesmos âmbitos após a recusa de um token de atualização é uma prática segura
  que decorre do requisito OBRIGATÓRIO acima. A especificação não
  determina o que o cliente deve fazer a seguir.
- Recusar um ID de cliente que corresponda a um assunto de utilizador, rejeitar asserções
  reutilizadas e limitar a validade das asserções a 300 segundos são opções de
  reforço da segurança.
- `X-Fixture-User` substitui uma sessão do navegador. Os servidores de autorização reais
  utilizam cookies e uma página de início de sessão.

Voltar a [Tópicos avançados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->