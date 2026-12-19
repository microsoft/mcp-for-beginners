# Cartão de migração de Rust

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilize este cartão para migrar um par MCP Rust da revisão 2025-11-25 para
2026-07-28 com o SDK oficial, `rmcp` 3.12.1. Abrange a forma como um cliente
seleciona uma revisão, os tipos de resposta compatíveis com MRTR e onde reside o estado do servidor.
Não inclui exercícios de extensões.

As ligações para o código-fonte apontam para a
[`rmcp-v3.12.1` etiqueta](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Os caminhos são relativos a `crates/rmcp/src`.

## Escolher o ponto de entrada

- **Cliente.** `ServiceExt::serve` continua a executar o `initialize`
  handshake (`service/client.rs`, linha 746). Para comunicar com 2026-07-28, invoque
  `ClientServiceExt::serve_with_lifecycle` (linha 768) com uma
  `ClientLifecycleMode` (linhas 749–762). As
  [notas de lançamento de rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dizem que os clientes «aderem explicitamente a este ciclo de vida com `serve_with_lifecycle` e
  `ClientLifecycleMode::Discover` ou `Auto`".
- **Servidor.** Devolva as versões suportadas a partir de
  `ServerHandler::supported_protocol_versions`. Se a lista não incluir uma versão
  com um handshake, o rmcp rejeita `initialize` com `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, linhas 478–505). Em
  HTTP, utilize `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (com o nome alterado de `with_stateful_mode` em
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Como Discover e Auto selecionam uma revisão

Ambos os modos enviam `server/discover` primeiro, através de `discover_startup`
(`service/client.rs`, linhas 1070–1190):

- O `_meta` do pedido designa cada elemento de `preferred_versions` por sua vez.
  A versão em `ClientConfig::with_protocol_version` não é utilizada aqui.
- Numa `DiscoverResult`, o rmcp escolhe a primeira versão preferida que o
  servidor indica (`select_protocol_version`, linha 326). Se nenhuma corresponder,
  devolve `NoCompatibleProtocolVersion` (linha 1126). Um
  `preferred_versions` vazio devolve `NoPreferredProtocolVersion` (linha 1083).
- Em `-32022`, o rmcp tenta novamente com a versão preferida seguinte que o erro
  `data.supported` indica, ou devolve `NoCompatibleProtocolVersion`
  (linha 1169).
- Uma resposta de sucesso que não seja um `DiscoverResult`, como `{}`, devolve
  `ExpectedInitResult` (linha 1143). Nenhum dos modos recorre a uma alternativa.
- Qualquer outro erro JSON-RPC correlacionado marca o par como legado (linha 1187),
  exceto `-32021` e `-32020`, que são rejeições modernas
  (`is_modern_rejection_code`, linha 973). Os erros de transporte são devolvidos, não
  tratados como legado.
- Em Streamable HTTP, uma resposta 4xx a `server/discover` torna-se um erro JSON-RPC correlacionado. O rmcp mantém o erro do próprio servidor ou sintetiza
  para um corpo vazio ou de texto simples. Os códigos 401 e 403 continuam a ser erros de transporte `-32600`
  linhas 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Os modos diferem apenas no que acontece a seguir).

linhas 886–964 (`service/client.rs`,
Nunca envia):

- **`Initialize`** . Executa o `server/discover`handshake com a `initialize`
  versão. `ClientConfig` devolve o erro de um par legado:
- **`Discover { preferred_versions }`** «O modo Discover não recorre a uma alternativa»
  linha 902 (. Não tem um tempo limite integrado,)por isso continua à espera de um par que não responde.
  executa
- **`Auto { preferred_versions, legacy_version }`** após uma resposta legada. Se isso falhar, devolve `initialize` com ambos os
  erros `LegacyFallbackFailed` linhas 924–937
  . Também recorre a uma alternativa se o par não responder dentro de (10 segundos), linha 764
  , e depois ignora uma (`DEFAULT_AUTO_DISCOVER_TIMEOUT`resposta Discover tardia)linhas 939–951
  . A alternativa (utiliza)se for `initialize` , caso contrário, o
  `legacy_version` versão `Some`linhas 926–928 e 941–943 `ClientConfig` A
  (versão é, por predefinição,).

, que corresponde a `ClientConfig` , linhas 156–159 e 176 `ProtocolVersion::LATEST`. Essa revisão não tem
2026-07-28 (`model.rs`handshake, por isso uma)alternativa sem versão fixada envia
com `Auto` . Fixe-a com `initialize` , linha 201
`"protocolVersion": "2026-07-28"`. O tempo limite de 10 segundos não pode ser configurado através de
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`linha 862)Seleção medida
`serve_with_lifecycle` (Testámos todos os modos com os pares congelados da lição, utilizando o).

### exemplo da

solução Rust sem estado `lifecycle`
As primeiras cinco linhas utilizam
[. As linhas HTTP](../../17-stateless-core/solution/rust/README.md).
utilizam `legacy_peer.py --discover-error <reply>`. Uma data é a revisão que
foi `http_peer.py --discover-status <status>`indicada; qualquer outro valor corresponde ao erro de arranque.
produziu o mesmo resultado, com ou sem uma versão fixada `peer_info().protocol_version` Resposta do par
Nenhum resultado após 20 s `Auto` 2025-11-25 após 10 s
`legacy_version`.

| HTTP 400, corpo vazio | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| Servidor Rust 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| Fixar a versão é importante na comunicação, não nesta tabela. Ao recorrer à alternativa, sem fixar a versão | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| envia | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| com | `-32022` | 2026-07-28 | 2026-07-28 |

, e, com a versão fixada, `Auto`
envia 2025-11-25. `initialize` O que isto significa para o seu cliente: `"protocolVersion": "2026-07-28"`recua para uma versão anterior perante qualquer erro que pareça legado, incluindo `Auto`
e

, e também perante um par lento. Após o arranque, verifique

- `Auto` e registe ou recuse uma versão anterior. `-32602` não recua para uma versão anterior perante HTTP 401 ou 403, pelo que uma camada de autenticação não o pode forçar
  `-32000`a utilizar o handshake legado.
  `peer_info().protocol_version` nunca recua para uma versão anterior, mas não termina por tempo limite quando um par não responde.
- `Auto` Envolva
  em
- `Discover` Um
  cliente não consegue contactar um servidor que suporte apenas 2026-07-28. `serve_with_lifecycle` O cliente HTTP Rust existente utiliza Discover `tokio::time::timeout`.
- na lição 06 invoca `Initialize` com

## em

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ao longo de `serve_with_lifecycle` linhas 20–27
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
. Imprime a revisão `StreamableHttpClientTransport` (selecionada a partir de)linhas 32 e 40
. A sua `peer_info()` (invocação)linhas 14–18
`with_protocol_version(V_2026_07_28)` não afeta (a seleção do Discover.) Como não tem alternativa, falha com todos os pares legados. Com
, termina com

para uma resposta 400 vazia,
`http_peer.py`para `-32600` 401 e `AuthRequired` para 403. O teste de fumo verifica que os
pedidos são `InsufficientScope` , depois
, com `server/discover`, `tools/list`, por pedido `tools/call`e sem
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`A lição 17 do servidor devolve apenas resultados. Não testa `_meta`nem
`Mcp-Session-Id`.

## Manter o estado fora do processador por pedido

- **As notas de lançamento de rmcp-v3.0.0 dizem: «O RMCP cria um processador novo para cada.** `ServerHandler::call_tool` pedido, pelo que o estado persistente tem de residir fora do processador.» A `CallToolResponse`documentação acrescenta que os pedidos 2026-07-28 «são sempre
  `CallToolResult` (`handler/server.rs`processados sem estado», independentemente da configuração da sessão legada). `get_prompt` , linhas 227–230
  `read_resource` O servidor da lição 17 mantém os seus cestos num `GetPromptResponse` e `ReadResourceResponse`
  (clona-o para cada processador na fábrica de serviços). `CallToolResponse` em `Complete`, `InputRequired`Cada identificador está associado ao cliente que o criou, pelo que um cliente que se mova
  `Task` (`model/mrtr.rs`entre réplicas mantém o seu cesto, e os outros clientes não o podem utilizar.)Nível e extensões `CallToolResult` Rust é de nível 1 na
  `.into()` (lista de SDKs)A `input_required` página dos níveis dos SDKs
  (`handler/server.rs`afirma que os SDKs de nível 1 «implementam todas as funcionalidades não experimentais» e que).
- **«as extensões do protocolo.** `RunningService::call_tool` como Tasks e MCP Apps `input_required` não são obrigatórias para nenhum
  nível». O rmcp 3.12.1 tem tipos para a `ClientHandler`extensão, mas esta lição não a testa. Não afirme que Rust suporta extensões `DEFAULT_MRTR_MAX_ROUNDS` (10)com base neste cartão.
  Executar o exercício com pares antigos `CallToolResult` (`service/client.rs`O
  `model/mrtr.rs`exercício Rust com pares antigos). `Peer::call_tool` executa os testes de pares antigos e modernos da lição com os pares Python congelados. Em
  , execute (e espere 13 testes aprovados em quatro binários.)Os testes confirmam a tabela de seleção medida e acrescentam:
  `call_tool_once` (devolve o erro do par legado após enviar apenas).

, por isso nunca recua silenciosamente para uma versão anterior. `Complete` Cartão de migração de Rust
`InputRequired` Esta lição tem como alvo a `Task`.

## especificação MCP 2026-07-28

Utilize este cartão para migrar um par MCP Rust da revisão 2025-11-25 para
2026-07-28 com o SDK oficial,
`StreamableHttpServerConfig` 3.12.1. Abrange a forma como um cliente
seleciona uma revisão, os tipos de resposta compatíveis com MRTR e onde reside o estado do servidor.
(`transport/streamable_http_server/tower.rs`Não inclui exercícios de extensões.).

As ligações para o código-fonte apontam para a `Store` (etiqueta
`Arc<Mutex<HashMap>>`) Os caminhos são relativos a
(`replica_app` Escolher o ponto de entrada
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Cliente
continua a executar o

## handshake

, linha 746 [. Para comunicar com 2026-07-28, invoque](https://modelcontextprotocol.io/docs/sdk).
linha 768 [com uma](https://modelcontextprotocol.io/community/sdk-tiers)
linhas 749–762
. As (notas de lançamento de rmcp-v3.0.0) dizem que os clientes «aderem explicitamente a este ciclo de vida com
e `io.modelcontextprotocol/tasks`
ou
Servidor

## Devolva as versões suportadas a partir de

. Se a lista não incluir uma versão [com um handshake, o rmcp rejeita](../solution/rust/README.md) com
, linhas 478–505/. Em
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`HTTP, utilize
`cargo test --locked` com o nome alterado de

em

- **`Discover`** Como Discover e Auto selecionam uma revisão
  `server/discover`Ambos os modos enviam
- **`Auto`** envia `initialize` e seleciona 2025-11-25 para `-32601`,
  `-32602`, `-32000`, um HTTP 400 vazio e 10 segundos de silêncio. Também
  recorre a `-32010` da sonda. Perante um par moderno estrito, isso
  termina em `LegacyFallbackFailed` com ambos os erros.
- Depois de `Auto` recorrer a uma alternativa, `initialize` não tem tempo limite, por isso envolva o arranque em
  `tokio::time::timeout` em ambos os modos.
- rmcp não valida `structuredContent` contra `outputSchema` no
  cliente, pelo que o exercício `try_tool` o faz.

## Executar a verificação de paridade

Utilize Rust 1.100.1 e Python 3.13.17 com `mcp==2.3.0`. A partir de
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Esperado:

- **Cargo:** `4 passed` (testes unitários) e `2 passed` (`tests/wire.rs`).
- **teste de protocolo:** `Ran 5 tests` e `OK`.
- **teste de transcrição:** `Ran 1 test` e `OK`. O teste reproduz os nove passos
  da transcrição wire partilhada.

Para reproduzir uma linha da tabela de seleção, execute o `lifecycle` exemplo com um
modo (`initialize`, `discover`, `auto`, ou `auto-pinned`) e um par:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Esperado `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Com
`discover`, espere `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` e código de saída 1. Os tempos variam.

Para um par HTTP, inicie `http_peer.py` num terminal. Apresenta
`Serving http://127.0.0.1:<port>/mcp`. Num segundo terminal, passe esse URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Para executar o teste rápido do cliente da lição 06, a partir de
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Esperado `1 passed` de `tests/smoke.rs`.

Estas verificações abrangem a descoberta, o envelope por pedido e os erros de versão,
indicações de cache com uma ordem fixa de ferramentas, um identificador associado ao chamador em duas
réplicas e a seleção do ciclo de vida perante pares congelados. Não abrangem
MRTR `input_required` rondas, `subscriptions/listen`, recursos ou qualquer
extensão.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->