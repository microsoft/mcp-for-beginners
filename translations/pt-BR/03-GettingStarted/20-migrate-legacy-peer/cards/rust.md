# Cartão de migração do Rust

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use este cartão para migrar um peer MCP em Rust da revisão 2025-11-25 para
2026-07-28 com o SDK oficial, `rmcp` 3.12.1. Ele explica como um cliente
seleciona uma revisão, os tipos de resposta compatíveis com MRTR e onde fica o estado do servidor. Não há exercícios sobre extensões.
Não há exercícios sobre extensões.

Os links de origem apontam para a
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Os caminhos são relativos a `crates/rmcp/src`.

## Escolha o ponto de entrada

- **Cliente.** `ServiceExt::serve` ainda executa o legado `initialize`
  handshake (`service/client.rs`, linha 746). Para usar 2026-07-28, chame
  `ClientServiceExt::serve_with_lifecycle` (linha 768) com um
  `ClientLifecycleMode` (linhas 749–762). As
  [notas de lançamento do rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dizem que os clientes "optam por este ciclo de vida com `serve_with_lifecycle` e
  `ClientLifecycleMode::Discover` ou `Auto`".
- **Servidor.** Retorne as versões compatíveis de
  `ServerHandler::supported_protocol_versions`. Se a lista não contiver uma versão
  no handshake, o rmcp rejeitará `initialize` com `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, linhas 478–505). Em
  HTTP, use `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (renomeado de `with_stateful_mode` em
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Como Discover e Auto selecionam uma revisão

Os dois modos enviam primeiro `server/discover` por meio de `discover_startup`
(`service/client.rs`, linhas 1070–1190):

- O `_meta` da solicitação nomeia cada entrada de `preferred_versions` por vez.
  A versão em `ClientConfig::with_protocol_version` não é usada aqui.
- Em um `DiscoverResult`, o rmcp escolhe a primeira versão preferencial listada pelo
  servidor (`select_protocol_version`, linha 326). Se nenhuma corresponder, ele
  retorna `NoCompatibleProtocolVersion` (linha 1126). Um
  `preferred_versions` vazio retorna `NoPreferredProtocolVersion` (linha 1083).
- Em `-32022`, o rmcp tenta novamente com a próxima versão preferencial listada no erro ou retorna
  `data.supported` listada no erro ou retorna `NoCompatibleProtocolVersion`
  (linha 1169).
- Um sucesso que não seja um `DiscoverResult`como `{}`retorna
  `ExpectedInitResult` (linha 1143). Nenhum dos modos recorre a uma alternativa.
- Qualquer outro erro JSON-RPC correlacionado indica que o peer é legado (linha 1187),
  exceto `-32021` e `-32020`, que são rejeições modernas
  (`is_modern_rejection_code`, linha 973). Erros de transporte são retornados, não
  tratados como legado.
- Em Streamable HTTP, uma resposta 4xx a `server/discover` se torna um erro JSON-RPC correlacionado. O rmcp mantém o erro do próprio servidor ou sintetiza
  para um corpo vazio ou em texto simples. As respostas 401 e 403 continuam sendo erros de transporte `-32600`
  para um corpo vazio ou em texto simples. As respostas 401 e 403 continuam sendo erros de transporte
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  linhas 412–454).

Os modos diferem apenas no que acontece em seguida (`service/client.rs`,
linhas 886–964):

- **`Initialize`** nunca envia `server/discover`. Ele executa o `initialize`
  handshake com a `ClientConfig` versão.
- **`Discover { preferred_versions }`** retorna o erro de um peer legado:
  "O modo Discover não recorre a uma alternativa" (linha 902). Não tem tempo limite integrado,
  então continua aguardando um peer que não responde.
- **`Auto { preferred_versions, legacy_version }`** executa `initialize` após uma resposta
  legada. Se isso falhar, retorna `LegacyFallbackFailed` com ambos os
  erros (linhas 924–937). Ele também recorre a uma alternativa se o peer não responder em
  10 segundos (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, linha 764), e então ignora uma
  resposta Discover atrasada (linhas 939–951). A alternativa `initialize` usa
  `legacy_version` se estiver `Some`, caso contrário, a `ClientConfig` versão
  (linhas 926–928 e 941–943).

A `ClientConfig` versão padrão é `ProtocolVersion::LATEST`, que é
2026-07-28 (`model.rs`, linhas 156–159 e 176). Essa revisão não tem
handshake, portanto uma alternativa sem versão fixada envia `Auto` com `initialize` com
`"protocolVersion": "2026-07-28"`. Fixe-a com
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, linha 201). O tempo limite de 10 segundos não pode ser configurado por meio de
`serve_with_lifecycle` (linha 862).

### Seleção medida

Executamos cada modo com os peers congelados da lição usando o `lifecycle`
exemplo da
[solução Rust stateless core](../../17-stateless-core/solution/rust/README.md).
As cinco primeiras linhas usam `legacy_peer.py --discover-error <reply>`. As linhas de HTTP
usam `http_peer.py --discover-status <status>`. Uma data é a revisão
que `peer_info().protocol_version` relatou; qualquer outro resultado é o erro de inicialização.
erro de inicialização. `Auto` produziu o mesmo resultado com e sem uma versão fixada
`legacy_version`.

| Resposta do peer | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | Nenhum resultado após 20 s | 2025-11-25 após 10 s |
| HTTP 400, corpo vazio | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| servidor Rust 17 | `-32022` | 2026-07-28 | 2026-07-28 |

Fixar a versão importa na comunicação, não nesta tabela. Na alternativa, sem versão fixada, `Auto`
envia `initialize` com `"protocolVersion": "2026-07-28"`, e, com a versão fixada, `Auto`
envia 2025-11-25.

O que isso significa para seu cliente:

- `Auto` faz downgrade diante de qualquer erro que pareça legado, inclusive `-32602` e
  `-32000`, e também diante de um peer lento. Após a inicialização, verifique
  `peer_info().protocol_version` e registre ou recuse um downgrade.
- `Auto` não faz downgrade em caso de HTTP 401 ou 403, portanto um intermediário de autenticação não pode forçá-lo
  a usar o handshake legado.
- `Discover` nunca faz downgrade, mas não atinge o tempo limite se um peer não responder.
  Envolva `serve_with_lifecycle` em `tokio::time::timeout`.
- Um cliente `Initialize` não consegue alcançar um servidor que aceite apenas 2026-07-28.

## O cliente HTTP Rust existente usa Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
na lição 06 chama `serve_with_lifecycle` com
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
em `StreamableHttpClientTransport` (linhas 20–27). Ele imprime a revisão
selecionada de `peer_info()` (linhas 32 e 40). Sua
`with_protocol_version(V_2026_07_28)` chamada (linhas 14–18) não afeta a seleção do
Discover.

Como não tem alternativa, ele falha com todos os peers legados. Com
`http_peer.py`, ele termina com `-32600` para um 400 com corpo vazio, `AuthRequired` para
401 e `InsufficientScope` para 403. O teste de fumaça verifica se as solicitações
são `server/discover`, `tools/list`e, em seguida, `tools/call`, com
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, por solicitação `_meta`, e sem
`Mcp-Session-Id`.

## Tipos de resposta compatíveis com MRTR

- **Servidor.** `ServerHandler::call_tool` retorna `CallToolResponse`, não
  `CallToolResult` (`handler/server.rs`, linha 639). `get_prompt` e
  `read_resource` retornam `GetPromptResponse` e `ReadResourceResponse`
  (linhas 511 e 553). `CallToolResponse` é `Complete`, `InputRequired`, ou
  `Task` (`model/mrtr.rs`, linhas 105–113), e `CallToolResult` converte com
  `.into()` (linha 115). O rmcp envia `input_required` somente para peers 2026-07-28
  (`handler/server.rs`, linhas 86–113).
- **Cliente.** `RunningService::call_tool` responde `input_required` rodadas
  por meio do seu `ClientHandler`, até `DEFAULT_MRTR_MAX_ROUNDS` (10), e
  retorna um `CallToolResult` (`service/client.rs`, linha 2417;
  `model/mrtr.rs`, linha 53). `Peer::call_tool` envia uma rodada e trata uma resposta
  MRTR ou de tarefa como inesperada (linha 1832). Para inspecionar a resposta bruta, use
  `call_tool_once` (linha 1583).

O servidor da lição 17 retorna apenas `Complete` resultados. Ele não exercita
`InputRequired` nem `Task`.

## Mantenha o estado fora do handler por solicitação

As notas de lançamento do rmcp-v3.0.0 dizem: "O RMCP cria um handler novo para cada
solicitação, então o estado persistente deve ficar fora do handler." A
`StreamableHttpServerConfig` documentação acrescenta que as solicitações 2026-07-28 "são sempre
atendidas sem estado", independentemente da configuração de sessão legada
(`transport/streamable_http_server/tower.rs`, linhas 227–230).

O servidor da lição 17 mantém suas cestas em um `Store` (um
`Arc<Mutex<HashMap>>`) e o clona para cada handler na fábrica de serviços
(`replica_app` em
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Cada handle fica vinculado ao chamador que o criou, portanto um cliente que muda
entre réplicas mantém sua cesta, e os outros chamadores não podem usá-la.

## Nível e extensões

Rust está no Nível 1 na [lista do SDK](https://modelcontextprotocol.io/docs/sdk).
A [página de níveis do SDK](https://modelcontextprotocol.io/community/sdk-tiers)
diz que os SDKs de Nível 1 "implementam todos os recursos não experimentais" e que
"as extensões do protocolo (como Tasks e MCP Apps) não são exigidas para nenhum
nível". O rmcp 3.12.1 tem tipos para a extensão, mas esta lição não os testa. Não afirme que o Rust oferece suporte a extensões `io.modelcontextprotocol/tasks`
com base neste cartão.
com base neste cartão.

## Execute o exercício com o peer antigo

O [exercício do Rust com peer antigo](../solution/rust/README.md) executa os testes da lição de
peer antigo/e peer moderno com os peers Python congelados. Em
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, execute
`cargo test --locked` e espere 13 testes aprovados em quatro binários.

Os testes confirmam a tabela de seleção medida e acrescentam:

- **`Discover`** retorna o erro do peer legado depois de enviar apenas
  `server/discover`, portanto nunca faz downgrade silenciosamente.
- **`Auto`** envia `initialize` e seleciona 2025-11-25 para `-32601`,
  `-32602`, `-32000`, uma resposta HTTP 400 vazia e 10 segundos de silêncio. Também
  usa como fallback `-32010` da sondagem. Diante de um peer moderno estrito, isso
  termina em `LegacyFallbackFailed` com ambos os erros.
- Depois que `Auto` recorre ao fallback, `initialize` não tem timeout, então envolva a inicialização em
  `tokio::time::timeout` nos dois modos.
- rmcp não valida `structuredContent` em relação a `outputSchema` no
  , então a verificação do exercício `try_tool` faz isso.

## Execute a verificação de paridade

Use Rust 1.100.1 e Python 3.13.17 com `mcp==2.3.0`.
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
- **teste de transcrição:** `Ran 1 test` e `OK`. O teste reproduz todas as nove etapas
  da transcrição wire compartilhada.

Para reproduzir uma linha da tabela de seleção, execute o `lifecycle` exemplo com um
modo (`initialize`, `discover`, `auto`, ou `auto-pinned`) e um peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Esperado `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Com
`discover`, espera-se `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` e código de saída 1. Os tempos variam.

Para um peer HTTP, inicie `http_peer.py` em um terminal. Ele imprime
`Serving http://127.0.0.1:<port>/mcp`. Em um segundo terminal, passe essa URL:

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

Essas verificações cobrem a descoberta, o envelope por solicitação e os erros de versão,
dicas de cache com uma ordem fixa de ferramentas, um handle vinculado ao chamador entre duas
réplicas e a seleção do ciclo de vida contra peers congelados. Elas não cobrem
MRTR `input_required` rodadas, `subscriptions/listen`, recursos ou qualquer
extensão.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->