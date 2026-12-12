# Migrácia peeru z novembra v jazyku Python

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Otestujte zmrazené staré a nové peery MCP, použite verziu 2025-11-25 ako záložnú iba vtedy, keď to povolíte,
a overte na úrovni prenosu, ktorá revízia sa použila. Najprv si prečítajte
[prehľad lekcie](../../README.md) .

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/a Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho. Jedinou
uzamknutou verziou je MCP SDK 2.3.0. Testy používajú aj `jsonschema`, od ktorého SDK už
závisí. Ak ich chcete spustiť pomocou pytest, nainštalujte aj `"pytest>=9.2.0,<10"` .

## Obsah tohto priečinka

| Súbor | Úloha |
| --- | --- |
| `modern_peer.py` | Migrovaný server. `MCPServer` z SDK 2.3.0 obsluhuje verziu 2026-07-28 a stále prijíma handshake `initialize` . |
| `legacy_peer.py` | Zmrazený server verzie 2025-11-25. `--discover-error` určuje, ako odpovedá `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, prípadne `silent`. |
| `broken_peer.py` | Peer, ktorý nikdy neodpovedá (`--mode silent`) ani neposiela obsah vo formáte JSON (`--mode garbage`). |
| `auth_error_peer.py` | Prísny peer verzie 2026-07-28, ktorý odmieta volania s kódom -32010, pokiaľ nie je nastavené `WEATHER_TOKEN=let-me-in` . `--guard-discover` odmieta aj sondu. |
| `http_peer.py` | Lokálny peer Streamable HTTP, ktorý na sondu odpovedá stavom 401, 403 alebo prázdnym stavom 400. Iba testy. |
| `frozen_wire.py` | Pomocné funkcie JSON-RPC zo štandardnej knižnice pre zmrazené peery. Neimportujú SDK, takže aktualizácia nemôže zmeniť ich bajty. |
| `probe_client.py` | Klient: transport zaznamenávajúci komunikáciu, pravidlá záložného režimu a `prove_revision`. |
| `observe_learn.py` | Voliteľné, explicitné `--live` pozorovanie verejného koncového bodu Learn: zisťovanie alebo samostatne vybraný výpis staršieho katalógu, nikdy nie volanie nástroja. |
| `traces/*.jsonl` | Uložené trasovania pred zmenou, po nej a pri použití záložného režimu. |
| `test_migration.py` | 25 offline testov vrátane interpretácie datovaných vzdialených dôkazov. |

## Spustenie

Vyskúšajte každý peer. Predvolený časový limit sondy je 10 sekúnd, pretože spustenie studeného
`MCPServer` môže trvať niekoľko sekúnd.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Očakávaný výstup v danom poradí:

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

Druhý a štvrtý príkaz skončia s kódom 1. Pridajte `--trace my-run.jsonl` k
ľubovoľnému príkazu, ak chcete zachovať jeho trasovanie vo formáte JSON Lines.

Ak chcete prepísať uložené trasovania, spustite `python -W error probe_client.py --record-traces`.
Výstup je stabilný na úrovni bajtov, takže `git diff traces` zostane prázdne, pokiaľ SDK alebo
peer nezmení komunikáciu na úrovni prenosu.

Voliteľné [vzdialené pozorovanie](../../remote-observations/README.md) porovnáva
zmrazené peery s datovaným verejným koncovým bodom. Sieťové príkazy vyžadujú
`--live`; žiadny z testov nižšie túto službu nekontaktuje.

## Overenie

```powershell
python -W error -m unittest -v test_migration
```

Alebo, ak máte nainštalovaný pytest, `python -m pytest -q`. Očakávajte
`Ran 25 tests` a `OK`.
Súprava testov trvá približne 20–60 sekúnd, väčšinou pre spúšťanie procesov peerov. Každý peer
beží lokálne, preto nepotrebuje sieťové pripojenie. Testy, ktoré čakajú na tichý peer, používajú
časový limit 0,5 sekundy, ktorý sa odovzdáva testu; nič sa nevykonáva s prestávkou.

| Test | Čo overuje |
| --- | --- |
| `test_discover_success_runs_modern` | (a) A `DiscoverResult` vyberie verziu 2026-07-28 a jedinou požiadavkou pred použitím nástroja je `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Rozpoznaný `-32022` s `data.supported` sa raz zopakuje pri vzájomne podporovanej verzii a nikdy neodošle `initialize`. Test sa spúšťa proti peeru SDK aj prísnemu peeru. |
| `test_no_mutual_version_never_falls_back` | (b) A `-32022` bez vzájomne podporovanej verzie vyvolá chybu `NoMutualVersionError`, nie záložný režim. |
| `test_other_modern_errors_never_fall_back` | `-32020` a `-32021` dokazujú, že peer je moderný, takže nikdy nespustia záložný režim. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 a výsledok, ktorý neumožňuje zisťovanie, všetky aktivujú záložný režim, takže ten nie je naviazaný na jediný kód chyby. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Ak odpoveď nepríde v rámci zadaného časového limitu, použije sa záložný režim, keď je povolený, a inak sa odmietne. |
| `test_dead_peer_fails_within_the_bound` | Peer, ktorý neodpovedá ani na sondu, ani na `initialize` zlyhá v stanovenom časovom limite a trasovanie zostane bez overenia. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tiché zníženie verzie zlyhá: klient vyžadujúci verziu 2026-07-28 vyvolá chybu `DowngradeRefusedError`, a `require_modern` vyvolá chybu `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` neodošle sondu. Starý peer spustí `tools/call`, SDK potom odmietne odpoveď a kontrola trasovania to označí. |
| `test_permission_error_on_the_probe_never_falls_back` | Chyba oprávnení -32010 pri sonde nikdy nespustí `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Odmietnuté volanie je v modernej ére zlyhaním, nie dôvodom na prechod na staršiu verziu. S tokenom bude rovnaké volanie úspešné. |
| `test_http_401_and_403_never_trigger_downgrade` | Stavové kódy HTTP 401 a 403 pri sonde vyvolajú chybu `PermissionDeniedError` aj vtedy, keď je povolená staršia verzia. |
| `test_http_empty_400_falls_back_only_when_allowed` | Prázdna odpoveď HTTP 400 je dôkazom staršej verzie, takže záložný režim sa použije iba vtedy, keď je povolený. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumentuje, prečo sú pravidlá tohto laboratória prísnejšie: SDK 2.3.0 `mode="auto"` prejde na staršiu verziu pri samotnej odpovedi 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` overuje podľa inzerovanej `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatívny prípad. Obsah porušujúci schému sa odmietne v oboch obdobiach. |
| `test_unsupported_feature_is_reported_not_failed` | Chýbajúca schopnosť alebo nástroj sa nahlási ako `unsupported` a nič sa neodošle. |
| `test_committed_traces_prove_old_and_new` | Uložené trasovania dokazujú verziu 2025-11-25 (pred), 2026-07-28 (po)a zámerný prechod na záložnú verziu. |
| `test_fresh_captures_match_the_committed_traces` | Nové zachytené trasovanie sa zhoduje s uloženým, takže tichá zmena komunikácie spôsobí zlyhanie CI. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` v rámci `float` vyvolá chybu `InvalidSignature` pri registrácii nástroja. |
| `test_observer_refuses_legacy_without_sending_initialize` | Neúspešné moderné pozorovanie nikdy potichu nespustí handshake so staršou verziou. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Samostatné explicitné povolenie staršej verzie zaznamená dohodnutú revíziu a zobrazí stránku katalógu bez spustenia nástroja. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Stavy HTTP 401 a 403 zostávajú chybami, nie úspešnými pozorovaniami kompatibility. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Vynechanie `--live` zlyhá ešte pred akýmkoľvek sieťovým pripojením alebo vytvorením výstupného súboru. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Datované záznamy Learn nemôžu prejsť júlovou bránou dôkazov na úrovni prenosu. |

Ak chcete skontrolovať, či sa priečinok skompiluje, spustite `python -m compileall -q .`.

Vráťte sa na [prehľad lekcie](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->