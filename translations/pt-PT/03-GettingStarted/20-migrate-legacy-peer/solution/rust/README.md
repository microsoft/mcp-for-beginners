# Exercício de compatibilidade com pares antigos em Rust

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este projeto Cargo executa o exercício da lição com pares antigos/e pares modernos, utilizando o
SDK oficial de Rust, `rmcp` 3.12.1. Os testes iniciam os pares Python congelados em
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), ligam-se com cada modo de ciclo de vida do rmcp e registam
todas as mensagens JSON-RPC. Comprovam que revisão foi executada, falham perante uma
descida de versão silenciosa e distinguem uma funcionalidade não suportada de uma falhada.
Leia a [lição](../../README.md) e o
[cartão de migração de Rust](../../cards/rust.md) primeiro.

## Pré-requisitos

- Rust 1.100.1 (edição 2024, `rust-version = "1.100"`). O crate fixa
  `rmcp = "=3.12.1"`, e `Cargo.lock` está incluído no commit, por isso passe sempre
  `--locked`.
- Python 3.13 em `PATH` como `python`. Os pares usam apenas a biblioteca padrão,
  por isso não há nada a instalar. Para utilizar outro interpretador, defina a `PYTHON`
  variável de ambiente para o respetivo caminho.

Os testes HTTP utilizam o transporte reqwest do rmcp sem TLS, por isso a compilação não
precisa de um compilador C. No toolchain Windows GNU, siga as
[notas do toolchain Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
da lição 17.

## Executar os testes

A partir desta pasta:

```powershell
cargo test --locked
```

Espere quatro linhas de resultados, uma para cada binário de teste:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` demora cerca de 13 segundos, porque `Auto` aguarda 10 segundos
por um par silencioso antes de recorrer à alternativa. Cada arranque é executado com um limite de tempo,
por isso um par avariado faz falhar um teste em vez de o bloquear.

## O que está no projeto

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contém os auxiliares. Estes reproduzem
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` envolve qualquer transporte de cliente rmcp e escreve cada mensagem num
    `Trace`, no mesmo `{"dir", "message"}` formato dos registos Python.
  - `connect` chama `serve_with_lifecycle` dentro de `tokio::time::timeout`.
  - `refuse_downgrade` falha, a menos que o rmcp tenha selecionado 2026-07-28.
  - `prove_revision` e `require_modern` permitem decidir apenas a partir do registo que
    revisão foi executada.
  - `try_tool` e `try_resources` devolvem `ok`, `unsupported`, ou `failed`.
  - `check_output` verifica `structuredContent` em relação ao
    `outputSchema`da ferramenta. Abrange `type`, `properties`, `required`, e `items`,
    que é suficiente para a ferramenta desta lição. Em produção, utilize um validador completo de JSON Schema.
    em produção.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) abrange como `Discover` e `Auto`
  selecionam uma revisão.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) abrange as respostas Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) abrange os resultados não suportados e falhados
  e o esquema de saída.

Os pares são:

| Par | Comportamento |
| --- | --- |
| `auth_error_peer.py` com `WEATHER_TOKEN=let-me-in` | Servidor estrito 2026-07-28. Recusa `initialize` com `-32022`. Sem o token, `get_forecast` devolve `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Servidor congelado 2025-11-25 apenas com a `tools` capacidade. `<reply>` determina como responde `server/discover`. |
| `broken_peer.py --mode silent` | Lê pedidos e nunca responde. |
| `http_peer.py --discover-status <status>` | Servidor Streamable HTTP congelado 2025-11-25 que responde `server/discover` com `<status>`. |

## O que cada teste comprova

| Teste | O que comprova | Regra da especificação |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` seleciona 2026-07-28. A comunicação é `server/discover`, `tools/list`, `tools/call`, sem `initialize`. `get_forecast` devolve `structuredContent` que corresponde ao respetivo `outputSchema`, e `require_modern` aceita o registo. | Um cliente compatível com duas eras "**DEVE** sondar com `server/discover` antes de enviar qualquer outro pedido" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Contra `-32601`, `-32602`, e `-32000`, `Discover` devolve o erro do par após enviar apenas `server/discover`. `Auto` envia `initialize` em 2025-11-25 e seleciona 2025-11-25, e `refuse_downgrade` deteta-o. Um `{}` resultado interrompe ambos os modos com `ExpectedInitResult`. Contra o par moderno, `Auto` também seleciona 2026-07-28. | "A alternativa **NÃO DEVE** depender de um código de erro específico" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Um cliente apenas moderno perante um servidor legado falha: "Em stdio, os clientes **DEVEM** enviar `server/discover` primeiro para falhar de forma determinística; em seguida, o cliente apresenta ao utilizador um erro acionável" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sem `legacy_version`, a alternativa `initialize` pede 2026-07-28, a `ClientConfig` versão. O par legado continua a responder 2025-11-25. | Comportamento do SDK. Consulte [o cartão](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | O controlo do registo rejeita um registo 2025-11-25, mesmo que a chamada da ferramenta tenha funcionado. Uma chamada falhada `Discover` deixa um registo não comprovado, que o controlo também rejeita. | A mesma regra de versionamento: apresentar um erro acionável, não executar silenciosamente. |
| `silent_peers_are_bounded` | `Auto` recorre à alternativa após 10 segundos de silêncio. `Discover` nunca devolve resposta por si só, pelo que o limite do chamador (3 segundos neste caso) a interrompe. Depois de `Auto` recorrer à alternativa, aguarda por `initialize` sem limite próprio, pelo que um par inativo só é interrompido pelo limite do chamador (13 segundos neste caso). | Um par que «não responde dentro de um tempo limite razoável» é legado ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Um 401 ou 403 em `server/discover` interrompe ambos os modos, com o `WWW-Authenticate` desafio de `auth_challenge()`. Nenhum envia `initialize`. | 401 e 403 resultam de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), não de versionamento, pelo que não são indícios da era (política da lição). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | O rmcp transforma um 400 vazio em `-32600`. `Discover` devolve-o; `Auto` recorre à versão 2025-11-25. | Um cliente compatível com duas eras "**PODE** detetar que era o servidor implementa tentando primeiro um pedido moderno. Em `400 Bad Request`, o cliente **DEVE** inspecionar o corpo da resposta antes de recorrer à alternativa" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | O par legado não tem a `resources` capacidade nem a `get_alerts` ferramenta. Ambas estão `unsupported`, e a comunicação não contém `resources/list` e apenas um `tools/call`, para `get_forecast`. | Ambas as partes **DEVEM** "Utilizar apenas capacidades que tenham sido negociadas com êxito" ([ciclo de vida de 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sem o token, `get_forecast` devolve `-32010`. O resultado é `failed`, o cliente mantém-se em 2026-07-28 e nada envia `initialize`, em ambos os modos. | Só a sondagem determina a era. Uma chamada falhada é uma falha de investigação (política da lição). |
| `a_guarded_discover_fails_both_modes` | Quando o par recusa `server/discover` com `-32010`, `Discover` devolve `-32010`. `Auto` trata-o como legado, envia `initialize`, e devolve `LegacyFallbackFailed` com `-32010` e o `-32022`. | Qualquer outro erro que não seja um erro moderno reconhecido «identifica um servidor legado» ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). A política da lição não recorre à alternativa perante um erro de permissões; em Rust, utilize `Discover` para isso. |
| `output_that_breaks_the_schema_is_a_failure` | Com `--bad-output`, o `call_tool` devolve o valor `structuredContent` incorreto como sucesso. `try_tool` comunica `failed`, em ambas as eras. | "Os servidores **DEVEM** fornecer resultados estruturados em conformidade com este esquema. Os clientes **DEVEM** validar os resultados estruturados em relação a este esquema" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Os dois testes unitários em `src/lib.rs` verificam `check_output` e que
`prove_revision` assinala um pedido sem a versão 2026-07-28 `_meta` versão.

## O que o rmcp faz e não faz

Observámos estes comportamentos no rmcp 3.12.1. As linhas de código-fonte estão no
[cartão de migração de Rust](../../cards/rust.md).

- `Discover` nunca recorre à alternativa. Devolve o erro do par e não tem
  um limite de tempo próprio.
- `Auto` recorre à alternativa perante qualquer erro JSON-RPC da sondagem, exceto os erros modernos
  erros `-32022`, `-32021`, e `-32020`. Os testes demonstram-no para `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), e `-32010`. Também recorre à alternativa após
  10 segundos de silêncio. Esse limite não é configurável.
- Depois de `Auto` recorrer à alternativa, o `initialize` pedido não tem limite de tempo. Envolva
  o arranque em `tokio::time::timeout` em ambos os modos.
- Um sucesso que não seja um `DiscoverResult`, como `{}`, interrompe ambos os modos
  com `ExpectedInitResult`. A tabela stdio da lição classifica essa resposta como
  legada, pelo que `Auto` não recorre à alternativa quando a lição indica que o pode fazer.
- Por HTTP, um 401 ou 403 continua a ser um erro de transporte, pelo que `Auto` não
  faz descida de versão. `auth_challenge()` devolve o `WWW-Authenticate` valor para ambos,
  mas `is_authorization_required()` aplica-se `true` apenas a 401.
- O rmcp não valida `structuredContent` em relação a `outputSchema` no
  cliente. Valide-o por si, tal como `try_tool` faz.

## NÃO VERIFICADO

- **Outras plataformas.** Executámos os testes apenas em Windows com o
  `x86_64-pc-windows-gnu` toolchain. As compilações para Linux, macOS e MSVC não foram
  executadas.
- **Formatação e análise estática.** `rustfmt` e `clippy` não estavam instalados no
  toolchain de validação, por isso `cargo fmt --check` e `cargo clippy` não foram
  executados.
- **Não abrangido.** Os testes não exercitam uma `-32022` nova tentativa,
  `-32020` nem `-32021` na sondagem, MRTR `input_required` nem a extensão
  Tasks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->