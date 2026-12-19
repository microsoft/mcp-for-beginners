# Migre um peer de novembro em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sonde peers MCP antigos e novos congelados, e volte para 2025-11-25 somente quando você permitir
isso, e comprove pelo tráfego qual revisão foi executada. Leia primeiro a
[visão geral da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso. A única
versão fixada é o MCP SDK 2.3.0. Os testes também usam `jsonschema`, que o SDK já
tem como dependência. Para executá-los com pytest, instale `"pytest>=9.2.0,<10"` também.

## O que há nesta pasta

| Arquivo | Função |
| --- | --- |
| `modern_peer.py` | O servidor migrado. `MCPServer` do SDK 2.3.0 serve 2026-07-28 e ainda aceita um `initialize` handshake. |
| `legacy_peer.py` | Um servidor congelado de 2025-11-25. `--discover-error` determina como responde a `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, ou `silent`. |
| `broken_peer.py` | Um peer que nunca responde (`--mode silent`) ou envia conteúdo que não seja JSON (`--mode garbage`). |
| `auth_error_peer.py` | Um peer estrito de 2026-07-28 que recusa chamadas com -32010 a menos que `WEATHER_TOKEN=let-me-in` esteja definido. `--guard-discover` também recusa a sondagem. |
| `http_peer.py` | Um peer HTTP Streamable local que responde à sondagem com 401, 403 ou um 400 vazio. Apenas para testes. |
| `frozen_wire.py` | Helpers JSON-RPC da biblioteca padrão para os peers congelados. Eles não importam o SDK, então uma atualização não pode alterar os bytes enviados. |
| `probe_client.py` | O cliente: um transporte de gravação, a política de fallback e `prove_revision`. |
| `observe_learn.py` | observação opcional e explícita `--live` do endpoint público do Learn: descoberta ou listagem de catálogo legado selecionada de forma independente, nunca uma chamada de ferramenta. |
| `traces/*.jsonl` | Rastros de antes, depois e fallback, já confirmados no repositório. |
| `test_migration.py` | 25 testes offline, incluindo a interpretação de evidências remotas datadas. |

## Executar

Teste cada peer. O tempo limite padrão da sondagem é de 10 segundos, porque um
`MCPServer` pode levar alguns segundos para iniciar.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Saída esperada, nesta ordem:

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

Os segundo e quarto comandos terminam com o código 1. Adicione `--trace my-run.jsonl` a
qualquer comando para manter seu rastro de linhas JSON.

Para regravar os rastros confirmados no repositório, execute `python -W error probe_client.py --record-traces`.
A saída é estável byte a byte, então `git diff traces` permanece vazio, a menos que o SDK ou um
peer altere o que é enviado pela rede.

A [observação remota](../../remote-observations/README.md) contrasta
os peers congelados com um endpoint público datado. Os comandos de rede dele exigem
`--live`; nenhum dos testes abaixo acessa esse serviço.

## Verificar

```powershell
python -W error -m unittest -v test_migration
```

Ou, com pytest instalado, `python -m pytest -q`Espere
`Ran 25 tests` e `OK`. A
suíte leva cerca de 20–60 segundos, principalmente para iniciar os processos dos peers. Cada peer
é executado localmente, portanto não precisa de rede. Os testes que aguardam um peer silencioso usam um
tempo limite de 0,5 segundo, passado pelo teste, sem nenhuma pausa.

| Teste | O que comprova |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` seleciona 2026-07-28, e a única solicitação antes do uso de ferramentas é `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Um erro reconhecido `-32022` com `data.supported` tenta novamente uma vez em uma versão em comum e nunca envia `initialize`. Ele é executado com o peer do SDK e com o peer estrito. |
| `test_no_mutual_version_never_falls_back` | (b) Uma `-32022` sem uma versão em comum gera `NoMutualVersionError`, não um fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` e `-32021` comprovam que o peer é moderno, então nunca acionam um fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 e um resultado que não seja de descoberta acionam o fallback, portanto ele não depende de um único código de erro. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) A ausência de resposta dentro do tempo limite injetado aciona o fallback quando permitido e é recusada caso contrário. |
| `test_dead_peer_fails_within_the_bound` | Um peer que não responde nem à sondagem nem a `initialize` falha dentro do limite, e o rastro permanece sem comprovação. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Um downgrade silencioso falha: um cliente que exige 2026-07-28 gera `DowngradeRefusedError`e `require_modern` gera `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` não envia nenhuma sondagem. O peer antigo executa `tools/call`, o SDK então rejeita a resposta, e a proteção do rastro sinaliza o problema. |
| `test_permission_error_on_the_probe_never_falls_back` | Um erro de permissão -32010 na sondagem nunca aciona `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Uma chamada recusada é uma falha na era moderna, não um motivo para fazer downgrade. Com o token, a mesma chamada funciona. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 e 403 na sondagem geram `PermissionDeniedError` mesmo quando o uso de legado é permitido. |
| `test_http_empty_400_falls_back_only_when_allowed` | Um HTTP 400 vazio é evidência de legado, então só aciona o fallback quando permitido. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Documenta por que a política do laboratório é mais estrita: o SDK 2.3.0 `mode="auto"` faz downgrade diante de um 401 sem detalhes. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` valida em relação ao que foi anunciado `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Caso negativo. Conteúdo que viola o esquema é rejeitado nas duas eras. |
| `test_unsupported_feature_is_reported_not_failed` | Uma capacidade ou ferramenta ausente é reportada como `unsupported` e não envia nada. |
| `test_committed_traces_prove_old_and_new` | Os rastros confirmados no repositório comprovam 2025-11-25 (antes), 2026-07-28 (depois), e um fallback intencional. |
| `test_fresh_captures_match_the_committed_traces` | Uma captura nova é idêntica ao rastro confirmado no repositório, então uma alteração silenciosa no tráfego faz o CI falhar. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` em um `float` parâmetro gera `InvalidSignature` ao registrar a ferramenta. |
| `test_observer_refuses_legacy_without_sending_initialize` | Uma observação moderna com falha nunca inicia silenciosamente um handshake legado. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Uma opção separada de legado registra a revisão negociada e lista uma página do catálogo sem executar ferramentas. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 e 403 continuam sendo erros, não observações de compatibilidade bem-sucedidas. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Omitir `--live` falha antes de qualquer conexão de rede ou criação de arquivo de saída. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | As capturas datadas do Learn não passam pelo critério de evidência de tráfego de julho. |

Para verificar a compilação da pasta, execute `python -m compileall -q .`.

Volte para a [visão geral da lição](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->