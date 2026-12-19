# Exemplo de autorização CIMD

Esta lição tem como alvo a [Especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laboratório avançado opcional. Tempo estimado:** 60–120 minutos, sem contar a configuração,
transferências, configuração do fornecedor e aprovisionamento na cloud. Conclua primeiro a
[lição de segurança](../../README.md), [lição sobre autenticação simples](../../../03-GettingStarted/11-simple-auth/README.md),
e a [lição sobre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Este laboratório requer um fornecedor de autorização externo compatível e um
endpoint HTTPS público; os testes locais não.
Os [termos avançados](../../README.md#terms-for-the-advanced-references)
definem JWT, PKCE e conceitos de autorização relacionados.

Este exemplo em TypeScript compara duas formas de um cliente OAuth obter uma identidade
antes de aceder a um servidor MCP protegido:

- **Documentos de metadados de ID de cliente (CIMD)** utilizam um URL HTTPS estável como
  `client_id`. Este é o mecanismo preferencial para clientes e servidores de autorização
  que não têm uma relação pré-existente.
- **Registo dinâmico de clientes (DCR)** solicita ao servidor de autorização que gere
  um ID de cliente opaco em tempo de execução. O MCP `2026-07-28` mantém o DCR apenas para
  compatibilidade com versões anteriores.

O exemplo utiliza o SDK TypeScript MCP v2 estável e o modelo
MCP `2026-07-28` de pedidos sem estado. Foi concebido para um servidor de autorização OAuth 2.1/OpenID
Connect externo, como o Auth0. O servidor MCP é um servidor de recursos:
valida tokens de acesso, mas não autentica utilizadores nem emite
tokens.

**Alvo:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
servidor TypeScript/cliente/core **2.4.0**, adaptador Node **2.1.2**, e o adaptador
Express **2.0.2**. O servidor rejeita tráfego legado; os clientes de teste fixam a
revisão, em vez de ativarem a alternativa legada automática. Siga os
[requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [melhores práticas de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Objetivos de aprendizagem

Ao concluir este exemplo, poderá:

- Explicar por que razão o CIMD é preferível ao DCR para novos clientes MCP.
- Publicar um documento CIMD válido para um cliente nativo público.
- Configurar um servidor de recursos MCP para a deteção OAuth e a validação de JWT.
- Testar CIMD e DCR com o mesmo servidor MCP e servidor de autorização.
- Aplicar um âmbito OAuth dentro de uma ferramenta MCP.
- Identificar as responsabilidades do cliente, do servidor de recursos e do
  servidor de autorização.

## Arquitetura

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

O servidor de autorização escolhe e valida o mecanismo de registo.
O servidor MCP apenas vê a `client_id` reivindicação verificada resultante. Um URL HTTPS
com um caminho tem o formato de identificador CIMD; isso não prova que o fornecedor
tenha validado um documento de metadados. Um ID opaco não é suficiente para provar DCR, porque um
cliente pré-registado também pode utilizar um ID opaco; a definição opcional
`DCR_CLIENT_ID_PREFIX` fornece uma indicação de demonstração específica do fornecedor.

## Ordem de prioridade do registo

Os clientes MCP que suportam todos os mecanismos devem utilizar esta ordem:

1. Utilize as informações de cliente pré-registadas, se já estiverem disponíveis.
2. Utilize CIMD quando o servidor de autorização anunciar
   `client_id_metadata_document_supported: true`.
3. Utilize DCR apenas como alternativa quando o servidor anunciar um
   `registration_endpoint`.
4. Peça ao utilizador as informações de cliente pré-registadas quando nenhuma das opções anteriores estiver
   disponível.

## Estrutura do projeto

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Pré-requisitos

- Node.js **26.14.0 LTS** ou posterior. Os scripts utilizam `--env-file` e `--import`.
- um servidor de autorização OAuth 2.1/OpenID Connect que suporte:
  - Fluxo de código de autorização com PKCE S256.
  - Metadados de recursos protegidos OAuth e indicadores de recursos.
  - Tokens de acesso JWT e um endpoint JWKS.
  - CIMD, além de DCR se pretender comparar a alternativa legada.
- MCP Inspector **2.18.0** ou outro cliente MCP explicitamente moderno `2026-07-28` .
- Um URL HTTPS público para o documento CIMD. Um túnel de desenvolvimento é adequado
  para o laboratório; em produção, utilize um domínio estável.

## Instalação e testes

A partir da raiz do repositório, aceda ao diretório do exemplo:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

No PowerShell, utilize `cd 02-Security\samples\cimd-dcr-auth` em vez disso. Em seguida, execute:

```bash
npm ci
npm run build
npm test
```

Os testes utilizam chaves de assinatura locais efémeras, um emissor de teste de loopback e a
mesma aplicação HTTP e o mesmo verificador JWT utilizados por `npm start`. Não necessitam de uma conta num servidor de
autorização. Uma execução bem-sucedida termina sem testes falhados.
Os testes abrangem:

- Estrutura do documento CIMD e restrições de URL.
- Classificação correta de IDs de cliente em formato de URL e opacos.
- Processamento dos pedidos e respostas DCR.
- Rejeição de endpoints DCR inseguros que não sejam de loopback.
- Validação da assinatura JWT, emissor, audiência, expiração, ID de cliente e âmbito.
- Deteção e ambas as ferramentas por HTTP real, sem cabeçalhos de handshake nem de sessão.
- `resultType`indicações de cache privada, cabeçalhos HTTP obrigatórios e `-32022` erros.
- Verificações de anfitrião/e Origin, análise de Bearer, rejeição de tokens e aumento de `403` âmbito HTTP.
- Troca de código de autorização S256 com RFC 8707 `resource` e credenciais indexadas pelo emissor
  utilizando o cliente oficial do SDK. O dispositivo simula o consentimento do utilizador;
  este não é um teste de início de sessão interativo num navegador ou num fornecedor real.
- Verificações RFC 9207 antes da troca do código, incluindo um `iss` sem
  anúncio e a ausência de um `iss` quando o suporte é anunciado.
- Novo registo após selecionar um servidor de autorização diferente.

O dispositivo de teste não obtém um URL CIMD público nem implementa um servidor de
autorização de produção. O alojamento público de documentos HTTPS e o consentimento,
a validação CIMD, a política de tokens de atualização e a configuração do painel do seu fornecedor ainda precisam de
verificação manual.

### Integração com o Inspector

Defina `INSPECTOR_CLI` para o caminho absoluto do ponto de entrada CLI do Inspector instalado ou compilado a partir do código-fonte
2.18.0 e, em seguida, execute:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Isto inicia serviços de loopback isolados, executa o Inspector real com
`--transport http --protocol-era modern --connect-timeout 15000`, apresenta a lista de
ferramentas, chama ambas as ferramentas com um JWT de teste verificado e encerra tudo.
Não utiliza o seu estado OAuth guardado.

## Configurar o servidor de autorização

Os nomes exatos dos controlos variam consoante o fornecedor. Configure estas capacidades:

1. Crie um servidor de API ou de recursos cujo identificador corresponda exatamente ao URL MCP,
   incluindo `/mcp`, por exemplo `http://127.0.0.1:3001/mcp`.
2. Utilize tokens de acesso RS256 e inclua uma reivindicação `client_id` ou `azp` .
3. Adicione a `tool:greet` permissão ou o âmbito.
4. Ative o fluxo de código de autorização com PKCE S256 para clientes nativos públicos.
5. Ative os Documentos de metadados de ID de cliente.
6. Apenas para a comparação, ative o Registo dinâmico de clientes.
7. Certifique-se de que os metadados do servidor de autorização anunciam:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` quando o DCR estiver ativado
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` quando as respostas
     incluírem RFC 9207 `iss`

### Exemplo Auth0

No Auth0, ative o Registo de documentos de metadados de ID de cliente, o Registo
dinâmico de aplicações OIDC e a compatibilidade com o parâmetro de recursos. Crie uma API
cujo identificador seja o URL MCP exato e adicione a `tool:greet` permissão.
Permita que o utilizador de teste e os clientes de terceiros solicitem essa permissão.

Os painéis dos fornecedores e a disponibilidade de funcionalidades mudam com o tempo. Consulte a
documentação do fornecedor antes de utilizar estas definições fora deste laboratório.

## Configurar o exemplo

Crie `.env` a partir do exemplo:

```powershell
Copy-Item .env.example .env
```

Em shells compatíveis com bash:

```bash
cp .env.example .env
```

Defina estes valores:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Detalhes importantes:

- `AUTHORIZATION_SERVER_ISSUER` tem de corresponder exatamente a `issuer` nos metadados do servidor de autorização
  detetado, incluindo qualquer barra final.
- `MCP_SERVER_URL` tem de corresponder à audiência do token de acesso.
- `CLIENT_METADATA_URL` tem de utilizar HTTPS, conter um caminho diferente da raiz e ser o
  URL público que serve a rota de metadados. As cadeias de consulta e os fragmentos são
  rejeitados, para que a rota e o `client_id` permaneçam idênticos.
- `OAUTH_REDIRECT_URIS` é uma lista de permissões separada por vírgulas. Por predefinição, é o callback de loopback do
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` é opcional e específico do fornecedor. Deixe-o vazio se
  o seu fornecedor não tiver um prefixo DCR fiável.

## Publicar o documento CIMD

Inicie um túnel que encaminhe a origem HTTPS pública para `127.0.0.1:3001`.
Defina `CLIENT_METADATA_URL` como essa origem, seguida de `/client-metadata.json`, e execute:

```bash
npm run build
npm start
```

Verifique ambos os documentos de deteção:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

O endpoint de estado devolve `{"status":"ok"}`; os endpoints de metadados devolvem
JSON. Verifique o `client_id` nos metadados do cliente e o identificador do recurso
nos metadados do recurso protegido, comparando-os com os URL configurados.

O `client_id` devolvido pelo URL HTTPS público de metadados tem de ser exatamente
idêntico, byte a byte, a esse URL. O servidor de autorização tem de validar o documento e
o respetivo URI de redirecionamento antes de emitir um token.

> [!NOTE]
> O exemplo aloja o documento do cliente e o servidor de recursos MCP num único processo
> para manter o laboratório simples. Em produção, o cliente MCP é responsável pelo seu documento CIMD e aloja-o
> independentemente do servidor de recursos.

## Comparar CIMD e DCR

Inicie o MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Utilize Streamable HTTP e estabeleça ligação a `http://127.0.0.1:3001/mcp`.
Utilize o Inspector 2.18.0 no modo de protocolo **moderno** ; não selecione a alternativa legada
automática. Se o registo ainda não tiver publicado a versão 2.18.0, utilize a
[fonte da versão oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
em vez de substituir o Inspector por uma versão mais antiga.

### CIMD (Preferencial)

1. Introduza o URL público `CLIENT_METADATA_URL` como ID de cliente OAuth.
2. Solicite `tool:greet` e quaisquer âmbitos de identidade exigidos pelo seu fornecedor.
3. Conclua o início de sessão e dê o consentimento.
4. Chame `registration-info`. Devolve `mechanism: "cimd"`.
5. Chame `greet` com `{"name":"Ada"}`. Com `tool:greet`, o resultado de texto é
   `Hello, Ada.` Sem esse âmbito, o servidor desafia o pedido.

### DCR (Alternativa de compatibilidade)

1. Limpe o estado OAuth guardado do Inspector.
2. Deixe o ID de cliente OAuth vazio para que o Inspector possa utilizar o
   `registration_endpoint`.
3. anunciado. Conclua o início de sessão e dê o consentimento.
4. Chame `registration-info`.
5. Se `DCR_CLIENT_ID_PREFIX` corresponder aos IDs gerados pelo fornecedor, a ferramenta
   devolve `mechanism: "dcr"`; caso contrário, devolve corretamente
   `opaque-client-id`.

Também pode demonstrar diretamente o pedido de registo:

```bash
npm run build
npm run register:dcr
```

O auxiliar apresenta o ID de cliente devolvido, mas nunca apresenta um segredo de cliente.
Trate qualquer segredo devolvido como informação sensível e guarde-o num repositório de segredos adequado.

## Resolução de problemas

- **Variável de ambiente em falta:** Verifique `.env` face a `.env.example` e reinicie o servidor. Não partilhe tokens ou segredos quando pedir ajuda.
  Emissor ou audiência incompatível
- **Compare o emissor configurado, exatamente,:** incluindo a barra final, com os metadados do fornecedor. A audiência do token
  tem de corresponder a
  , incluindo `MCP_SERVER_URL`. `/mcp`.
- **Âmbito insuficiente:** Solicite `tool:greet` ao fornecedor e obtenha um
  token novo antes de chamar `greet`.
- **O CIMD não é obtido:** Verifique se o URL HTTPS público de metadados está
  acessível ao fornecedor e corresponde exatamente ao valor devolvido `client_id`.
  . O suporte e as definições de consentimento variam consoante o fornecedor.
- **Pacote do Inspector indisponível:** Utilize a versão oficial do código-fonte indicada
  acima; o conjunto de testes local não requer o Inspector.

Pare o servidor com Ctrl+C e pare o túnel de desenvolvimento quando terminar.

## Ferramentas

| Ferramenta | Âmbito obrigatório | Finalidade |
| --- | --- | --- |
| `registration-info` | Cliente verificado | Indicar o tipo de ID de cliente |
| `greet` | `tool:greet` | Demonstrar autorização por ferramenta |

## Notas de segurança

- Valide as assinaturas JWT através do endpoint JWKS do servidor de autorização.
- Exija correspondências exatas do emissor e da audiência.
- Exija reivindicações de expiração e de ID de cliente.
- Nunca aceite um token emitido para um recurso diferente.
- Nunca encaminhe o token MCP para uma API a jusante.
- Mantenha as credenciais DCR associadas ao emissor que as criou.
- Indexe tokens e registos pelo emissor; volte a registar-se ao mudar de
  servidor de autorização. Antes de trocar um código, compare qualquer valor
  `iss` presente exatamente com o emissor registado antes do redirecionamento, mesmo que não tenha sido
  anunciado. Rejeite a ausência de um `iss` quando os metadados anunciam suporte.
- Valide os URIs de redirecionamento CIMD com correspondência exata.
- Aplique controlos SSRF quando um servidor de autorização obtém URLs CIMD.
- Aplique políticas de endereços resolvidos e de redirecionamento para OAuth/obtenções CIMD, com limites de
  tamanho das respostas/tempos limite e saída de rede restrita. Este laboratório local verifica
  os esquemas dos pontos de extremidade configurados e a identidade do emissor, não uma política SSRF de uso geral
  para metadados públicos arbitrários.
- Utilize HTTPS para pontos de extremidade de autorização e metadados fora do loopback
  de desenvolvimento.
- Não infira DCR a partir de um ID de cliente opaco, a menos que o fornecedor documente uma
  convenção de identificador fiável.

## Comportamento atual no protocolo

Cada pedido inclui a versão de protocolo reservada, as informações do cliente e as capacidades
em `_meta`. HTTP também exige `MCP-Protocol-Version`, `Mcp-Method`,
e `Mcp-Name` para `tools/call`. O SDK fornece e valida estes campos.
Utilize `server/discover`, não `initialize`; GET e DELETE devolvem `405`.
O servidor valida `Host` e, se estiver presente, `Origin`, verifica cada JWT e
desafia `greet` com `403 insufficient_scope` antes da invocação, se necessário.
`registration-info` continua a funcionar com um token verificado sem `tool:greet`.

O SDK emite `resultType: "complete"` e predefine os resultados da descoberta armazenáveis em cache/lista
resultados para `ttlMs: 0`, `cacheScope: "private"`. Este exemplo anuncia apenas ferramentas
— não implementa recursos, prompts, subscrições nem interações MRTR.
Para obter orientações sobre MRTR, identificadores de estado explícitos, isolamento do sistema de ficheiros e registo por pedido, consulte a
lista de verificação do módulo [lista de verificação do módulo](../../README.md#secure-the-current-request-model).

### Notas legadas

[Roots, Sampling, Logging e DCR foram descontinuados, mas não removidos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
O auxiliar DCR opcional compara mecanismos de registo; não ativa o serviço do protocolo MCP
legado. Para novos clientes, prefira CIMD ou o pré-registo.

## Referências

- [Especificação de autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registo de clientes MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Melhores práticas de segurança MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Guia de autorização do MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Registo dinâmico de clientes OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Rascunho do documento de metadados do ID de cliente OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Agradecimentos

A abordagem pedagógica lado a lado foi inspirada por
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Este
exemplo é uma implementação original e independente do fornecedor, criada com o
MCP TypeScript SDK v2 oficial para este currículo.

## O que aprendeu

O servidor local valida os tokens em cada pedido e exige `tool:greet`
para `greet`. CIMD e DCR são formas de identificar ou registar um cliente; nenhum dos dois
substitui a validação de tokens nem a autorização pelo servidor de recursos.

## Continue a sua jornada

**Anterior:** [lição de segurança](../../README.md) e
[lição sobre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Seguinte:** [segurança do Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->