# Migrar um par de novembro em Python

> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Teste pares MCP antigos e novos congelados, recorra a 2025-11-25 apenas se o permitir
e prove, através dos dados transmitidos, que revisão foi executada. Leia primeiro a
[visão geral da lição](../../README.md) antes de começar.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/e no Linux, ative com `source .venv/bin/activate` em vez disso. A única
versão fixada é MCP SDK 2.3.0. Os testes também usam `jsonschema`, que o SDK já
tem como dependência. Para os executar com pytest, instale `"pytest>=9.2.0,<10"` também.

## Conteúdo desta pasta

| Ficheiro | Função |
| --- | --- |
| `modern_peer.py` | O servidor migrado. `MCPServer` do SDK 2.3.0 serve 2026-07-28 e continua a aceitar um `initialize` handshake. |
| `legacy_peer.py` | Um servidor 2025-11-25 congelado. `--discover-error` escolhe como responde `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ou `silent`. |
| `broken_peer.py` | Um par que nunca responde (`--mode silent`) ou escreve dados que não sejam JSON (`--mode garbage`). |
| `auth_error_peer.py` | Um par estrito 2026-07-28 que recusa chamadas com -32010, a menos que `WEATHER_TOKEN=let-me-in` esteja definido. `--guard-discover` também recusa a sondagem. |
| `http_peer.py` | Um par Streamable HTTP local que responde à sondagem com 401, 403 ou um 400 vazio. Apenas para testes. |
| `frozen_wire.py` | Funções auxiliares JSON-RPC da biblioteca padrão para os pares congelados. Não importam o SDK, pelo que uma atualização não pode alterar os bytes transmitidos. |
| `probe_client.py` | O cliente: um transporte que regista as comunicações, a política de fallback e `prove_revision`. |
| `observe_learn.py` | Observação opcional e explícita `--live` do endpoint público Learn: descoberta ou listagem do catálogo legado selecionada de forma independente, nunca uma chamada a uma ferramenta. |
| `traces/*.jsonl` | Registos de comunicações antes, depois e com fallback, incluídos no repositório. |
| `test_migration.py` | 25 testes offline, incluindo a interpretação de provas remotas datadas. |

## Executar

Experimente cada par. O tempo-limite predefinido da sondagem é de 10 segundos, porque uma
`MCPServer` pode demorar alguns segundos a iniciar.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Resultado esperado, por ordem:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

O segundo e o quarto comandos terminam com o código 1. Adicione `--trace my-run.jsonl` a
qualquer comando para guardar o respetivo registo em JSON Lines.

Para reescrever os registos incluídos no repositório, execute `python -W error probe_client.py --record-traces`.
O resultado é estável ao nível dos bytes, pelo que `git diff traces` permanece vazio, a menos que o SDK ou um
par altere o que é transmitido.

A [observação remota](../../remote-observations/README.md) contrasta
os pares congelados com um endpoint público datado. Os comandos de rede requerem
`--live`; nenhum dos testes abaixo contacta esse serviço.

## Verificar

```powershell
python -W error -m unittest -v test_migration
```

Ou, com pytest instalado, `python -m pytest -q`. O resultado esperado é
`Ran 25 tests` e `OK`. A
suite demora cerca de 20–60 segundos, sobretudo devido ao arranque dos processos dos pares. Cada par
é executado localmente, pelo que não precisa de rede. Os testes que aguardam por um par silencioso usam um
tempo-limite de 0,5 segundos, passado pelo teste, e não há pausas artificiais.

| Teste | O que comprova |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Um `DiscoverResult` seleciona 2026-07-28, e o único pedido antes da utilização de ferramentas é `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Um `-32022` reconhecido `data.supported` com `initialize`é repetido uma vez numa versão mutuamente suportada e nunca envia |
| `test_no_mutual_version_never_falls_back` | (. É executado contra o par do SDK e o par estrito.) b `-32022` Um `NoMutualVersionError`sem versão mutuamente suportada gera |
| `test_other_modern_errors_never_fall_back` | `-32020` , não um fallback. `-32021` e |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (provam que o par é moderno, por isso nunca desencadeiam um fallback.) c |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (-32601, -32602, -32000 e um resultado que não seja de descoberta desencadeiam todos um fallback, pelo que este não depende de um único código de erro.) d |
| `test_dead_peer_fails_within_the_bound` | A ausência de resposta dentro do tempo-limite injetado desencadeia um fallback quando permitido e é recusada nos restantes casos. `initialize` Um par que não responde à sondagem nem a |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | falha dentro do limite, e o registo das comunicações continua sem prova. `DowngradeRefusedError`Uma descida silenciosa de versão falha: um cliente que exige 2026-07-28 gera `require_modern` , e `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` gera `tools/call`não envia nenhuma sondagem. O par antigo executa |
| `test_permission_error_on_the_probe_never_falls_back` | , o SDK rejeita então a resposta e a verificação do registo assinala o problema. `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Um erro de permissões -32010 na sondagem nunca desencadeia |
| `test_http_401_and_403_never_trigger_downgrade` | Uma chamada recusada é uma falha na era moderna, não um motivo para mudar para uma versão inferior. Com o token, a mesma chamada é bem-sucedida. `PermissionDeniedError` Os erros HTTP 401 e 403 na sondagem geram |
| `test_http_empty_400_falls_back_only_when_allowed` | mesmo quando a versão legada é permitida. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Um HTTP 400 vazio é prova de compatibilidade legada, pelo que só desencadeia um fallback quando permitido. `mode="auto"` Documenta por que motivo a política do laboratório é mais estrita: o SDK 2.3.0 |
| `test_structured_content_matches_the_output_schema` | `structuredContent` faz downgrade perante um 401 simples. `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | valida em relação ao |
| `test_unsupported_feature_is_reported_not_failed` | Caso negativo. O conteúdo que não respeita o esquema é rejeitado em ambas as eras. `unsupported` A ausência de uma capacidade ou ferramenta é comunicada como |
| `test_committed_traces_prove_old_and_new` | e não envia nada. (Os registos incluídos no repositório comprovam a versão 2025-11-25), 2026-07-28 (antes)e depois |
| `test_fresh_captures_match_the_committed_traces` | , bem como um fallback intencional. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` Uma captura recente é igual ao registo incluído no repositório, pelo que uma alteração silenciosa dos dados transmitidos faz a CI falhar. `float` numa `InvalidSignature` gera |
| `test_observer_refuses_legacy_without_sending_initialize` | quando regista a ferramenta. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Uma observação moderna falhada nunca inicia silenciosamente um handshake legado. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Uma opção separada para a versão legada regista a revisão negociada e lista uma página do catálogo sem executar ferramentas. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Os erros HTTP 401 e 403 continuam a ser erros, não observações de compatibilidade bem-sucedidas. `--live` A omissão de |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | falha antes de qualquer ligação de rede ou criação de ficheiro de saída. |

As capturas Learn datadas não podem passar o controlo de provas de comunicação de julho. `python -m compileall -q .`.

Para verificar a compilação da pasta, execute [Regresse à](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->