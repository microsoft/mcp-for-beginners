# Política do gateway: autorize a solicitação que o gateway realmente encaminha

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Muitas implantações do MCP colocam um gateway diante do servidor. O gateway roteia,
limita a taxa e autoriza o tráfego, muitas vezes sem analisar JSON. Desde
2026-07-28, os clientes HTTP copiam o método JSON-RPC, o nome da ferramenta ou do recurso
e os argumentos selecionados da ferramenta para cabeçalhos HTTP, para que os gateways possam fazer isso
com baixo custo. Esses cabeçalhos são declarações feitas pelo cliente, não fatos. Neste laboratório,
você cria um gateway que comprova que os cabeçalhos correspondem ao corpo, autentica o
token e, em seguida, autoriza com base no token e no corpo que encaminha, nunca apenas em
um cabeçalho.

Imagine a recepção de um prédio comercial. Seu adesivo de visitante diz "Andar 3,
reunião com Sam". O segurança verifica se o adesivo corresponde à reserva no
registro de visitantes, confere seu documento de identidade e decide com base na reserva e no documento
de identidade. Um adesivo que não corresponde à reserva faz você voltar à recepção,
e um adesivo, por si só, nunca abre uma porta.

## Objetivos de aprendizagem

- Verifique `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, e `Mcp-Param-*`
  com o corpo JSON-RPC e rejeite qualquer divergência com HTTP 400 e `-32020`.
- Anote um argumento não confidencial da ferramenta com `x-mcp-header`, e reconheça as
  anotações proibidas pela especificação.
- Mantenha a autenticação (assinatura, emissor, público, expiração) separada da
  autorização (escopos), e comprove que os cabeçalhos projetados nunca concedem acesso.
- Retorne um `403 insufficient_scope` desafio e, em seguida, execute uma elevação de privilégios limitada que
  solicita a união dos escopos e lida com a recusa do usuário.
- Propague o contexto de rastreamento W3C `traceparent`, `tracestate`, e `baggage` pelo salto do MCP até um
  provedor downstream e descarte dados sensíveis no caminho.
- Tente novamente uma gravação cuja resposta foi perdida usando um novo ID de solicitação e a mesma
  chave de operação, para que a gravação ocorra apenas uma vez.

## Pré-requisitos

Conclua [Saudação do MCP protegida por OAuth](../mcp-oauth2-demo/README.md),
[Roteie solicitações de ferramentas MCP](../mcp-routing/README.md), e
[Solicitações sem estado e identificadores explícitos](../../03-GettingStarted/17-stateless-core/README.md).
O [exemplo de autorização CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
apresenta as verificações de cabeçalho e RFC 9207 que este laboratório amplia.

| Linguagem | Runtime | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` e `@modelcontextprotocol/client` 2.4.0 | [Solução em TypeScript](solution/typescript/README.md) |

Você não precisa de uma assinatura de nuvem, de um provedor de identidade real nem de credenciais de
produção. Tudo é executado em `127.0.0.1` com um emissor local cuja chave de assinatura
é pública de propósito; portanto, nunca a reutilize. A política do Azure API Management
no final desta lição é uma atividade opcional e não testada.

## Fluxo da solicitação

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Cada solução tem as mesmas quatro partes:

| Parte | Python | TypeScript | O que faz |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Valida, autentica, autoriza, registra um span e encaminha exatamente os bytes que verificou. |
| Servidor MCP | `server.py` | `src/server.ts` | Expõe `get_forecast(region)` e `book_slot(operation_key, region, slot)`, verifica novamente os escopos e chama o provedor. |
| Cliente host | `client.py` | `src/client.ts` | Replica cabeçalhos, eleva escopos, propaga o contexto de rastreamento e tenta novamente respostas perdidas com segurança. |
| Emissor do laboratório | `tokens.py` | `src/tokens.ts` | Emite e verifica tokens HS256 e executa um fluxo fictício de consentimento e troca de código. |

## Execute o laboratório

Em [`solution/python`](solution/python/README.md), instale o SDK fixado e
execute o cliente host. Ele inicia o provedor, o servidor MCP e o gateway
em portas de loopback livres.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Saída esperada:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Saída | O que isso demonstra |
| --- | --- |
| `tools/list` | Nenhuma das ferramentas está excluída; portanto, ambas as `x-mcp-header` anotações são válidas. |
| `same_trace` | O span do servidor compartilha o ID de rastreamento do host. |
| `provider hop` | O host enviou `tenant=contoso,user.email=alice@example.com`. Apenas o membro `tenant` permitido chegou ao provedor. |
| `step-up consent` | O token tinha `forecast:read`. O `book_slot` desafio solicitou `slots:book`, e o cliente pediu a união dos dois. |
| `book_slot` | O gateway descartou a primeira resposta depois que a reserva foi confirmada. A nova tentativa usou um novo ID de solicitação e a mesma chave de operação, então o armazenamento reproduziu a reserva em vez de criar outra. |

A solução em TypeScript tem apenas testes. Em
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Confira os cabeçalhos de roteamento em relação ao corpo

Um cliente Streamable HTTP envia estes cabeçalhos em cada POST. Um gateway pode
lê-los sem analisar JSON; portanto, primeiro precisa comprovar que são verdadeiros.

| Cabeçalho | Origem no corpo | Obrigatório em |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Todas as solicitações |
| `Mcp-Method` | `method` | Todas as solicitações |
| `Mcp-Name` | `params.name` | `tools/call` e `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Um método que não identifica nada, como `tools/list` ou `server/discover`, não tem
`Mcp-Name`, e o gateway o aceita:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Comece com uma solicitação válida e altere um detalhe; o gateway a rejeitará
antes de encaminhar qualquer coisa. Estes são os mesmos casos negativos que o
[exemplo de segurança 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
envia ao servidor:

| Alteração em uma solicitação válida | Resultado | Teste em Python |
| --- | --- | --- |
| Remova `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Envie `Mcp-Method: tools/list` com um `tools/call` corpo | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Envie `tools/call` sem `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Envie `resources/read` com `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Remova `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Envie `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` com `data.supported` | `test_older_protocol_version_rejected_400_32022` |

A solicitação válida `tools/list` acima, sem `Mcp-Name`, é
`test_tools_list_without_mcp_name_passes`.

Para `resources/read`, `Mcp-Name` contém o URI, por exemplo
`Mcp-Name: forecast://regions`. Um valor que não pode ser transmitido como ASCII simples usa o
sentinela `=?base64?...?=` , e o gateway o decodifica antes de comparar.

O gateway executa suas verificações em uma ordem fixa, e cada falha interrompe a
solicitação antes que algo seja encaminhado:

1. Rejeite uma solicitação de navegador `Origin` (403), um corpo que não seja JSON (415), ou um corpo com mais de
   64 KB (413).
2. Autentique o token bearer (401).
3. Analise uma solicitação JSON-RPC (`-32700` ou `-32600`).
4. Rejeite um cabeçalho de roteamento repetido, um `MCP-Protocol-Version`
   (`-32020`)ausente ou uma versão não compatível com o gateway (`-32022`).
5. Verifique `Mcp-Method` e `Mcp-Name` em relação ao corpo (`-32020`).
6. Procure a ferramenta ou o método na política do gateway. Tudo o que não estiver listado será
   403 `access_denied`.
7. Verifique cada `Mcp-Param-*` cabeçalho em relação aos argumentos da ferramenta (`-32020`).
8. Verifique os escopos (403 `insufficient_scope`).
9. Registre um span do gateway e encaminhe os bytes validados.

Um cabeçalho que não corresponde ao corpo recebe HTTP 400 e um erro JSON-RPC,
por exemplo:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Replique um argumento não confidencial com `Mcp-Param-Region`

Um servidor pode solicitar que os clientes copiem um argumento da ferramenta para um `Mcp-Param-{Name}`
cabeçalho. A região da previsão do tempo não é confidencial, então o servidor Python a anota:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` e, em seguida, retorna este esquema de propriedade; o cliente envia
`Mcp-Param-Region: north` em cada chamada:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

A especificação considera uma anotação inválida quando seu valor está vazio, não é
um token RFC 9110 ou repete outra anotação sem distinção entre maiúsculas e minúsculas. Ela também é inválida em um
parâmetro `number`, `object`, ou `array` em uma propriedade
acessada por meio de `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ou `$ref`. Os clientes devem remover da lista de ferramentas qualquer ferramenta com uma anotação inválida.
O SDK Python vai além e se recusa a registrar a ferramenta.

> [!IMPORTANT]
> Proxies, balanceadores de carga e logs podem ver os valores dos cabeçalhos. Nunca anote uma
> senha, chave de API, token ou dado pessoal. A especificação diz que os servidores
> **NÃO DEVEM** fazer isso.

O gateway também encaminha um cabeçalho `Mcp-Param-*` que não reconhece, conforme exige a
especificação, mas esse cabeçalho nunca altera uma decisão de política.

## Autentique e, em seguida, autorize com base no corpo

O gateway executa duas verificações separadas, e um teste cobre cada falha
isoladamente.

**A autenticação** responde à pergunta "Quem está chamando?" O gateway verifica a
assinatura, `iss`, `aud`e `exp`. Um token de outro emissor falha, mesmo
quando contém todos os escopos; um token emitido para outro recurso também falha
porque o público precisa ser a URL deste gateway. Ambos recebem 401 `invalid_token`.
Uma solicitação sem token recebe 401 sem código de erro, além de `scope` e
`resource_metadata` para que o cliente saiba por onde começar:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**A autorização** responde à pergunta "Este chamador pode fazer o que o corpo solicita?" O gateway
lê o nome da ferramenta no corpo (depois de confirmar que os cabeçalhos correspondem a ele) e
consulta o escopo necessário. `slots:admin` implica `slots:book`, porque
os servidores precisam levar em conta hierarquias de escopos. A ausência de um escopo gera um único
desafio que lista todos os escopos necessários à operação:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Cabeçalhos projetados nunca autorizam. Uma solicitação cujos cabeçalhos indicam
`get_forecast` enquanto o corpo chama `book_slot` falha na verificação dos cabeçalhos antes que
qualquer lógica de escopo seja executada. A identidade do chamador vem apenas da declaração `sub`
do token. O gateway ignora `clientInfo` e encaminha somente uma lista de permissões de
cabeçalhos; assim, um cabeçalho como `X-User: admin` nunca chega ao servidor.

O servidor MCP valida novamente o mesmo token e verifica os escopos outra vez, de modo que uma solicitação
que contorne o gateway ainda não possa fazer mais do que o token permite. Quando o
servidor chama o provedor, usa suas próprias credenciais, nunca o token do usuário.

## Eleve privilégios quando faltar um escopo

Quando o host recebe `403 insufficient_scope`, ele:

1. Lê `scope` do desafio.
2. Solicita a união dos escopos que pediu anteriormente com os escopos
   do desafio. Em Python, `union_scopes()` de `mcp.client.auth.utils` faz isso.
3. Executa o consentimento. O emissor do laboratório chama um callback de consentimento que um teste pode configurar
   para aprovar, recusar ou conceder apenas alguns escopos.
4. Valida `iss` na resposta de autorização em relação ao emissor registrado
   antes de resgatar o código (RFC 9207).
5. Repete a solicitação original uma vez com o novo token e um novo ID de solicitação.

O cliente permite uma única etapa adicional de autorização por servidor e operação. Se o usuário
recusar, o cliente gera `StepUpDeclined`, mantém o token existente e
não solicita novamente para essa operação. As chamadas que o token antigo já
permitia continuam funcionando. Se o emissor conceder apenas alguns dos escopos, a nova tentativa
falha novamente e o cliente para, em vez de entrar em loop.

> [!NOTE]
> O emissor do laboratório não oferece redirecionamento pelo navegador, PKCE, descoberta nem
> registro de cliente. Ele mostra apenas a lógica de consentimento, união `iss`e nova tentativa. Use
> o [exemplo de autorização CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ou um provedor de identidade real para o fluxo completo de código de autorização.

## Propague um trace pelo salto MCP

O host inclui o contexto de trace W3C na `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Cada salto inicia um span filho com o mesmo ID de trace e um novo ID de span:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Os spans do gateway e do servidor são irmãos porque o gateway encaminha o
corpo sem alterações, então `_meta.traceparent` ainda identifica o span do host. Para tornar o
gateway pai do servidor, ele teria que reescrever o corpo que acabou de
validar.

No salto para o provedor, o servidor envia o trace em cabeçalhos HTTP padrão. Ele
encaminha `tracestate` somente quando `traceparent` analisado, e mantém apenas
as chaves de baggage permitidas. Ele remove as propriedades de membro delimitadas por ponto e vírgula
porque a lista de permissões de chaves não autoriza essas propriedades. Isso remove
`user.email` tanto como membro separado quanto como propriedade de `tenant`. Um
`traceparent` malformado não faz a chamada falhar. O servidor inicia um novo trace e descarta
`tracestate`, conforme exige o W3C Trace Context.

## Repita uma solicitação cuja resposta foi perdida sem causar um segundo efeito colateral

Em 2026-07-28, um fluxo de resposta interrompido perde a solicitação em andamento. Não há
reprodução `Last-Event-ID` . O cliente precisa enviar a solicitação novamente com um novo
ID de solicitação, então sua aplicação precisa tornar a repetição segura.

O gateway de teste encaminha uma chamada de `book_slot` reserva, permite que a reserva seja confirmada e
depois retorna um fluxo de eventos vazio. O cliente não recebe resposta e gera
`ResponseLost`. Em seguida, envia os mesmos argumentos, incluindo a mesma
`operation_key`, com um novo ID JSON-RPC. O armazenamento de reservas é indexado pelo chamador
e pela chave da operação, então retorna a primeira reserva com `replayed: true`
em vez de fazer outra reserva. Um teste correspondente mostra que uma chave nova faria duas reservas,
e outro mostra que reutilizar uma chave com argumentos diferentes falha.

> [!TIP]
> Gere a chave da operação uma vez para cada intenção do usuário, antes da primeira
> tentativa, e reutilize-a em todas as repetições dessa intenção.

## Requisitos normativos e prática do laboratório

| Regra | Nível | Fonte | Evidência do laboratório |
| --- | --- | --- | --- |
| Enviar `Mcp-Method` em cada solicitação e `Mcp-Name` em `tools/call`, `resources/read`e `prompts/get` | OBRIGATÓRIO | [Cabeçalhos de solicitação padrão](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Testes de roteamento |
| Rejeitar com 400 um cabeçalho de roteamento ausente ou incompatível e `-32020` | DEVE | [Validação do servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testes de roteamento |
| Um intermediário que depende de cabeçalhos espelhados rejeita uma versão ausente ou anterior | DEVERIA | [Validação do servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testes de versão |
| Os servidores podem anotar parâmetros; os clientes os espelham e descartam ferramentas com anotações inválidas | PODE / DEVE | [Cabeçalhos personalizados de parâmetros de ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` testes |
| Não anotar parâmetros sensíveis | NÃO DEVERIA | [Ferramentas: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` é o único valor anotado |
| Validar os valores dos cabeçalhos em relação ao corpo; encaminhar cabeçalhos não reconhecidos `Mcp-Param-*` cabeçalhos | DEVE | [Comportamento do servidor para cabeçalhos personalizados](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` testes |
| Validar o cabeçalho `Origin` e rejeitar valores inválidos com 403 | DEVE | [Segurança e endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Teste de origem |
| Validar o público do token; retornar 401 para tokens inválidos ou expirados | DEVE | [Tratamento de tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Testes de autenticação |
| Não encaminhar o token do cliente para uma API upstream | NÃO DEVE | [Considerações de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Teste de credenciais do provedor |
| Retornar 403 com `insufficient_scope`, `scope`e `resource_metadata`, listando todos os escopos necessários em um único desafio | DEVERIA | [Erros de escopo insuficiente em tempo de execução](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Testes de escopo |
| Considerar hierarquias de escopos | DEVE | [Fluxo de autorização adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` teste |
| Solicitar a união dos escopos, repetir no máximo algumas vezes e rastrear as tentativas | DEVERIA | [Fluxo de autorização adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Testes de autorização adicional |
| Validar um `iss` presente antes de resgatar o código | DEVE | [Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Testes de RFC 9207 |
| Quando presente, `traceparent`, `tracestate`e `baggage` seguir os formatos W3C | DEVE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Testes de trace |
| Reenviar uma solicitação de um fluxo interrompido com um novo ID de solicitação | DEVE | [Item 9 do changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Testes de resposta perdida |
| Negar ferramentas desconhecidas, permitir apenas cabeçalhos encaminhados, filtrar baggage e usar uma chave de operação | Prática | Este laboratório | Todos os grupos de testes |

## Mapeie as verificações para o Azure API Management (opcional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) apresenta as mesmas verificações como uma política do Azure API
Management, seguindo
[Configure o limite do APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Ele usa `validate-jwt` para autenticação, analisa o corpo com
`preserveContent: true`, compara `Mcp-Method`, `Mcp-Name`e
`Mcp-Param-Region` com o corpo, verifica os escopos do token validado e
encaminha a solicitação com `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` é uma opção eletiva não testada. Ela não foi implantada nem executada. Teste
> em uma instância do API Management que não seja de produção antes de confiar nela. Os testes
> em Python e TypeScript definem o comportamento de referência.

## Diferenças entre SDKs que você notará

- **Anotações inválidas:** O Python gera `InvalidSignature` ao registrar
  a ferramenta. O TypeScript 2.4.0 registra um aviso e a registra mesmo assim, então o teste
  de TypeScript verifica o próprio analisador de anotações do gateway.
- **Verificações de roteamento:** A verificação do Python `classify_inbound_request()` verifica `Mcp-Name`.
  O SDK do TypeScript mantém internas as verificações de presença e nome, então
  `src/gateway.ts` as executa por conta própria.
- **Desafio por token ausente:** Os dois gateways do laboratório não enviam código de erro quando o
  token está ausente, conforme recomendado pela seção 3.1 da RFC 6750. O próprio SDK do TypeScript
  adiciona `requireBearerAuth` adiciona `invalid_token`.
- **Topologia:** O Python executa o gateway, o servidor e o provedor em três listeners
  de loopback. O TypeScript executa apenas o gateway em loopback e chama
  o servidor e o provedor dentro do processo.

## Verifique o comportamento

O Python tem 44 testes em `test_gateway.py`e o TypeScript tem 27 testes em
`test/gateway.test.ts`. Eles são executados offline e usam portas de loopback efêmeras.

| Critério | Teste de Python | Teste de TypeScript |
| --- | --- | --- |
| Uma solicitação válida sem `Mcp-Name` é aceita | `test_tools_list_without_mcp_name_passes` | "A lista de ferramentas sem Mcp-Name é aceita"/"A lista de ferramentas sem Mcp-Name é aceita" |
| `Mcp-Name` é o URI em `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Não portado |
| Mcp-Method ausente ou incompatível `Mcp-Method` recebe 400 e `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "A ausência de Mcp-Method é rejeitada com 400 e -32020", "Mcp-Method incompatível com o corpo é rejeitado" |
| Mcp-Name ausente ou incompatível `Mcp-Name` é rejeitado e não é encaminhado | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name incompatível com o corpo é rejeitado e não é encaminhado", "uma chamada tools/sem Mcp-Name é rejeitada e não é encaminhada" |
| A versão do protocolo é verificada | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "A versão do protocolo ausente resulta em -32020 e uma versão anterior resulta em -32022" |
| Cabeçalhos repetidos, `Origin`e GET são rejeitados | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "Um cabeçalho de roteamento repetido é rejeitado" |
| Uma anotação `Mcp-Param-Region` válida é espelhada e validada | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "O esquema listado contém x-mcp-header e o cliente do SDK o espelha" |
| Uma anotação inválida é rejeitada | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "Anotações x-mcp-header válidas e inválidas" |
| Um cabeçalho/incompatível com o corpo ou ausente `Mcp-Param` é rejeitado | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "Um cabeçalho Region incompatível com o corpo é rejeitado e não é encaminhado", "Um cabeçalho Region ausente é rejeitado" |
| Um cabeçalho `Mcp-Param` não reconhecido é encaminhado e não concede permissões | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Não portado |
| Autenticação: token, emissor, público, validade ou assinatura ausentes | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "Um token ausente resulta em 401 com metadados de recurso e sem código de erro", "Um token do emissor errado resulta em 401 mesmo com todos os escopos", "Um token para outro recurso resulta em 401", "Um token expirado resulta em 401" |
| Autorização: escopos, mantidos separados do emissor | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "Um escopo ausente resulta em 403 insufficient_scope com o escopo a solicitar" |
| Cabeçalhos projetados e `clientInfo` não autorizam | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "Cabeçalhos projetados não autorizam: os cabeçalhos indicam uma ferramenta permitida, mas o corpo indica outra", "A identidade vem do token, não de clientInfo nem de um cabeçalho" |
| O servidor verifica os escopos novamente | `test_server_rechecks_scope_when_gateway_bypassed` | "O servidor verifica os escopos novamente quando o gateway é contornado" |
| Autorização adicional: desafio, consentimento, união, uma repetição | `test_step_up_challenge_consent_union_and_single_retry` | "Desafio, consentimento, união dos escopos e uma repetição" |
| A recusa da autorização adicional mantém o acesso existente e não entra em loop | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "A recusa mantém o acesso existente e não entra em loop" |
| As repetições da autorização adicional têm um limite | `test_step_up_bounded_when_issuer_grants_subset` | "As repetições têm um limite quando o emissor concede apenas um subconjunto" |
| RFC 9207 `iss` é verificado antes da troca do código | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: um iss incorreto ou ausente interrompe o fluxo antes da troca do token" |
| Mesmo ID de trace e vínculos de parentesco corretos com o provedor | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "Mesmo ID de trace, novos IDs de span, tracestate mantido, baggage sensível descartado" |
| `tracestate` mantido, baggage sensível descartado, token do usuário não encaminhado | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "Mesmo ID de trace, novos IDs de span, tracestate mantido, baggage sensível descartado" |
| Um `traceparent` malformado inicia um novo trace | `test_malformed_traceparent_starts_new_trace_not_rejected` | "Um traceparent malformado inicia um novo trace em vez de fazer a chamada falhar" |
| Resposta perdida: novo ID, mesma chave, um efeito colateral, nenhum `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "Novo ID de solicitação, mesma chave de operação, uma reserva" |
| Uma resposta perdida sem tentativas restantes gera `ResponseLost` | `test_fresh_key_retry_would_double_book` | "uma resposta perdida é apresentada como ResponseLost quando as tentativas se esgotam" |
| Uma chave nova cria duas reservas, e uma chave reutilizada com novos argumentos falha | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Não portado |
| A saída de demonstração documentada corresponde | `test_documented_demo_output` | Não aplicável |

## O que este laboratório não aborda

- Um provedor de identidade real, redirecionamentos do navegador, PKCE, servidor de autorização
  descoberta, registro de cliente e tokens de atualização.
- Um SDK e exportador do OpenTelemetry. O laboratório registra spans na memória para que os testes
  possam verificá-los.
- Cache de respostas no gateway. Verifique o resultado de cada `cacheScope` antes que um
  intermediário compartilhado o armazene em cache.
- A extensão Tasks, limitação de taxa e gerenciamento de chaves em produção.

## Proveniência das fontes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, e
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rejeita como inválido `x-mcp-header` no registro) e
  `src/mcp/client/auth/utils.py` (`union_scopes` e
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) e
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Os padrões do laboratório seguem `02-Security/samples/cimd-dcr-auth` neste
  repositório, sem alterá-lo.
- [transporte Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  e o [changelog de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), e
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Voltar às [lições de Tópicos avançados](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->