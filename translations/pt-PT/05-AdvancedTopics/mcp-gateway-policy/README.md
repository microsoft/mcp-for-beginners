# Política do gateway: autorizar o pedido que o gateway realmente encaminha

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Muitas implementações de MCP colocam um gateway à frente do servidor. O gateway encaminha,
limita a taxa e autoriza o tráfego, muitas vezes sem analisar JSON. Desde
2026-07-28, os clientes HTTP copiam o método JSON-RPC, o nome da ferramenta ou do recurso,
e os argumentos selecionados da ferramenta para cabeçalhos HTTP, para que os gateways possam fazer isto
de forma eficiente. Esses cabeçalhos são afirmações feitas pelo cliente, não factos. Neste laboratório,
vai criar um gateway que prova que os cabeçalhos correspondem ao corpo, autentica o
token e, em seguida, autoriza com base no token e no corpo que encaminha, nunca apenas
com base num cabeçalho.

Imagine a receção de um edifício de escritórios. O seu autocolante de visitante diz «3.º andar,
reunião com o Sam». O segurança verifica se o autocolante corresponde à reserva no
registo de visitantes, verifica o seu cartão de identificação e decide com base na reserva e no cartão de
identificação. Se o autocolante não corresponder à reserva, terá de voltar à receção,
e um autocolante, por si só, nunca abre uma porta.

## Objetivos de aprendizagem

- Verifique `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, e `Mcp-Param-*`
  o corpo JSON-RPC, e rejeite qualquer discrepância com HTTP 400 e `-32020`.
- Anote um argumento não secreto da ferramenta com `x-mcp-header`, e reconheça as
  anotações proibidas pela especificação.
- Mantenha a autenticação (da assinatura, do emissor, do público-alvo e da validade) separada da
  autorização (dos âmbitos), e prove que os cabeçalhos projetados nunca concedem acesso.
- Devolva um `403 insufficient_scope` desafio e, em seguida, execute uma elevação de privilégios limitada que
  solicita a união dos âmbitos e trata o caso em que o utilizador recusa.
- Transporte o contexto de rastreio W3C `traceparent`, `tracestate`, e `baggage` ao longo do salto MCP até um
  fornecedor a jusante, e elimine os dados sensíveis pelo caminho.
- Repita uma escrita cuja resposta se perdeu, com um novo ID de pedido e a mesma
  chave de operação, para que a escrita ocorra uma única vez.

## Pré-requisitos

Conclua [Saudação MCP protegida por OAuth](../mcp-oauth2-demo/README.md),
[Encaminhar pedidos de ferramentas MCP](../mcp-routing/README.md), e
[Pedidos sem estado e identificadores explícitos](../../03-GettingStarted/17-stateless-core/README.md).
O [exemplo de autorização CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
apresenta as verificações de cabeçalho e RFC 9207 que servem de base a este laboratório.

| Linguagem | Ambiente de execução | SDK fixado | Instruções |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solução em Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` e `@modelcontextprotocol/client` 2.4.0 | [Solução em TypeScript](solution/typescript/README.md) |

Não precisa de uma subscrição de cloud, de um fornecedor de identidade real nem de credenciais de
produção. Tudo é executado em `127.0.0.1` com um emissor local cuja chave de assinatura
é pública de propósito, por isso nunca a reutilize. A política do Azure API Management
no final desta lição é uma atividade opcional e não testada.

## Fluxo do pedido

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
| Gateway | `gateway.py` | `src/gateway.ts` | Valida, autentica e autoriza, regista um span e encaminha exatamente os bytes que verificou. |
| Servidor MCP | `server.py` | `src/server.ts` | Expõe `get_forecast(region)` e `book_slot(operation_key, region, slot)`, volta a verificar os âmbitos e chama o fornecedor. |
| Cliente anfitrião | `client.py` | `src/client.ts` | Replica os cabeçalhos, solicita a elevação dos âmbitos, propaga o contexto de rastreio e repete pedidos com respostas perdidas em segurança. |
| Emissor do laboratório | `tokens.py` | `src/tokens.ts` | Emite e verifica tokens HS256 e executa um fluxo simulado de consentimento e troca de código. |

## Executar o laboratório

A partir de [`solution/python`](solution/python/README.md), instale o SDK fixado e
execute o cliente anfitrião. Este inicia o fornecedor, o servidor MCP e o gateway
em portas de loopback livres.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Resultado esperado:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Resultado | O que demonstra |
| --- | --- |
| `tools/list` | Nenhuma das ferramentas está excluída, pelo que ambas as `x-mcp-header` anotações são válidas. |
| `same_trace` | O span do servidor partilha o ID de rastreio do anfitrião. |
| `provider hop` | O anfitrião enviou `tenant=contoso,user.email=alice@example.com`. Apenas o elemento da lista de permissões `tenant` chegou ao fornecedor. |
| `step-up consent` | O token tinha `forecast:read`. O `book_slot` desafio solicitou `slots:book`, e o cliente pediu a união de ambos. |
| `book_slot` | O gateway descartou a primeira resposta depois de a reserva ter sido confirmada. A repetição usou um novo ID de pedido e a mesma chave de operação, pelo que o armazenamento reproduziu a reserva em vez de criar uma segunda. |

A solução em TypeScript só tem testes. A partir de
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Verificar os cabeçalhos de encaminhamento em relação ao corpo

Um cliente Streamable HTTP envia estes cabeçalhos em cada POST. Um gateway pode
lê-los sem analisar JSON, pelo que tem primeiro de provar que são verdadeiros.

| Cabeçalho | Origem no corpo | Obrigatório em |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Todos os pedidos |
| `Mcp-Method` | `method` | Todos os pedidos |
| `Mcp-Name` | `params.name` | `tools/call` e `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Um método que não identifica nada, como `tools/list` ou `server/discover`, não tem
`Mcp-Name`, pelo que o gateway aceita-o:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Comece com um pedido válido e altere um elemento; o gateway rejeita-o
antes de encaminhar seja o que for. Estes são os mesmos casos negativos que o
[exemplo de segurança 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
envia ao servidor:

| Alteração a um pedido válido | Resultado | Teste Python |
| --- | --- | --- |
| Remova `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Envie `Mcp-Method: tools/list` com um `tools/call` corpo | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Envie `tools/call` sem `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Envie `resources/read` com `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Remova `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Envie `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` com `data.supported` | `test_older_protocol_version_rejected_400_32022` |

O pedido válido `tools/list` acima, sem `Mcp-Name`, é
`test_tools_list_without_mcp_name_passes`.

Para `resources/read`, `Mcp-Name` transporta o URI, por exemplo
`Mcp-Name: forecast://regions`. Um valor que não possa ser transmitido como ASCII simples usa o
marcador `=?base64?...?=` , e o gateway descodifica-o antes de o comparar.

O gateway executa as verificações por uma ordem fixa, e cada falha interrompe o
pedido antes de qualquer encaminhamento:

1. Rejeite um pedido de browser `Origin` (403), um corpo que não seja JSON (415)ou um corpo com mais de
   64 KB (413).
2. Autentique o token bearer (401).
3. Analise um pedido JSON-RPC (`-32700` ou `-32600`).
4. Rejeite um cabeçalho de encaminhamento repetido, a ausência de `MCP-Protocol-Version`
   (`-32020`)ou uma versão não suportada pelo gateway (`-32022`).
5. Verifique `Mcp-Method` e `Mcp-Name` em relação ao corpo (`-32020`).
6. Procure a ferramenta ou o método na política do gateway. Tudo o que não estiver listado é
   403 `access_denied`.
7. Verifique cada cabeçalho `Mcp-Param-*` em relação aos argumentos da ferramenta (`-32020`).
8. Verifique os âmbitos (403 `insufficient_scope`).
9. Registe um span do gateway e encaminhe os bytes validados.

Um cabeçalho que não corresponda ao corpo resulta em HTTP 400 e num erro JSON-RPC,
por exemplo:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Espelhe um argumento não secreto com `Mcp-Param-Region`

Um servidor pode pedir aos clientes que copiem um argumento da ferramenta para um `Mcp-Param-{Name}`
cabeçalho. A região da previsão meteorológica não é secreta, por isso o servidor Python anota-a:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` e devolve este esquema de propriedades; o cliente envia então
`Mcp-Param-Region: north` em cada chamada:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

A especificação considera inválida uma anotação quando o respetivo valor está vazio, não é
um token RFC 9110 ou coincide com outra anotação sem distinção entre maiúsculas e minúsculas. Também é
inválida numa `number`, `object`ou `array` propriedade
acessível através de `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
ou `$ref`. Os clientes têm de remover da lista de ferramentas qualquer ferramenta com uma anotação inválida.
O SDK Python vai mais longe e recusa-se a registar a ferramenta.

> [!IMPORTANT]
> Os proxies, os balanceadores de carga e os registos podem ver os valores dos cabeçalhos. Nunca anote uma
> palavra-passe, chave de API, token ou dados pessoais. A especificação diz que os servidores
> **NÃO DEVEM** fazê-lo.

O gateway também encaminha um cabeçalho `Mcp-Param-*` que não reconhece, conforme exige a
especificação, mas esse cabeçalho nunca altera uma decisão de política.

## Autenticar e, em seguida, autorizar com base no corpo

O gateway executa duas verificações separadas, e um teste cobre cada falha
individualmente.

**A autenticação** responde à pergunta «Quem está a chamar?». O gateway verifica a
assinatura, `iss`, `aud`e `exp`. Um token de outro emissor falha, mesmo
que inclua todos os âmbitos, e um token emitido para outro recurso falha
porque o público-alvo tem de ser o URL deste gateway. Ambos resultam em 401 `invalid_token`.
Um pedido sem token resulta em 401 sem código de erro, além de `scope` e
`resource_metadata` para que o cliente saiba por onde começar:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**A autorização** responde à pergunta «Este autor da chamada pode fazer o que o corpo pede?». O gateway
lê o nome da ferramenta no corpo (depois de confirmar que os cabeçalhos correspondem a esse nome,) e
procura o âmbito necessário. `slots:admin` implica `slots:book`, porque os
servidores têm de ter em conta as hierarquias de âmbitos. A ausência de um âmbito resulta num único
desafio que enumera todos os âmbitos necessários para a operação:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Os cabeçalhos projetados nunca autorizam. Um pedido cujos cabeçalhos indicam
`get_forecast` enquanto o corpo chama `book_slot` falha na verificação dos cabeçalhos antes de
qualquer lógica de âmbitos ser executada. A identidade do autor da chamada provém apenas da `sub`
declaração do token. O gateway ignora `clientInfo` e encaminha apenas uma lista de permissões de
cabeçalhos, pelo que um cabeçalho como `X-User: admin` nunca chega ao servidor.

O servidor MCP volta a validar o mesmo token e a verificar os âmbitos, pelo que um pedido
que contorne o gateway continua sem poder fazer mais do que o token permite. Quando o
servidor chama o fornecedor, usa as suas próprias credenciais, nunca o token do utilizador.

## Solicitar mais permissões quando falta um âmbito

Quando o anfitrião recebe `403 insufficient_scope`, faz o seguinte:

1. Lê `scope` do desafio.
2. Solicita a união dos âmbitos pedidos anteriormente com os âmbitos do
   desafio. Em Python, `union_scopes()` de `mcp.client.auth.utils` faz isto.
3. Executa o consentimento. O emissor do laboratório chama uma função de retorno de chamada de consentimento que um teste pode configurar
   para aprovar, recusar ou conceder apenas alguns âmbitos.
4. Valida `iss` na resposta de autorização, face ao emissor registado
   antes de trocar o código (RFC 9207).
5. Repete o pedido original uma vez, com o novo token e um novo ID de pedido.

O cliente permite uma única autorização adicional por servidor e operação. Se o utilizador
recusar, o cliente gera `StepUpDeclined`, mantém o token existente e
não volta a pedir autorização para essa operação. As chamadas já permitidas pelo token antigo
continuam a funcionar. Se o emissor conceder apenas alguns dos âmbitos, a repetição
falha novamente e o cliente para, em vez de entrar num ciclo.

> [!NOTE]
> O emissor de laboratório não inclui redirecionamento no navegador, PKCE, descoberta ou registo de clientes.
> Apresenta apenas a lógica de consentimento, união de âmbitos, `iss`e repetição. Utilize
> o [exemplo de autorização CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> ou um fornecedor de identidade real para o fluxo completo do código de autorização.

## Transportar um rastreio através do salto MCP

O anfitrião inclui o contexto de rastreio W3C no `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Cada salto inicia um span filho com o mesmo ID de rastreio e um novo ID de span:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Os spans do gateway e do servidor são irmãos porque o gateway encaminha o
corpo sem alterações, pelo que `_meta.traceparent` continua a identificar o span do anfitrião. Para tornar o
gateway no pai do servidor, teria de reescrever o corpo que acabou de
validar.

No salto para o fornecedor, o servidor envia o rastreio nos cabeçalhos HTTP padrão. Encaminha
apenas `tracestate` quando `traceparent` analisado, e mantém apenas
as chaves de baggage permitidas. Remove as propriedades de membros separadas por ponto e vírgula
porque a lista de permissões de chaves não autoriza essas propriedades. Isto remove
`user.email` tanto como membro separado como propriedade de `tenant`. Um
`traceparent` inválido não faz a chamada falhar. O servidor inicia um novo rastreio e remove
`tracestate`, conforme exigido pelo W3C Trace Context.

## Repetir um pedido cuja resposta se perdeu sem provocar um segundo efeito secundário

Em 2026-07-28, um fluxo de resposta interrompido perde o pedido em curso. Não há
reprodução `Last-Event-ID` automática. O cliente tem de enviar novamente o pedido com um novo
ID de pedido, pelo que a aplicação tem de tornar a repetição segura.

O gateway de teste encaminha uma chamada `book_slot` , permite que a reserva seja confirmada e
depois devolve um fluxo de eventos vazio. O cliente não recebe resposta e gera
`ResponseLost`. Em seguida, envia os mesmos argumentos, incluindo a mesma
`operation_key`, com um novo ID JSON-RPC. O repositório de reservas é indexado pelo autor da chamada
e pela chave da operação, pelo que devolve a primeira reserva com `replayed: true`
em vez de efetuar outra reserva. Um teste correspondente mostra que uma chave nova criaria
duas reservas, e outro mostra que reutilizar uma chave com argumentos diferentes falha.

> [!TIP]
> Gere a chave da operação uma única vez por intenção do utilizador, antes da primeira
> tentativa, e reutilize-a em todas as repetições dessa intenção.

## Requisitos normativos e práticas do laboratório

| Regra | Nível | Origem | Evidência do laboratório |
| --- | --- | --- | --- |
| Enviar `Mcp-Method` em todos os pedidos e `Mcp-Name` em `tools/call`, `resources/read`, e `prompts/get` | OBRIGATÓRIO | [Cabeçalhos de pedido padrão](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Testes de encaminhamento |
| Rejeitar com 400 um cabeçalho de encaminhamento em falta ou incompatível e `-32020` | TEM DE | [Validação do servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testes de encaminhamento |
| Um intermediário que dependa de cabeçalhos espelhados rejeita uma versão ausente ou mais antiga | DEVE | [Validação do servidor](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Testes de versão |
| Os servidores podem anotar parâmetros; os clientes espelham as anotações e descartam ferramentas com anotações inválidas | PODE / TEM DE | [Cabeçalhos personalizados provenientes dos parâmetros da ferramenta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` de testes |
| Não anotar parâmetros sensíveis | NÃO DEVE | [Ferramentas: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` é o único valor anotado |
| Validar os valores dos cabeçalhos face ao corpo; encaminhar `Mcp-Param-*` cabeçalhos não reconhecidos | TEM DE | [Comportamento do servidor para cabeçalhos personalizados](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` de testes |
| Validar o cabeçalho `Origin` e rejeitar com 403 um valor inválido | TEM DE | [Segurança e ponto final](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Teste de origem |
| Validar o público do token; devolver 401 para um token inválido ou expirado | TEM DE | [Gestão de tokens](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Testes de autenticação |
| Não transmitir o token do cliente a uma API a montante | NÃO DEVE | [Considerações de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Teste das credenciais do fornecedor |
| Devolver 403 com `insufficient_scope`, `scope`, e `resource_metadata`, enumerando todos os âmbitos necessários num único desafio | DEVE | [Erros de âmbito insuficiente em tempo de execução](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Testes de âmbitos |
| Ter em conta as hierarquias de âmbitos | TEM DE | [Fluxo de autorização adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` de teste |
| Solicitar a união dos âmbitos, repetir no máximo algumas vezes e acompanhar as tentativas | DEVE | [Fluxo de autorização adicional](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Testes de autorização adicional |
| Validar um `iss` presente antes de trocar o código | TEM DE | [Validação da resposta de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Testes RFC 9207 |
| Quando presente, `traceparent`, `tracestate`, e `baggage` seguir os formatos W3C | TEM DE | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Testes de rastreio |
| Reemitir um pedido de um fluxo interrompido com um novo ID de pedido | TEM DE | [Item 9 do registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Testes de respostas perdidas |
| Negar ferramentas desconhecidas, permitir apenas cabeçalhos encaminhados, filtrar baggage e utilizar uma chave de operação | Prática | Este laboratório | Todos os grupos de testes |

## Mapear as verificações para o Azure API Management (opcional)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) apresenta as mesmas verificações sob a forma de um esboço de política do Azure API
Management, seguindo
[Configurar o limite do APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Utiliza `validate-jwt` para autenticação, analisa o corpo com
`preserveContent: true`, compara `Mcp-Method`, `Mcp-Name`, e
`Mcp-Param-Region` com o corpo, verifica os âmbitos do token validado e
encaminha o pedido com `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` é uma opção não testada. Não foi implementada nem executada. Teste
> numa instância não produtiva do API Management antes de confiar nela. Os
> testes em Python e TypeScript definem o comportamento de referência.

## Diferenças entre SDKs que irá notar

- **Anotações inválidas:** O Python gera `InvalidSignature` quando regista
  a ferramenta. O TypeScript 2.4.0 regista um aviso e, mesmo assim, regista a ferramenta, pelo que o
  teste de TypeScript verifica o próprio analisador de anotações do gateway.
- **Verificações de encaminhamento:** O `classify_inbound_request()` do Python verifica `Mcp-Name`.
  O SDK de TypeScript mantém internamente as verificações de presença e de nome, pelo que
  `src/gateway.ts` as executa por si próprio.
- **Desafio por falta de token:** Ambos os gateways do laboratório não enviam qualquer código de erro quando o
  token está em falta, conforme recomendado pela secção 3.1 da RFC 6750. O
  próprio `requireBearerAuth` do SDK de TypeScript acrescenta `invalid_token`.
- **Topologia:** O Python executa o gateway, o servidor e o fornecedor como três
  processos a escutar em loopback. O TypeScript executa apenas o gateway em loopback e chama
  o servidor e o fornecedor no próprio processo.

## Verificar o comportamento

O Python tem 44 testes em `test_gateway.py`, e o TypeScript tem 27 testes em
`test/gateway.test.ts`. São executados sem ligação à rede e utilizam portas loopback efémeras.

| Critério | Teste de Python | Teste de TypeScript |
| --- | --- | --- |
| Um pedido válido sem `Mcp-Name` é aceite | `test_tools_list_without_mcp_name_passes` | «tools/list sem Mcp-Name é aceite» |
| `Mcp-Name` é o URI em `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Não implementado |
| Em falta ou incompatível `Mcp-Method` recebe 400 e `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | «Mcp-Method em falta é rejeitado com 400 e -32020», «Mcp-Method que não corresponde ao corpo é rejeitado» |
| Em falta ou incompatível `Mcp-Name` é rejeitado e não é encaminhado | `test_missing_mcp_name_on_tools_call_rejected` | «Mcp-Name que não corresponde ao corpo é rejeitado e não é encaminhado», «uma chamada tools/sem Mcp-Name é rejeitada e não é encaminhada» |
| A versão do protocolo é verificada | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | «a versão do protocolo em falta resulta em -32020 e uma versão anterior resulta em -32022» |
| Cabeçalhos repetidos, `Origin`, e GET são rejeitados | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | «um cabeçalho de encaminhamento repetido é rejeitado» |
| Uma anotação `Mcp-Param-Region` válida é espelhada e validada | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | «o esquema listado inclui x-mcp-header e o cliente do SDK espelha-o» |
| Uma anotação inválida é rejeitada | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | «anotações x-mcp-header válidas e inválidas» |
| Um cabeçalho/incompatível com o corpo ou em falta `Mcp-Param` é rejeitado | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | «um cabeçalho Region que não corresponde ao corpo é rejeitado e não é encaminhado», «um cabeçalho Region em falta é rejeitado» |
| Um cabeçalho `Mcp-Param` não reconhecido é encaminhado e não concede permissões | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Não implementado |
| Autenticação: token em falta, emissor, público, expiração, assinatura | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | «um token em falta resulta em 401 com metadados do recurso e sem código de erro», «um token de um emissor incorreto resulta em 401 mesmo com todos os âmbitos», «um token destinado a outro recurso resulta em 401», «um token expirado resulta em 401» |
| Autorização: âmbitos, mantidos separados do emissor | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | «um âmbito em falta resulta em 403 insufficient_scope com o âmbito a solicitar» |
| Cabeçalhos projetados e `clientInfo` não concedem autorização | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | «os cabeçalhos projetados não concedem autorização: os cabeçalhos indicam uma ferramenta permitida, o corpo indica outra», «a identidade provém do token, não de clientInfo nem de um cabeçalho» |
| O servidor volta a verificar os âmbitos | `test_server_rechecks_scope_when_gateway_bypassed` | «o servidor volta a verificar os âmbitos quando se contorna o gateway» |
| Autorização adicional: desafio, consentimento, união, uma repetição | `test_step_up_challenge_consent_union_and_single_retry` | «desafio, consentimento, união de âmbitos e uma repetição» |
| A recusa da autorização adicional mantém o acesso existente e não cria um ciclo | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | «a recusa mantém o acesso existente e não cria um ciclo» |
| As repetições da autorização adicional são limitadas | `test_step_up_bounded_when_issuer_grants_subset` | «as repetições são limitadas quando o emissor concede apenas um subconjunto» |
| RFC 9207 `iss` é verificado antes da troca do código | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | «RFC 9207: um iss incorreto ou em falta interrompe o processo antes da troca do token» |
| O mesmo ID de rastreio e as relações de parent corretas até ao fornecedor | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | «o mesmo ID de rastreio, novos IDs de span, tracestate mantido, baggage sensível removido» |
| `tracestate` mantido, baggage sensível removido, token do utilizador não encaminhado | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | «o mesmo ID de rastreio, novos IDs de span, tracestate mantido, baggage sensível removido» |
| Um `traceparent` malformado inicia um novo rastreio | `test_malformed_traceparent_starts_new_trace_not_rejected` | «um traceparent malformado inicia um novo rastreio em vez de fazer a chamada falhar» |
| Resposta perdida: novo ID, mesma chave, um efeito secundário, sem `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | «novo ID de pedido, mesma chave de operação, uma reserva» |
| Uma resposta perdida sem tentativas restantes gera `ResponseLost` | `test_fresh_key_retry_would_double_book` | «uma resposta perdida é apresentada como ResponseLost quando as tentativas se esgotam» |
| Uma chave nova regista duas vezes, e uma chave reutilizada com argumentos novos falha | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Não implementado |
| O resultado de demonstração documentado corresponde ao esperado | `test_documented_demo_output` | Não aplicável |

## O que este laboratório não abrange

- Um fornecedor de identidade real, redirecionamentos do browser, PKCE, um servidor de autorização
  descoberta, registo de cliente e tokens de atualização.
- Um SDK e exportador OpenTelemetry. O laboratório regista spans em memória para que os testes
  possam fazer asserções sobre eles.
- Armazenamento em cache das respostas no gateway. Verifique o `cacheScope` de cada resultado antes de um
  intermediário partilhado o armazenar em cache.
- A extensão Tasks, limitação da taxa de pedidos e gestão de chaves em produção.

## Proveniência das fontes

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, e
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (rejeita um valor inválido `x-mcp-header` no registo) e
  `src/mcp/client/auth/utils.py` (`union_scopes` e
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) e
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Os padrões do laboratório seguem `02-Security/samples/cimd-dcr-auth` neste
  repositório, sem o alterar.
- [Transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  e o [registo de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), e
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Regressar às [lições sobre Tópicos avançados](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->