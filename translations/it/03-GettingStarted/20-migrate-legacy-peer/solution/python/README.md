# Migrare un peer di novembre in Python

> Questa lezione è dedicata alla [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esamina peer MCP vecchi e nuovi congelati, ripiega su 2025-11-25 solo se lo consenti
e dimostra dal traffico di rete quale revisione è stata usata. Leggi prima la
[panoramica della lezione](../../README.md) .

## Prerequisiti e configurazione

Usa Python 3.13.17. In questa directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS/Linux, attivalo con `source .venv/bin/activate` invece. L'unica
dipendenza fissata è MCP SDK 2.3.0. I test usano anche `jsonschema`, già inclusa tra le dipendenze dell'SDK
. Per eseguirli con pytest, installa anche `"pytest>=9.2.0,<10"` .

## Contenuto di questa cartella

| File | Ruolo |
| --- | --- |
| `modern_peer.py` | Il server migrato. `MCPServer` di SDK 2.3.0 serve 2026-07-28 e accetta ancora un handshake `initialize` . |
| `legacy_peer.py` | Un server 2025-11-25 congelato. `--discover-error` sceglie come rispondere `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, oppure `silent`. |
| `broken_peer.py` | Un peer che non risponde mai (`--mode silent`) o scrive dati non JSON (`--mode garbage`). |
| `auth_error_peer.py` | Un peer rigoroso 2026-07-28 che rifiuta le chiamate con -32010 a meno che `WEATHER_TOKEN=let-me-in` non sia impostato. `--guard-discover` rifiuta anche la sonda. |
| `http_peer.py` | Un peer HTTP Streamable locale che risponde alla sonda con 401, 403 o un 400 vuoto. Solo per i test. |
| `frozen_wire.py` | Helper JSON-RPC della libreria standard per i peer congelati. Non importano l'SDK, quindi un aggiornamento non può modificarne i byte. |
| `probe_client.py` | Il client: un trasporto con registrazione, la policy di ripiego e `prove_revision`. |
| `observe_learn.py` | Facoltativa, esplicita `--live` osservazione dell'endpoint pubblico Learn: individuazione o un elenco del catalogo legacy selezionato indipendentemente, mai una chiamata a uno strumento. |
| `traces/*.jsonl` | Tracce salvate di prima, dopo e del ripiego. |
| `test_migration.py` | 25 test offline, inclusa l'interpretazione delle evidenze remote datate. |

## Esecuzione

Prova ogni peer. Il timeout predefinito della sonda è di 10 secondi, perché un
`MCPServer` può impiegare alcuni secondi ad avviarsi.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Output previsto, nell'ordine:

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

Il secondo e il quarto comando terminano con codice 1. Aggiungi `--trace my-run.jsonl` a
qualsiasi comando per mantenere la traccia JSON Lines.

Per riscrivere le tracce salvate, esegui `python -W error probe_client.py --record-traces`.
L'output è stabile byte per byte, quindi `git diff traces` rimane vuoto a meno che l'SDK o un
peer non modifichi ciò che viene trasmesso.

L'osservazione [remota](../../remote-observations/README.md) confronta
i peer congelati con un endpoint pubblico datato. I relativi comandi di rete richiedono
`--live`; nessuno dei test seguenti contatta quel servizio.

## Verifica

```powershell
python -W error -m unittest -v test_migration
```

Oppure, se pytest è installato, `python -m pytest -q`. Aspettati
`Ran 25 tests` e `OK`. La
suite richiede circa 20–60 secondi, soprattutto per avviare i processi dei peer. Ogni peer
viene eseguito localmente, quindi non serve una connessione di rete. I test che attendono un peer silenzioso usano un
timeout di 0,5 secondi passato dal test, senza pause.

| Test | Cosa dimostra |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Un `DiscoverResult` seleziona 2026-07-28 e l'unica richiesta prima di usare gli strumenti è `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Un `-32022` riconosciuto con `data.supported` esegue un solo nuovo tentativo con una versione supportata da entrambi e non invia mai `initialize`. Viene eseguito sul peer SDK e su quello rigoroso. |
| `test_no_mutual_version_never_falls_back` | (b) Un `-32022` senza una versione supportata da entrambi genera `NoMutualVersionError`, non un ripiego. |
| `test_other_modern_errors_never_fall_back` | `-32020` e `-32021` dimostrano che il peer è moderno, quindi non attivano mai un ripiego. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 e un risultato non discover attivano tutti il ripiego, che quindi non dipende da un solo codice di errore. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Se non arriva risposta entro il timeout iniettato, si ripiega quando consentito e si rifiuta altrimenti. |
| `test_dead_peer_fails_within_the_bound` | Un peer che non risponde né alla sonda né a `initialize` fallisce entro il limite e la traccia resta non dimostrata. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Un downgrade silenzioso fallisce: un client che richiede 2026-07-28 genera `DowngradeRefusedError`, e `require_modern` genera `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` non invia alcuna sonda. Il peer vecchio esegue `tools/call`, l'SDK rifiuta quindi la risposta e il controllo della traccia lo segnala. |
| `test_permission_error_on_the_probe_never_falls_back` | Un errore di autorizzazione -32010 sulla sonda non attiva mai `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Una chiamata rifiutata è un errore nell'era moderna, non un motivo per effettuare un downgrade. Con il token, la stessa chiamata riesce. |
| `test_http_401_and_403_never_trigger_downgrade` | Le risposte HTTP 401 e 403 alla sonda generano `PermissionDeniedError` anche quando è consentito il legacy. |
| `test_http_empty_400_falls_back_only_when_allowed` | Un HTTP 400 vuoto è un'evidenza legacy, quindi attiva il ripiego solo se consentito. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Spiega perché la policy del laboratorio è più rigorosa: SDK 2.3.0 `mode="auto"` effettua il downgrade in caso di un 401 senza ulteriori dettagli. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` convalida rispetto a quanto pubblicizzato `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Caso negativo. Il contenuto che non rispetta lo schema viene rifiutato in entrambe le epoche. |
| `test_unsupported_feature_is_reported_not_failed` | Una funzionalità o uno strumento mancante viene segnalato come `unsupported` e non invia nulla. |
| `test_committed_traces_prove_old_and_new` | Le tracce salvate dimostrano 2025-11-25 (prima), 2026-07-28 (dopo), e un ripiego intenzionale. |
| `test_fresh_captures_match_the_committed_traces` | Una nuova acquisizione coincide con la traccia salvata, quindi una modifica silenziosa al traffico di rete fa fallire CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` su un `float` parametro genera `InvalidSignature` quando registri lo strumento. |
| `test_observer_refuses_legacy_without_sending_initialize` | Un'osservazione moderna non riuscita non avvia mai silenziosamente un handshake legacy. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Un opt-in legacy separato registra la revisione negoziata ed elenca una pagina del catalogo senza eseguire strumenti. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Le risposte HTTP 401 e 403 restano errori, non osservazioni di compatibilità riuscite. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | L'omissione di `--live` causa un errore prima di qualsiasi connessione di rete o creazione di file di output. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Le acquisizioni Learn datate non possono superare il requisito probatorio relativo al traffico di luglio. |

Per verificare la compilazione della cartella, esegui `python -m compileall -q .`.

Torna alla [panoramica della lezione](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->