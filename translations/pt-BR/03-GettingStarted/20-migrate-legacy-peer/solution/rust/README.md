# Exercício com peer antigo em Rust

> Esta lição tem como alvo a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este projeto Cargo executa o exercício da lição com peer antigo/peer moderno usando o
SDK oficial do Rust, `rmcp` 3.12.1. Os testes iniciam os peers Python congelados em
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), conectam-se usando cada modo de ciclo de vida do rmcp e registram
todas as mensagens JSON-RPC. Eles comprovam qual revisão foi executada, falham diante de uma
regressão silenciosa e relatam um recurso não compatível de forma diferente de uma falha.
Leia primeiro a [lição](../../README.md) e o
[guia de migração para Rust](../../cards/rust.md) .

## Pré-requisitos

- Rust 1.100.1 (edição 2024, `rust-version = "1.100"`). O crate fixa a versão do
  `rmcp = "=3.12.1"`, e o arquivo `Cargo.lock` está no controle de versão; portanto, sempre passe
  `--locked`.
- Python 3.13 em `PATH` como `python`. Os peers usam apenas a biblioteca padrão,
  então não há nada para instalar. Para usar outro interpretador, defina a variável de `PYTHON`
  ambiente com o caminho dele.

Os testes HTTP usam o transporte reqwest do rmcp sem TLS, portanto a compilação não
precisa de um compilador C. No toolchain GNU do Windows, siga as
[observações sobre o toolchain GNU do Windows](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
da lição 17.

## Execute os testes

Nesta pasta:

```powershell
cargo test --locked
```

Espere quatro linhas de resultado, uma para cada binário de teste:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` leva cerca de 13 segundos, porque `Auto` aguarda 10 segundos
por um peer silencioso antes de recorrer ao fallback. Cada inicialização tem um limite de tempo,
portanto, um peer com problemas faz o teste falhar em vez de deixá-lo travado.

## O que há no projeto

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) contém os auxiliares. Eles espelham
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` envolve qualquer transporte de cliente rmcp e grava cada mensagem em um
    `Trace`, no mesmo `{"dir", "message"}` formato dos rastros Python.
  - `connect` chama `serve_with_lifecycle` dentro de `tokio::time::timeout`.
  - `refuse_downgrade` falha, a menos que o rmcp selecione 2026-07-28.
  - `prove_revision` e `require_modern` determinam, apenas pelo rastro, qual
    revisão foi executada.
  - `try_tool` e `try_resources` retornam `ok`, `unsupported`, ou `failed`.
  - `check_output` verifica `structuredContent` em relação ao
    `outputSchema`da ferramenta. Ele cobre `type`, `properties`, `required`, e `items`,
    isso é suficiente para a ferramenta desta lição. Em produção, use um validador completo de JSON Schema
    .
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) aborda como `Discover` e `Auto`
  selecionam uma revisão.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) aborda as respostas do Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) aborda resultados não compatíveis e com falha
  e o esquema de saída.

Os peers são:

| Peer | Comportamento |
| --- | --- |
| `auth_error_peer.py` com `WEATHER_TOKEN=let-me-in` | Servidor estrito 2026-07-28. Ele recusa `initialize` com `-32022`. Sem o token, `get_forecast` retorna `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Servidor congelado 2025-11-25, com apenas o recurso `tools` . `<reply>` define como ele responde `server/discover`. |
| `broken_peer.py --mode silent` | Lê solicitações e nunca responde. |
| `http_peer.py --discover-status <status>` | Servidor Streamable HTTP congelado 2025-11-25 que responde `server/discover` com `<status>`. |

## O que cada teste comprova

| Teste | O que comprova | Regra da especificação |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` seleciona 2026-07-28. No fio, há `server/discover`, `tools/list`, `tools/call`, sem `initialize`. `get_forecast` retorna `structuredContent` que corresponde ao seu `outputSchema`, e `require_modern` aceita o rastro. | Um cliente compatível com as duas eras "**DEVE** sondar usando `server/discover` antes de enviar qualquer outra solicitação" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Contra `-32601`, `-32602`, e `-32000`, `Discover` retorna o erro do peer após enviar apenas `server/discover`. `Auto` envia `initialize` em 2025-11-25 e seleciona 2025-11-25, e `refuse_downgrade` o captura. Um resultado `{}` interrompe os dois modos com `ExpectedInitResult`. Contra o peer moderno, `Auto` também seleciona 2026-07-28. | "O fallback **NÃO DEVE** ser condicionado a um código de erro específico" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Um cliente apenas moderno diante de um servidor legado falha: "No stdio, os clientes **DEVEM** enviar `server/discover` primeiro para falhar de forma determinística; então, o cliente apresenta ao usuário um erro que permite agir" ([versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Sem `legacy_version`, o fallback `initialize` solicita 2026-07-28, a `ClientConfig` versão. O peer legado ainda responde com 2025-11-25. | Comportamento do SDK. Consulte [o guia](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | A verificação do rastro rejeita um rastro 2025-11-25, mesmo que a chamada da ferramenta tenha funcionado. Uma chamada com falha `Discover` deixa um rastro não comprovado, que a verificação também rejeita. | A mesma regra de versionamento: apresente um erro que permita agir; não continue em silêncio. |
| `silent_peers_are_bounded` | `Auto` recorre ao fallback após 10 segundos sem resposta. `Discover` nunca retorna por conta própria, então o limite do chamador (3 segundos neste caso) a interrompe. Depois que `Auto` recorre ao fallback, ele espera em `initialize` sem limite próprio; portanto, um peer inativo só é interrompido pelo limite do chamador (13 segundos neste caso). | Um peer que "não responde dentro de um tempo limite razoável" é legado ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Um 401 ou 403 em `server/discover` interrompe os dois modos, com o `WWW-Authenticate` desafio de `auth_challenge()`. Nenhum deles envia `initialize`. | 401 e 403 vêm de [autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), não de versionamento; portanto, não são evidências de era (política da lição). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | O rmcp converte um 400 vazio em `-32600`. `Discover` o retorna; `Auto` recorre ao fallback para 2025-11-25. | Um cliente compatível com as duas eras "**PODE** detectar qual era o servidor implementa tentando primeiro uma solicitação moderna. Em `400 Bad Request`, o cliente **DEVE** inspecionar o corpo da resposta antes de recorrer ao fallback" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | O peer legado não tem o recurso `resources` nem a ferramenta `get_alerts` . Ambos são `unsupported`, e não há `resources/list` no fio, apenas um `tools/call`, para `get_forecast`. | Ambas as partes **DEVEM** "Usar apenas os recursos negociados com sucesso" ([ciclo de vida 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Sem o token, `get_forecast` retorna `-32010`. O resultado é `failed`, o cliente permanece em 2026-07-28 e nada envia `initialize`, nos dois modos. | Apenas a sondagem determina a era. Uma chamada com falha não permite investigar (política da lição). |
| `a_guarded_discover_fails_both_modes` | Quando o peer recusa `server/discover` com `-32010`, `Discover` retorna `-32010`. `Auto` considera-o legado, envia `initialize`e retorna `LegacyFallbackFailed` com `-32010` e com o resultado do peer estrito `-32022`. | Qualquer coisa que não seja um erro moderno reconhecido "identifica um servidor legado" ([versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). A política da lição não recorre ao fallback diante de um erro de permissão; em Rust, use `Discover` para isso. |
| `output_that_breaks_the_schema_is_a_failure` | Com `--bad-output`, o `call_tool` retorna o resultado inválido `structuredContent` como sucesso. `try_tool` relata `failed`, nas duas eras. | "Os servidores **DEVEM** fornecer resultados estruturados que estejam em conformidade com este esquema. Os clientes **DEVEM** validar os resultados estruturados de acordo com este esquema" ([ferramentas](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Os dois testes unitários em `src/lib.rs` verificam `check_output` e que
`prove_revision` sinaliza uma solicitação sem a versão `_meta` 2026-07-28.

## O que o rmcp faz e não faz

Observamos estes comportamentos no rmcp 3.12.1. As linhas do código-fonte estão no
[guia de migração para Rust](../../cards/rust.md).

- `Discover` nunca recorre ao fallback. Ele retorna o erro do peer e não tem um
  limite de tempo próprio.
- `Auto` recorre ao fallback diante de qualquer erro JSON-RPC da sondagem, exceto os erros modernos
  de `-32022`, `-32021`, e `-32020`. Os testes demonstram isso em `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), e `-32010`. Ele também recorre ao fallback após
  10 segundos sem resposta. Esse limite de tempo não é configurável.
- Depois que `Auto` recorre ao fallback, a solicitação `initialize` não tem limite de tempo. Envolva
  a inicialização em `tokio::time::timeout` nos dois modos.
- Uma resposta de sucesso que não seja um `DiscoverResult`, como `{}`, interrompe os dois modos
  com `ExpectedInitResult`. A tabela de stdio da lição classifica essa resposta como
  legada; portanto, `Auto` não recorre ao fallback quando a lição diz que pode.
- No HTTP, um 401 ou 403 continua sendo um erro de transporte, então o `Auto` não
  regride para uma versão anterior. `auth_challenge()` retorna o `WWW-Authenticate` valor para ambos,
  mas `is_authorization_required()` é `true` apenas para 401.
- O rmcp não valida `structuredContent` em relação a `outputSchema` no cliente. Valide por conta própria, como
  faz. `try_tool` faz.

## NÃO VERIFICADO

- **Outras plataformas.** Executamos os testes somente no Windows com o
  `x86_64-pc-windows-gnu` toolchain. As compilações para Linux, macOS e MSVC não foram
  executadas.
- **Formatação e lint.** `rustfmt` e `clippy` não estavam instalados no
  toolchain de validação; portanto, `cargo fmt --check` e `cargo clippy` não foram
  executados.
- **Não abordado.** Os testes não exercitam uma `-32022` nova tentativa,
  `-32020` nem `-32021` no probe, rodadas de MRTR `input_required` ou a extensão
  Tasks. Nenhum peer congelado desta lição produz essas respostas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->