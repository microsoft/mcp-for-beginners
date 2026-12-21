# Núcleo sem estado em Rust

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a descoberta, os metadados por chamada, os identificadores explícitos e a autorização entre
réplicas com o SDK oficial de Rust (`rmcp`). Leia a
[lição e o aviso de que a identidade é apenas local](../../README.md) antes de executar o modo HTTP
. Esta versão tem as mesmas ferramentas, o mesmo comportamento no protocolo e os mesmos testes que as versões em Python,
TypeScript e C# .

## Pré-requisitos e configuração

Use Rust 1.100.1 (com a edição 2024 `rust-version = "1.100"`). O crate fixa a versão de
`rmcp = "=3.12.1"`; `Cargo.lock` está incluído no repositório, por isso passe sempre `--locked`. Neste
diretório:

```powershell
cargo build --locked
```

Compile antes de executar o cliente: este inicia o binário irmão `server` a partir de
a mesma `target` pasta. Python 3.13.17 com `mcp==2.3.0` só é necessário para
os testes partilhados do protocolo em [Verificar](#verify).

## Execute

```powershell
cargo run --locked --quiet --bin client
```

Resultado esperado:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Para HTTP, mantenha este servidor em execução. Este apresenta
`{"url":"http://127.0.0.1:8017/mcp"}`; passe `--port 0` para usar uma porta efémera.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Noutro terminal:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Espere as mesmas linhas, exceto que `Created on A; continued on B` (a ordem pode estar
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

Espere `4 passed` (testes) e `2 passed` (`tests/wire.rs`) do Cargo, cinco
testes de protocolo aprovados, um teste de transcrição aprovado (nove passos no protocolo), e dois
ferramentas listadas. O `tools/call` resultado contém um `basket_id` e um
`"replica": "stdio"`.

Aponte os testes automatizados em Python para o binário compilado, não para `cargo run`. Cada teste automatizado
aguarda 15 segundos por resposta, e uma `cargo run` compilação inicial conta para
esse tempo de espera.

## O que o rmcp faz e não faz aqui

O rmcp 3.12.1 fornece, sem código adicional neste exemplo:

- `server/discover` e verificações `_meta` por pedido. Uma versão não suportada
  é devolvida `-32022`; a ausência de metadados devolve `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, campos de indicação de cache e `Mcp-Method`/`Mcp-Name`
  validação dos cabeçalhos (`-32020`).
- O ciclo de vida do cliente, os metadados por pedido, as rondas MRTR em
  `RunningService::call_tool`e as cabeçalhos HTTP padrão.
- Verificações de loopback `Host` e de `Origin` ; só são aceites `localhost` e `127.0.0.1` origens
  que utilizem HTTP.

Este exemplo implementa:

- **Ordenação das ferramentas.** `ToolRouter::list_all()` ordena as ferramentas pelo nome
  (`handler/server/router/tool.rs`), por isso `list_tools` é escrito manualmente para manter
  `create_basket` antes de `add_document`. Define `ttlMs: 0` e
  `cacheScope: "private"`.
- **A `1900-01-01` sondagem.** Através de STDIO, o cliente substitui
  `_meta` num pedido por `PeerRequestOptions::with_meta`. Através de HTTP,
  envia um POST simples: o transporte do SDK acrescenta `Mcp-Method` apenas para
  2026-07-28 ou posterior (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identidade, réplicas e gateway.** O middleware axum aplica os
  tokens de demonstração e só aceita origens de loopback. O rmcp copia o pedido HTTP
  `Parts` para o contexto do pedido, que é a forma como o processador obtém a identidade do chamador.
  As duas réplicas e o gateway de distribuição round-robin são axum, não rmcp.
- **Identificadores.** O armazenamento, os identificadores aleatórios de 24 bytes, a expiração ao fim de cinco minutos e o
  limite de 100 cestos estão em `Store`, partilhados através de um `Arc`.

Este exemplo não expõe recursos, por isso não verifica se `resources/read`
devolve `-32602` para um recurso inexistente. Também não testa os resultados
`input_required` MRTR, `subscriptions/listen`ou a extensão Tasks. O rmcp
tem tipos para todos eles, mas esta lição não os verifica.

### Notas sobre a cadeia de ferramentas GNU no Windows

Validámos com `x86_64-pc-windows-gnu`, porque a cadeia de ferramentas MSVC requer as
Visual Studio Build Tools. Com a cadeia de ferramentas GNU:

- A `windows-link` dependência requer `dlltool`, que precisa de um montador
  (`as.exe`) que a cadeia de ferramentas GNU do Rust não inclui. O
  `dlltool` é executado `as` a partir da própria pasta, não de `PATH`, por isso copie os
  binutils `as.exe` (e as DLLs para a mesma pasta) . Uma nova execução
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`que colocou
  apenas em `as.exe` falhou com `PATH` . O MinGW `CreateProcess`.
- falha com caminhos superiores a 260 caracteres. Se a compilação `dlltool` indicar
  , defina um `Can't open def file`curto, como `CARGO_TARGET_DIR`. Os binários passam então a ficar aí, em vez de em
  `C:\t`. `target\debug`.

Estes passos aplicam-se apenas à cadeia de ferramentas GNU no Windows. As compilações para Linux, macOS e MSVC
não foram executadas para este exemplo.

## Diferenças da migração

Estas são as alterações de um servidor e cliente rmcp 2.x da época de 2025-11-25 para este
exemplo de 2026-07-28. O rmcp 3.0.0 foi a primeira versão compatível com 2026-07-28.

- **Arranque do cliente.** No rmcp 2.x, `client_config.serve(transport)` é executado
  `initialize`, e depois `notifications/initialized`. Este cliente chama
  `serve_with_lifecycle` com
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Envia `server/discover` e seleciona a primeira versão preferida que o
  servidor indica.
- **Handshake.** Uma sessão 2025-11-25 é negociada uma vez. 2026-07-28 não tem
  handshake. Este servidor só indica 2026-07-28, pelo que o rmcp rejeita um
  `initialize` legado com `-32022`.
- **Metadados do pedido.** Em 2025-11-25, a sessão transporta a versão e as
  capacidades. Agora, cada pedido transporta `_meta` com a versão do protocolo,
  as informações do cliente e as capacidades do cliente. O servidor rejeita uma
  versão (`-32022`) não suportada ou campos em falta (`-32602`).
- **HTTP.** Os servidores 2025-11-25 usam `Mcp-Session-Id`, um fluxo GET e
  `with_stateful_mode`. Este servidor não envia nenhum cabeçalho de sessão. Usa
  `with_legacy_session_mode(false)` (com o nome alterado de `with_stateful_mode`) e
  `with_stateless_protocol_metadata_required(true)`.
- **Estado do servidor.** O estado do processador costumava durar uma sessão. Em HTTP, o rmcp
  cria agora um processador novo para cada pedido, por isso o armazenamento dos cestos fica fora
  dele.
- **Resultados das ferramentas.** `call_tool` costumavam devolver `CallToolResult`. Agora
  devolve o resultado compatível com MRTR `CallToolResponse`; `.into()` converte um
  `CallToolResult`.
- **Política de versões.** A versão era implícita. Agora,
  `supported_protocol_versions()` e `get_info().with_protocol_version(...)`
  indicam 2026-07-28. O cliente usa `Discover`, não `Auto`, por isso um par legado
  é um erro, não uma descida silenciosa de versão.

Para saber como `Discover` e `Auto` escolhem um protocolo, consulte o
[guia de migração de Rust](../../../20-migrate-legacy-peer/cards/rust.md). Para
comparar os modos por si, execute o `lifecycle` exemplo com um par:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Espere `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Os
modos são `initialize`, `discover`, `auto`e `auto-pinned`. Para um par HTTP,
passe `http <url>` em vez de um comando.

Fontes:

- [notas de lançamento do rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  e o [guia de migração do RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [versão rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  e o respetivo [registo de alterações](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- registo de alterações da especificação [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [ciclo de vida](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  e [transporte HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->