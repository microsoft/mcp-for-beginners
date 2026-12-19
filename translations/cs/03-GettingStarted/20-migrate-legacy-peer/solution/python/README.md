# Migrace listopadového peeru v Pythonu

> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Otestujte zmrazené staré i nové peery MCP a na 2025-11-25 přejděte zpět pouze tehdy, když to povolíte
a z komunikace prokažte, která revize byla použita. Nejprve si přečtěte
[přehled lekce](../../README.md) .

## Požadavky a nastavení

Použijte Python 3.13.17. V tomto adresáři:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS//Linux aktivujte pomocí `source .venv/bin/activate` místo toho. Jedinou
pevně připnutou závislostí je MCP SDK 2.3.0. Testy používají také `jsonschema`, na které SDK už
závisí. Chcete-li je spouštět pomocí pytest, nainstalujte také `"pytest>=9.2.0,<10"` .

## Co je v této složce

| Soubor | Úloha |
| --- | --- |
| `modern_peer.py` | Migrovaný server. `MCPServer` z SDK 2.3.0 obsluhuje verzi 2026-07-28 a stále přijímá `initialize` handshake. |
| `legacy_peer.py` | Zmrazený server verze 2025-11-25. `--discover-error` volí, jak odpoví `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, nebo `silent`. |
| `broken_peer.py` | Peer, který nikdy neodpovídá (`--mode silent`) ani nezapisuje neplatný JSON (`--mode garbage`). |
| `auth_error_peer.py` | Striktní peer verze 2026-07-28, který odmítá volání s chybou -32010, pokud není nastaveno `WEATHER_TOKEN=let-me-in` je nastaveno. `--guard-discover` odmítá také sondu. |
| `http_peer.py` | Lokální peer Streamable HTTP, který na sondu odpovídá stavem 401, 403 nebo prázdnou odpovědí 400. Pouze pro testy. |
| `frozen_wire.py` | Pomocné funkce JSON-RPC ze standardní knihovny pro zmrazené peery. Neimportují SDK, takže aktualizace nemůže změnit jejich bajty. |
| `probe_client.py` | Klient: transport zaznamenávající komunikaci, zásady pro přechod zpět a `prove_revision`. |
| `observe_learn.py` | Volitelné, explicitní `--live` pozorování veřejného koncového bodu Learn: zjišťování nebo samostatně vybraný výpis staršího katalogu, nikdy nevolání nástroje. |
| `traces/*.jsonl` | Uložené trasovací záznamy před změnou, po ní a při přechodu zpět. |
| `test_migration.py` | 25 offline testů včetně interpretace datovaných vzdálených důkazů. |

## Spuštění

Vyzkoušejte každý peer. Výchozí časový limit sondy je 10 sekund, protože studený start
`MCPServer` může trvat několik sekund.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Očekávaný výstup v daném pořadí:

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

Druhý a čtvrtý příkaz skončí s kódem 1. Přidejte `--trace my-run.jsonl` k
libovolnému příkazu, chcete-li zachovat jeho trasovací záznam ve formátu JSON Lines.

Chcete-li přepsat uložené trasovací záznamy, spusťte `python -W error probe_client.py --record-traces`.
Výstup je stabilní po bajtech, takže `git diff traces` zůstane prázdný, pokud SDK nebo některý
peer nezmění obsah komunikace.

Volitelné [vzdálené pozorování](../../remote-observations/README.md) porovnává
zmrazené peery s datovaným veřejným koncovým bodem. Jeho síťové příkazy vyžadují
`--live`; žádný z níže uvedených testů tuto službu nekontaktuje.

## Ověření

```powershell
python -W error -m unittest -v test_migration
```

Nebo, pokud máte nainstalovaný pytest, `python -m pytest -q`. Očekávejte
`Ran 25 tests` a `OK`. Sada
trvá přibližně 20–60 sekund, většinou kvůli spouštění procesů peerů. Každý peer
běží lokálně, takže nepotřebuje síť. Testy, které čekají na tichý peer, používají
časový limit 0,5 sekundy předaný testem; nic se neuspává.

| Test | Co dokazuje |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Peer `DiscoverResult` vybere verzi 2026-07-28 a jediným požadavkem před použitím nástrojů je `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Rozpoznaný `-32022` s `data.supported` jednou zopakuje požadavek s verzí podporovanou oběma stranami a nikdy neodešle `initialize`. Probíhá test proti peeru SDK i striktnímu peeru. |
| `test_no_mutual_version_never_falls_back` | (b) Peer `-32022` bez společné verze vyvolá chybu `NoMutualVersionError`, nikoli přechod zpět. |
| `test_other_modern_errors_never_fall_back` | `-32020` a `-32021` prokazují, že peer je moderní, takže nikdy nespustí přechod zpět. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 a výsledek „nelze zjistit“ vedou k přechodu zpět, takže tento postup není navázán na jediný kód chyby. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Pokud v rámci zadaného časového limitu nepřijde žádná odpověď, dojde k přechodu zpět, je-li povolen; jinak je odmítnut. |
| `test_dead_peer_fails_within_the_bound` | Peer, který neodpovídá ani na sondu, ani na `initialize` selže v rámci limitu a trasovací záznam zůstane bez důkazu. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tiché snížení verze selže: klient vyžadující verzi 2026-07-28 vyvolá chybu `DowngradeRefusedError`, a `require_modern` vyvolá chybu `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` neodešle sondu. Starý peer se spustí `tools/call`, SDK pak odmítne odpověď a kontrola trasovacího záznamu na problém upozorní. |
| `test_permission_error_on_the_probe_never_falls_back` | Chyba oprávnění -32010 při sondě nikdy nespustí `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Odmítnuté volání je v moderní době chyba, nikoli důvod ke snížení verze. Se tokenem stejné volání uspěje. |
| `test_http_401_and_403_never_trigger_downgrade` | Stavy HTTP 401 a 403 při sondě vyvolají chybu `PermissionDeniedError` i v případě, že je povolen starší režim. |
| `test_http_empty_400_falls_back_only_when_allowed` | Prázdná odpověď HTTP 400 je důkazem staršího režimu, takže k přechodu zpět dojde pouze tehdy, když je povolen. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumentuje, proč jsou zásady tohoto laboratorního cvičení přísnější: SDK 2.3.0 `mode="auto"` přejde zpět při samotné odpovědi 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ověřuje shodu s inzerovaným `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativní případ. Obsah, který porušuje schéma, je odmítnut v obou režimech. |
| `test_unsupported_feature_is_reported_not_failed` | Chybějící schopnost nebo nástroj je nahlášen jako `unsupported` a nic se neodešle. |
| `test_committed_traces_prove_old_and_new` | Uložené trasovací záznamy dokazují, že verze 2025-11-25 byla použita (před), 2026-07-28 (po)a při záměrném přechodu zpět. |
| `test_fresh_captures_match_the_committed_traces` | Nový záznam odpovídá uloženému, takže tichá změna komunikace způsobí selhání CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` u `float` vyvolá chybu `InvalidSignature` při registraci nástroje. |
| `test_observer_refuses_legacy_without_sending_initialize` | Neúspěšné moderní pozorování nikdy potichu nespustí handshake ve starším režimu. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Samostatné výslovné povolení staršího režimu zaznamená vyjednanou revizi a vypíše stránku katalogu bez spuštění nástroje. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Stavy HTTP 401 a 403 zůstávají chybami, nikoli úspěšnými pozorováními kompatibility. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Vynechání `--live` způsobí selhání ještě před navázáním síťového spojení nebo vytvořením výstupního souboru. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Datované záznamy Learn nemohou splnit požadavek na důkazy o komunikaci podle specifikace z července. |

Chcete-li provést kontrolu kompilace této složky, spusťte `python -m compileall -q .`.

Vraťte se na [přehled lekce](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->