# Migrácia peeru z novembra v jazyku Python

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Otestujte zmrazené staré a nové peery MCP a použite verziu 2025-11-25 len vtedy, keď to povolíte
; z komunikácie na úrovni protokolu dokážte, ktorá revízia sa použila. Najprv si prečítajte
[prehľad lekcie](../../README.md) .

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/a Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho. Jediná
pevne určená závislosť je MCP SDK 2.3.0. Testy používajú aj `jsonschema`, od ktorého SDK už
závisí. Ak ich chcete spúšťať pomocou pytest, nainštalujte aj `"pytest>=9.2.0,<10"` .

## Obsah tohto priečinka

| Súbor | Úloha |
| --- | --- |
| `modern_peer.py` | Migrovaný server. `MCPServer` z SDK 2.3.0 obsluhuje 2026-07-28 a stále prijíma `initialize` nadviazanie spojenia. |
| `legacy_peer.py` | Zmrazený server verzie 2025-11-25. `--discover-error` určuje, ako odpovie `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, alebo `silent`. |
| `broken_peer.py` | Peer, ktorý nikdy neodpovedá (`--mode silent`) ani neposiela JSON, (`--mode garbage`). |
| `auth_error_peer.py` | Prísny peer verzie 2026-07-28, ktorý odmieta volania s kódom -32010, ak nie je nastavená hodnota `WEATHER_TOKEN=let-me-in` je nastavená. `--guard-discover` odmieta aj sondu. |
| `http_peer.py` | Lokálny peer Streamable HTTP, ktorý odpovedá na sondu stavom 401, 403 alebo prázdnou odpoveďou 400. Len na testovanie. |
| `frozen_wire.py` | Pomocné funkcie JSON-RPC zo štandardnej knižnice pre zmrazené peery. Neimportujú SDK, takže aktualizácia nemôže zmeniť ich bajty. |
| `probe_client.py` | Klient: zaznamenávajúci transport, zásady náhradného riešenia a `prove_revision`. |
| `observe_learn.py` | Voliteľné, výslovné `--live` pozorovanie verejného koncového bodu Learn: zisťovanie alebo samostatne vybraný výpis staršieho katalógu, nikdy nie volanie nástroja. |
| `traces/*.jsonl` | Uložené trasovania pred zmenou, po nej a pri použití náhradného riešenia. |
| `test_migration.py` | 25 offline testov vrátane interpretácie vzdialených dôkazov s dátumom. |

## Spustenie

Vyskúšajte každý peer. Predvolený časový limit sondy je 10 sekúnd, pretože spustenie studeného procesu
`MCPServer` môže trvať niekoľko sekúnd.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Očakávaný výstup v tomto poradí:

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

Druhý a štvrtý príkaz sa ukončia s kódom 1. Pridajte `--trace my-run.jsonl` k
ľubovoľnému príkazu, aby sa zachovalo jeho trasovanie vo formáte JSON Lines.

Ak chcete prepísať uložené trasovania, spustite `python -W error probe_client.py --record-traces`.
Výstup je stabilný na úrovni bajtov, takže `git diff traces` zostane prázdny, pokiaľ SDK alebo nejaký peer nezmení údaje odosielané po sieti.
zmení, čo sa prenáša po sieti.

Voliteľné [vzdialené pozorovanie](../../remote-observations/README.md) porovnáva
zmrazené peery s verejným koncovým bodom s uvedeným dátumom. Jeho sieťové príkazy vyžadujú
`--live`; žiadny z nasledujúcich testov túto službu nekontaktuje.

## Overenie

```powershell
python -W error -m unittest -v test_migration
```

Alebo, ak máte nainštalovaný pytest, `python -m pytest -q`. Očakávajte
`Ran 25 tests` a `OK`. Celý
balík trvá približne 20 až 60 sekúnd, väčšinou pre spúšťanie procesov peerov. Každý peer
beží lokálne, takže nepotrebuje sieť. Testy, ktoré čakajú na tichý peer, používajú
časový limit 0,5 sekundy, ktorý im test odovzdá; nič sa nevykonáva pomocou sleep.

| Test | Čo dokazuje |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Klient `DiscoverResult` vyberá verziu 2026-07-28 a jedinou požiadavkou pred použitím nástrojov je `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Rozpoznaná chyba `-32022` pomocou `data.supported` sa raz zopakuje pri spoločnej verzii a nikdy sa neodošle `initialize`. Test sa spúšťa proti peeru SDK aj prísnemu peeru. |
| `test_no_mutual_version_never_falls_back` | (b) Klient `-32022` bez spoločnej verzie vyvolá chybu `NoMutualVersionError`, nie náhradné riešenie. |
| `test_other_modern_errors_never_fall_back` | `-32020` a `-32021` dokazujú, že peer je moderný, takže nikdy nespustia náhradné riešenie. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) Chyby -32601, -32602 a -32000, ako aj výsledok, ktorý neindikuje podporu, všetky vedú k náhradnému riešeniu, takže to nie je naviazané na jediný kód chyby. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Ak v rámci vloženého časového limitu nepríde odpoveď, použije sa náhradné riešenie, ak je povolené; inak sa odmietne. |
| `test_dead_peer_fails_within_the_bound` | Peer, ktorý neodpovedá ani na sondu, ani na `initialize` zlyhá v stanovenom limite a trasovanie zostane bez potvrdenia. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tiché zníženie verzie zlyhá: klient vyžadujúci 2026-07-28 vyvolá chybu `DowngradeRefusedError`, a `require_modern` vyvolá chybu `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` neodošle sondu. Starý peer beží `tools/call`, SDK potom odmietne odpoveď a ochranná kontrola trasovania na to upozorní. |
| `test_permission_error_on_the_probe_never_falls_back` | Chyba povolení -32010 pri sonde nikdy nespustí `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Odmietnuté volanie je v modernej ére zlyhaním, nie dôvodom na prechod na staršiu verziu. S tokenom to isté volanie uspeje. |
| `test_http_401_and_403_never_trigger_downgrade` | Stavy HTTP 401 a 403 pri sonde vyvolajú chybu `PermissionDeniedError` aj vtedy, keď je povolená staršia verzia. |
| `test_http_empty_400_falls_back_only_when_allowed` | Prázdna odpoveď HTTP 400 je dôkazom podpory staršej verzie, takže k náhradnému riešeniu dôjde len vtedy, keď je povolené. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Vysvetľuje, prečo sú zásady tohto laboratória prísnejšie: SDK 2.3.0 `mode="auto"` prejde na staršiu verziu už pri samotnej odpovedi 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` overuje sa podľa inzerovanej hodnoty `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatívny prípad. Obsah porušujúci schému sa odmietne v oboch obdobiach. |
| `test_unsupported_feature_is_reported_not_failed` | Chýbajúca schopnosť alebo nástroj sa nahlási ako `unsupported` a neodošle sa nič. |
| `test_committed_traces_prove_old_and_new` | Uložené trasovania dokazujú verziu 2025-11-25 (pred), 2026-07-28 (po)a zámerné použitie náhradného riešenia. |
| `test_fresh_captures_match_the_committed_traces` | Nové zachytenie sa zhoduje s uloženým trasovaním, takže tichá zmena komunikácie spôsobí zlyhanie CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` na `float` vyvolá chybu `InvalidSignature` pri registrácii nástroja. |
| `test_observer_refuses_legacy_without_sending_initialize` | Neúspešné pozorovanie modernej verzie nikdy potichu nespustí nadviazanie spojenia so staršou verziou. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Samostatné výslovné povolenie staršej verzie zaznamená dohodnutú revíziu a vypíše stránku katalógu bez spustenia nástroja. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Stavy HTTP 401 a 403 zostávajú chybami, nie úspešnými pozorovaniami kompatibility. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Vynechanie `--live` zlyhá ešte pred nadviazaním sieťového spojenia alebo vytvorením výstupného súboru. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Zachytenia služby Learn s uvedeným dátumom neprejdú kontrolou dôkazov z komunikácie pre verziu z júla. |

Ak chcete skontrolovať, či sa priečinok skompiluje, spustite `python -m compileall -q .`.

Vráťte sa na [prehľad lekcie](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->