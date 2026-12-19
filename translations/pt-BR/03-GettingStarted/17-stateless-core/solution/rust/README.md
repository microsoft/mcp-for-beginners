# Núcleo sem estado em Rust

> Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda descoberta, metadados por chamada, identificadores explícitos e
autorização com o SDK oficial do Rust (`rmcp`). Leia a
[lição e o aviso sobre identidades somente locais](../../README.md) antes de executar no modo HTTP
. Esta versão tem as mesmas ferramentas, comportamento de protocolo e testes que as versões Python,
TypeScript e C# soluções.

## Pré-requisitos e configuração

Use Rust 1.100.1 (edição 2024, `rust-version = "1.100"`). O crate fixa a versão de
`rmcp = "=3.12.1"`; `Cargo.lock` está commitado, então sempre passe `--locked`. Neste
diretório:

```powershell
cargo build --locked
```

Compile antes de executar o cliente: ele inicia o binário irmão `server` a partir de
mesma `target` pasta. Python 3.13.17 com `mcp==2.3.0` é necessário apenas para
os testes de protocolo compartilhados em [Verificar](#verify).

## Executar

```powershell
cargo run --locked --quiet --bin client
```

Saída esperada:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Para HTTP, mantenha este servidor em execução. Ele imprime
`{"url":"http://127.0.0.1:8017/mcp"}`; passe `--port 0` para usar uma porta efêmera.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Em outro terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Espere as mesmas linhas, exceto que `Created on A; continued on B` (a ordem pode ser
invertida). Pare o servidor com Ctrl+C.

## Verificar

Execute estes comandos nesta pasta depois de `cargo build --locked`. No macOS ou Linux,
use `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Espere `4 passed` (unitários) e `2 passed` (`tests/wire.rs`) do Cargo, cinco
testes de protocolo aprovados, um teste de transcrição aprovado (nove etapas de protocolo), e duas
ferramentas listadas. O `tools/call` resultado contém um `basket_id` e
`"replica": "stdio"`.

Aponte os harnesses Python para o binário compilado, não para `cargo run`. Cada harness
aguarda 15 segundos por resposta, e uma compilação a frio conta contra `cargo run` esse tempo de
espera.

## O que rmcp faz e não faz aqui

rmcp 3.12.1 oferece, sem código extra neste exemplo:

- `server/discover` e verificações por solicitação. `_meta` Uma versão não compatível
  retorna `-32022`; metadados ausentes retornam `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, campos de dica de cache e `Mcp-Method`/`Mcp-Name`
  validação de cabeçalhos (`-32020`).
- O ciclo de vida do cliente, metadados por solicitação, rodadas MRTR em
  `RunningService::call_tool`, e os cabeçalhos HTTP padrão.
- Loopback `Host` e `Origin` verificações; apenas `localhost` e `127.0.0.1` origens
  que usam HTTP são aceitas.

Este exemplo implementa:

- **Ordem das ferramentas.** `ToolRouter::list_all()` ordena as ferramentas por nome
  (`handler/server/router/tool.rs`), então `list_tools` é escrito manualmente para manter
  `create_basket` antes de `add_document`. Define `ttlMs: 0` e
  `cacheScope: "private"`.
- **A `1900-01-01` sondagem.** Em STDIO, o cliente substitui
  `_meta` para uma solicitação por `PeerRequestOptions::with_meta`. Em HTTP, ele
  envia um POST bruto: o transporte do SDK adiciona `Mcp-Method` apenas para
  2026-07-28 ou posterior (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identidade, réplicas e gateway.** O middleware axum impõe os
  tokens didáticos e aceita apenas origens loopback. rmcp copia a solicitação HTTP
  `Parts` para o contexto da solicitação, que é como o handler lê quem fez a chamada.
  As duas réplicas e o gateway round-robin são axum, não rmcp.
- **Identificadores.** O armazenamento, os identificadores aleatórios de 24 bytes, a expiração de cinco minutos e o
  limite de 100 cestas ficam em `Store`, compartilhados por meio de um `Arc`.

Este exemplo não expõe recursos, portanto não verifica se `resources/read`
retorna `-32602` para um recurso ausente. Também não exercita os resultados MRTR
`input_required` , `subscriptions/listen`, nem a extensão Tasks. rmcp
tem tipos para todos eles, mas esta lição não os verifica.

### Observações sobre a toolchain GNU do Windows

Validamos com `x86_64-pc-windows-gnu`, pois a toolchain MSVC requer
Visual Studio Build Tools. Com a toolchain GNU:

- A `windows-link` dependência requer `dlltool`, que requer um assembler
  (`as.exe`) que a toolchain GNU do Rust não inclui. O
  `dlltool` executa `as` a partir da própria pasta, não de `PATH`, então copie um
  binutils `as.exe` (e as DLLs para perto dele) em
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Uma nova execução
  que colocou `as.exe` apenas em `PATH` falhou com `CreateProcess`.
- MinGW `dlltool` falha em caminhos com mais de 260 caracteres. Se a compilação
  informar `Can't open def file`, defina um caminho `CARGO_TARGET_DIR`curto, como
  `C:\t`. Os binários ficarão lá, em vez de `target\debug`.

Estas etapas se aplicam apenas à toolchain GNU do Windows. As compilações para Linux, macOS e MSVC
não foram executadas neste exemplo.

## Diferenças da migração

Estas são as alterações de um servidor e cliente rmcp 2.x da época de 2025-11-25 para este
exemplo de 2026-07-28. rmcp 3.0.0 foi a primeira versão com suporte a 2026-07-28.

- **Inicialização do cliente.** No rmcp 2.x, `client_config.serve(transport)` executa
  `initialize`, depois `notifications/initialized`. Este cliente chama
  `serve_with_lifecycle` com
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Ele envia `server/discover` e seleciona a primeira versão preferencial que o
  servidor lista.
- **Handshake.** Uma sessão 2025-11-25 é negociada uma vez. 2026-07-28 não tem
  handshake. Este servidor lista apenas 2026-07-28, então rmcp rejeita um
  `initialize` legado com `-32022`.
- **Metadados da solicitação.** Em 2025-11-25, a sessão transporta a versão e
  os recursos. Agora cada solicitação transporta `_meta` com a versão do protocolo,
  informações do cliente e recursos do cliente. O servidor rejeita uma
  versão (`-32022`) ou campos ausentes (`-32602`).
- **HTTP.** Servidores 2025-11-25 usam `Mcp-Session-Id`, um fluxo GET e
  `with_stateful_mode`. Este servidor não envia cabeçalho de sessão. Ele usa
  `with_legacy_session_mode(false)` (renomeado de `with_stateful_mode`) e
  `with_stateless_protocol_metadata_required(true)`.
- **Estado do servidor.** O estado do handler costumava durar uma sessão. Sobre HTTP, rmcp
  agora cria um handler novo por solicitação, então o armazenamento de cestas fica fora
  dele.
- **Resultados das ferramentas.** `call_tool` costumava retornar `CallToolResult`. Agora
  retorna o resultado compatível com MRTR `CallToolResponse`; `.into()` converte um
  `CallToolResult`.
- **Política de versão.** A versão costumava ser implícita. Agora
  `supported_protocol_versions()` e `get_info().with_protocol_version(...)`
  indicam 2026-07-28. O cliente usa `Discover`, não `Auto`, então um peer legado
  é um erro, não uma redução silenciosa de versão.

Para saber como `Discover` e `Auto` escolher um protocolo, consulte o
[cartão de migração do Rust](../../../20-migrate-legacy-peer/cards/rust.md). Para
comparar os modos por conta própria, execute o `lifecycle` exemplo com um peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Espere `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Os
modos são `initialize`, `discover`, `auto`, e `auto-pinned`. Para um peer HTTP,
passe `http <url>` em vez de um comando.

Fontes:

- [notas de versão do rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  e o [guia de migração do RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [versão rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  e seu [registro de alterações](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- A [registro de alterações da especificação](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  e [transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->