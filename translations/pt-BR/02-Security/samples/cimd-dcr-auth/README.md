# Exemplo de autorização CIMD

Esta lição tem como alvo a [especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Laboratório avançado opcional. Tempo estimado:** de 60 a 120 minutos, sem incluir a configuração,
os downloads, a configuração do provedor e o provisionamento na nuvem. Conclua primeiro a
[lição de segurança](../../README.md), [lição sobre autenticação simples](../../../03-GettingStarted/11-simple-auth/README.md),
e a [lição sobre OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) .
Este laboratório requer um provedor de autorização externo compatível e um endpoint
HTTPS público; os testes locais não exigem isso.
Os [termos avançados](../../README.md#terms-for-the-advanced-references)
definem JWT, PKCE e conceitos relacionados à autorização.

Este exemplo em TypeScript compara duas maneiras pelas quais um cliente OAuth pode obter uma identidade
antes de acessar um servidor MCP protegido:

- **Documentos de metadados do ID do cliente (CIMD)** usam uma URL HTTPS estável como
  `client_id`. Esse é o mecanismo preferencial para clientes e servidores de autorização
  que não têm uma relação preexistente.
- **Registro dinâmico de clientes (DCR)** solicita que o servidor de autorização gere
  um ID de cliente opaco em tempo de execução. O MCP `2026-07-28` mantém o DCR apenas para compatibilidade
  com versões anteriores.

O exemplo usa o SDK TypeScript v2 estável do MCP e o modelo de requisição
MCP `2026-07-28` sem estado. Ele foi desenvolvido para um servidor de autorização externo OAuth 2.1/OpenID
Connect, como o Auth0. O servidor MCP é um servidor de recursos: ele valida tokens de acesso, mas não autentica usuários nem emite
tokens.
(vazio)

**Alvo:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
servidor TypeScript/cliente/core **2.4.0**, adaptador Node **2.1.2**, e adaptador Express
(vazio) **2.0.2**. O servidor rejeita tráfego legado; os clientes de teste fixam a
revisão em vez de habilitar o fallback legado automático. Siga os
[requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e as [práticas recomendadas de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Objetivos de aprendizagem

Ao concluir este exemplo, você poderá:

- Explicar por que o CIMD é preferível ao DCR para novos clientes MCP.
- Publicar um documento CIMD válido para um cliente nativo público.
- Configurar um servidor de recursos MCP para descoberta OAuth e validação de JWT.
- Testar CIMD e DCR com o mesmo servidor MCP e servidor de autorização.
- Aplicar um escopo OAuth dentro de uma ferramenta MCP.
- Identificar quais responsabilidades cabem ao cliente, ao servidor de recursos e ao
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

O servidor de autorização escolhe e valida o mecanismo de registro.
O servidor MCP vê apenas a `client_id` declaração verificada resultante. Uma URL HTTPS
com um caminho tem o formato de identificador CIMD; isso não comprova que o provedor
validou um documento de metadados. Um ID opaco não é suficiente para comprovar DCR, pois um
cliente pré-registrado também pode usar um ID opaco; a configuração opcional
`DCR_CLIENT_ID_PREFIX` fornece uma indicação de demonstração específica do provedor.

## Prioridade de registro

Os clientes MCP que dão suporte a todos os mecanismos devem seguir esta ordem:

1. Use as informações de cliente pré-registradas quando já estiverem disponíveis.
2. Use CIMD quando o servidor de autorização anunciar
   `client_id_metadata_document_supported: true`.
3. Use DCR apenas como fallback quando o servidor anunciar um
   `registration_endpoint`.
4. Peça ao usuário as informações do cliente pré-registrado quando nenhuma das opções acima estiver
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

- Node.js **26.14.0 LTS** ou mais recente. Os scripts usam `--env-file` e `--import`.
- um servidor de autorização OAuth 2.1/OpenID Connect compatível com:
  - Fluxo de código de autorização com PKCE S256.
  - Metadados de recursos protegidos OAuth e indicadores de recursos.
  - Tokens de acesso JWT e um endpoint JWKS.
  - CIMD e DCR, se você quiser comparar o fallback legado.
- MCP Inspector **2.18.0** ou outro cliente MCP explicitamente moderno `2026-07-28` .
- Uma URL HTTPS pública para o documento CIMD. Um túnel de desenvolvimento é adequado
  para o laboratório; em produção, use um domínio estável.

## Instalação e testes

Na raiz do repositório, acesse o diretório do exemplo:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

No PowerShell, use `cd 02-Security\samples\cimd-dcr-auth` em vez disso. Em seguida, execute:

```bash
npm ci
npm run build
npm test
```

Os testes usam chaves de assinatura locais efêmeras, um emissor de teste em loopback e o
mesmo aplicativo HTTP e verificador JWT usados por `npm start`. Eles não precisam de uma conta em um
servidor de autorização. Uma execução bem-sucedida termina sem testes com falha.
Os testes abrangem:

- Formato do documento CIMD e restrições de URL.
- Classificação correta de IDs de cliente baseados em URL e opacos.
- Tratamento de requisições e respostas DCR.
- Rejeição de endpoints DCR não seguros que não sejam de loopback.
- Validação da assinatura JWT, emissor, público, expiração, ID do cliente e escopo.
- Descoberta e ambas as ferramentas via HTTP real, sem cabeçalhos de handshake ou sessão.
- `resultType`, indicações de cache privado, cabeçalhos HTTP obrigatórios e `-32022` erros.
- Verificações de host/e origem, análise de Bearer, rejeição de tokens e promoção de escopo HTTP. `403` (vazio)
- Troca de código de autorização S256 com `resource` e credenciais vinculadas ao emissor
  usando o cliente oficial do SDK. O fixture simula o consentimento do usuário;
  não é um teste de login interativo pelo navegador ou por um provedor real.
- Verificações RFC 9207 antes da troca de código, incluindo um `iss` presente sem
  anúncio e um `iss` ausente quando o suporte é anunciado.
- Novo registro após selecionar outro servidor de autorização.

O fixture não busca uma URL CIMD pública nem implementa um servidor de autorização
de produção. A hospedagem pública do documento HTTPS e o consentimento do seu provedor,
a validação CIMD, a política de tokens de atualização e a configuração no painel ainda precisam
ser verificadas manualmente.

### Integração com o Inspector

Defina `INSPECTOR_CLI` como o caminho absoluto para um ponto de entrada CLI do Inspector instalado ou compilado a partir do código-fonte
2.18.0 e, em seguida, execute:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Isso inicia serviços isolados em loopback, executa o Inspector real com
`--transport http --protocol-era modern --connect-timeout 15000`, lista as
ferramentas, chama ambas as ferramentas com um JWT de teste verificado e encerra tudo.
Isso não usa o estado OAuth salvo.

## Configurar o servidor de autorização

Os nomes exatos dos controles variam de acordo com o provedor. Configure estes recursos:

1. Crie um servidor de API ou de recursos cujo identificador corresponda exatamente à sua
   URL MCP, incluindo `/mcp`, por exemplo `http://127.0.0.1:3001/mcp`.
2. Use tokens de acesso RS256 e inclua uma declaração `client_id` ou `azp` .
3. Adicione a `tool:greet` permissão ou o escopo.
4. Habilite o fluxo de código de autorização com PKCE S256 para clientes nativos públicos.
5. Habilite documentos de metadados do ID do cliente.
6. Apenas para comparação, habilite o registro dinâmico de clientes.
7. Verifique se os metadados do servidor de autorização anunciam:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` quando o DCR estiver habilitado
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` quando as respostas
     incluírem RFC 9207 `iss`

### Exemplo com Auth0

No Auth0, habilite o registro de documentos de metadados do ID do cliente, o registro dinâmico de
aplicativos OIDC e a compatibilidade com o parâmetro de recursos. Crie uma API
cujo identificador seja a URL MCP exata e adicione a `tool:greet` permissão.
Permita que o usuário de teste e clientes de terceiros solicitem essa permissão.

Os painéis dos provedores e a disponibilidade de recursos mudam com o tempo. Consulte a
documentação do provedor antes de usar essas configurações fora deste laboratório.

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

- `AUTHORIZATION_SERVER_ISSUER` deve corresponder exatamente a `issuer` nos metadados do servidor de autorização
  descoberto, incluindo qualquer barra final.
- `MCP_SERVER_URL` deve corresponder ao público do token de acesso.
- `CLIENT_METADATA_URL` deve usar HTTPS, conter um caminho que não seja a raiz e ser a
  URL pública que serve a rota de metadados. Strings de consulta e fragmentos são
  rejeitados para que a rota e o `client_id` permaneçam idênticos.
- `OAUTH_REDIRECT_URIS` é uma lista de permissões separadas por vírgulas. O padrão é o callback de loopback do
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` é opcional e específico do provedor. Deixe vazio quando
  seu provedor não tiver um prefixo DCR confiável.

## Publicar o documento CIMD

Inicie um túnel que encaminhe a origem HTTPS pública para `127.0.0.1:3001`.
Defina `CLIENT_METADATA_URL` como essa origem seguida de `/client-metadata.json`, depois execute:

```bash
npm run build
npm start
```

Verifique os dois documentos de descoberta:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

O endpoint de integridade retorna `{"status":"ok"}`; os endpoints de metadados retornam
JSON. Confira o `client_id` nos metadados do cliente e o identificador do recurso
nos metadados do recurso protegido em relação às URLs configuradas.

O `client_id` retornado pela URL pública HTTPS de metadados deve ser idêntico, byte por byte,
a essa URL. O servidor de autorização deve validar o documento e
seu URI de redirecionamento antes de emitir um token.

> [!NOTE]
> O exemplo hospeda o documento do cliente e o servidor de recursos MCP em um único processo
> para manter o laboratório simples. Em produção, o cliente MCP é responsável por seu documento CIMD e o hospeda
> independentemente do servidor de recursos.

## Comparar CIMD e DCR

Inicie o MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Use Streamable HTTP e conecte-se a `http://127.0.0.1:3001/mcp`.
Use o Inspector 2.18.0 no **modo** de protocolo moderno; não selecione o fallback
legado automático. Se o registro ainda não tiver publicado a versão 2.18.0, use o
[código-fonte oficial da versão](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
em vez de usar uma versão mais antiga do Inspector.

### CIMD (Preferencial)

1. Insira o `CLIENT_METADATA_URL` público como ID do cliente OAuth.
2. Solicite `tool:greet` além de quaisquer escopos de identidade exigidos pelo seu provedor.
3. Conclua o login e o consentimento.
4. Chame `registration-info`. Ele informa `mechanism: "cimd"`.
5. Chame `greet` com `{"name":"Ada"}`. Com `tool:greet`, o resultado de texto é
   `Hello, Ada.` Sem esse escopo, o servidor desafia a requisição.

### DCR (Fallback de compatibilidade)

1. Limpe o estado OAuth salvo do Inspector.
2. Deixe o ID do cliente OAuth vazio para que o Inspector possa usar o
   `registration_endpoint`.
3. Conclua o login e o consentimento.
4. Chame `registration-info`.
5. Se `DCR_CLIENT_ID_PREFIX` corresponder aos IDs gerados pelo provedor, a ferramenta
   informa `mechanism: "dcr"`; caso contrário, informa corretamente
   `opaque-client-id`.

Você também pode demonstrar a requisição de registro diretamente:

```bash
npm run build
npm run register:dcr
```

O auxiliar exibe o ID do cliente retornado, mas nunca exibe um segredo do cliente.
Trate qualquer segredo retornado como informação confidencial e armazene-o em um local adequado para segredos.

## Solução de problemas

- **Variável de ambiente ausente:** Verifique `.env` em relação a `.env.example` e
  reinicie o servidor. Não compartilhe tokens ou segredos ao pedir ajuda.
- **Emissor ou público incompatível:** Compare o emissor configurado exatamente,
  incluindo a barra final, com os metadados do provedor. O público do token
  deve corresponder a `MCP_SERVER_URL`, incluindo `/mcp`.
- **Escopo insuficiente:** Solicite `tool:greet` ao provedor e obtenha um
  novo token antes de chamar `greet`.
- **O CIMD não é buscado:** Verifique se a URL pública HTTPS de metadados está
  acessível ao provedor e corresponde exatamente à URL retornada `client_id`.
  O suporte e as configurações de consentimento variam conforme o provedor.
- **Pacote do Inspector indisponível:** Use o código-fonte oficial da versão indicado
  acima; a suíte de testes local não exige o Inspector.

Interrompa o servidor com Ctrl+C e encerre o túnel de desenvolvimento quando terminar.

## Ferramentas

| Ferramenta | Escopo obrigatório | Finalidade |
| --- | --- | --- |
| `registration-info` | Cliente verificado | Informar o tipo de ID do cliente |
| `greet` | `tool:greet` | Demonstrar autorização por ferramenta |

## Observações de segurança

- Valide as assinaturas JWT por meio do endpoint JWKS do servidor de autorização.
- Exija correspondências exatas do emissor e do público.
- Exija declarações de expiração e de ID do cliente.
- Nunca aceite um token emitido para um recurso diferente.
- Nunca encaminhe o token MCP a uma API downstream.
- Mantenha as credenciais DCR vinculadas ao emissor que as criou.
- Associe tokens e registros ao emissor; registre novamente ao trocar de
  servidor de autorização. Antes de trocar um código, compare qualquer valor
  `iss` presente exatamente com o emissor registrado antes do redirecionamento, mesmo que não tenha sido
  anunciado. Rejeite um valor `iss` ausente quando os metadados anunciarem suporte.
- Valide URIs de redirecionamento CIMD com correspondência exata.
- Aplique controles de SSRF quando um servidor de autorização busca URLs CIMD.
- Imponha políticas de endereço resolvido e redirecionamento para buscas OAuth/CIMD limitadas
  tamanhos de resposta/tempos limite e saída de rede restrita. Este laboratório local verifica
  esquemas de endpoint configurados e identidade do emissor, não uma política SSRF de uso geral
  para metadados públicos arbitrários.
- Use HTTPS para endpoints de autorização e metadados fora do loopback
  de desenvolvimento.
- Não deduza DCR de um ID de cliente opaco, a menos que o provedor documente uma
  convenção de identificador confiável.

## Comportamento atual no protocolo

Cada solicitação inclui a versão reservada do protocolo, as informações do cliente e os recursos
em `_meta`. O HTTP também exige `MCP-Protocol-Version`, `Mcp-Method`,
e `Mcp-Name` para `tools/call`. O SDK fornece e valida esses campos.
Use `server/discover`, não `initialize`; GET e DELETE retornam `405`.
O servidor valida `Host` e, se presente, `Origin`, verifica cada JWT e
desafia `greet` com `403 insufficient_scope` antes da invocação, quando necessário.
`registration-info` ainda funciona com um token verificado sem `tool:greet`.

O SDK emite `resultType: "complete"` e define como padrão a descoberta armazenável em cache/lista
resultados para `ttlMs: 0`, `cacheScope: "private"`. Este exemplo anuncia apenas ferramentas
somente: não há recursos, prompts, assinaturas ou interações MRTR implementados.
Para orientações sobre MRTR, identificadores de estado explícito, isolamento do sistema de arquivos e registro por solicitação,
consulte a [lista de verificação do módulo](../../README.md#secure-the-current-request-model).

### Observações legadas

[Roots, Sampling, Logging e DCR estão obsoletos, não removidos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
O auxiliar opcional de DCR compara mecanismos de registro; ele não habilita o
atendimento do protocolo MCP legado. Para novos clientes, prefira CIMD ou pré-registro.

## Referências

- [Especificação de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Registro de clientes do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Guia de autorização do MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Registro dinâmico de clientes OAuth (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Rascunho do documento de metadados de ID de cliente OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Agradecimento

A abordagem didática lado a lado foi inspirada por
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Este
exemplo é uma implementação original e independente de provedor, criada com o SDK oficial
MCP TypeScript SDK v2 para este currículo.

## O que você aprendeu

O servidor local valida os tokens em cada solicitação e exige `tool:greet`
para `greet`. CIMD e DCR são maneiras de identificar ou registrar um cliente; nenhum dos dois
substitui a validação de tokens ou a autorização pelo servidor de recursos.

## Continue sua jornada

**Anterior:** [Lição de segurança](../../README.md) e
[Lição de OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Próximo:** [Segurança do Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->