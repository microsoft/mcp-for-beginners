# Migracija novembrskega vrstnika v Pythonu

> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Preizkusite zamrznjena stara in nova vrstnika MCP, na različico 2025-11-25 pa preklopite samo, če to dovolite
in na podlagi prometa dokažite, katera različica je bila uporabljena. Najprej preberite
[pregled lekcije](../../README.md) .

## Predpogoji in nastavitev

Uporabite Python 3.13.17. V tem imeniku:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V macOS/in Linuxu aktivirajte z `source .venv/bin/activate` namesto tega. Edina
pripeta različica je MCP SDK 2.3.0. Preizkusi uporabljajo tudi `jsonschema`, od katerega je SDK že
odvisen. Če jih želite zagnati s pytestom, namestite tudi `"pytest>=9.2.0,<10"` .

## Vsebina te mape

| Datoteka | Vloga |
| --- | --- |
| `modern_peer.py` | Migrirani strežnik. `MCPServer` iz SDK 2.3.0 ponuja različico 2026-07-28 in še vedno sprejema rokovanje `initialize` . |
| `legacy_peer.py` | Zamrznjen strežnik različice 2025-11-25. `--discover-error` izbere, kako odgovori `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, oziroma `silent`. |
| `broken_peer.py` | Vrstnik, ki nikoli ne odgovori (`--mode silent`) ali ne pošlje podatkov v obliki JSON (`--mode garbage`). |
| `auth_error_peer.py` | Strogi vrstnik različice 2026-07-28, ki zavrne klice s kodo -32010, razen če je nastavljen `WEATHER_TOKEN=let-me-in` . `--guard-discover` zavrne tudi preizkusno zahtevo. |
| `http_peer.py` | Lokalni vrstnik Streamable HTTP, ki na preizkusno zahtevo odgovori s kodo 401, 403 ali s praznim odgovorom 400. Samo za preizkuse. |
| `frozen_wire.py` | Pomožne funkcije za JSON-RPC iz standardne knjižnice za zamrznjene vrstnike. Ne uvozijo SDK-ja, zato nadgradnja ne more spremeniti poslanih bajtov. |
| `probe_client.py` | Odjemalec: transport, ki beleži promet, pravilnik za preklop na rezervno možnost in `prove_revision`. |
| `observe_learn.py` | Neobvezno, izrecno `--live` opazovanje javne končne točke Learn: odkrivanje ali neodvisno izpisan seznam kataloga starejše različice, nikoli klic orodja. |
| `traces/*.jsonl` | Shranjeni sledi pred spremembo, po njej in ob preklopu na rezervno možnost. |
| `test_migration.py` | 25 neomrežnih preizkusov, vključno z razlago oddaljenih dokazov z datumom. |

## Zagon

Preizkusite vsakega vrstnika. Privzeta časovna omejitev preizkusne zahteve je 10 sekund, saj se lahko hladno zagnani
`MCPServer` zažene šele po nekaj sekundah.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Pričakovani izpis po vrsti:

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

Drugi in četrti ukaz se končata z izhodno kodo 1. Dodajte `--trace my-run.jsonl` poljubnemu ukazu
in ohranite njegov zapis sledenja JSON Lines.

Shranjene sledi znova ustvarite z ukazom `python -W error probe_client.py --record-traces`.
Izhodni podatki so vedno enaki na ravni bajtov, zato `git diff traces` ostane prazen, razen če SDK ali kakšen
vrstnik spremeni podatke, poslane po žici.

Neobvezno [oddaljeno opazovanje](../../remote-observations/README.md) primerja
zamrznjene vrstnike z javno končno točko z določenim datumom. Njeni omrežni ukazi zahtevajo
`--live`; noben od spodnjih preizkusov ne vzpostavi stika s to storitvijo.

## Preverjanje

```powershell
python -W error -m unittest -v test_migration
```

Če imate nameščen pytest, lahko namesto tega zaženete `python -m pytest -q`. Pričakujte
`Ran 25 tests` in `OK`. Zbirka
preizkusov traja približno 20–60 sekund, večinoma zaradi zagona procesov vrstnikov. Vsak vrstnik
se izvaja lokalno, zato omrežje ni potrebno. Preizkusi, ki čakajo na tihega vrstnika, uporabljajo
časovno omejitev 0,5 sekunde, ki jo poda preizkus; čakanja s funkcijo sleep ni.

| Preizkus | Kaj dokazuje |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Odjemalec `DiscoverResult` izbere 2026-07-28, edina zahteva pred uporabo orodja pa je `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Prepoznana napaka `-32022` s kodo `data.supported` se enkrat ponovi pri skupni različici in nikoli ne pošlje `initialize`. Preizkus se izvaja z vrstnikom SDK in strogim vrstnikom. |
| `test_no_mutual_version_never_falls_back` | (b) Napaka `-32022` brez skupne različice sproži izjemo `NoMutualVersionError`, ne pa preklopa na rezervno možnost. |
| `test_other_modern_errors_never_fall_back` | `-32020` in `-32021` dokazujeta, da je vrstnik sodoben, zato nikoli ne sprožita preklopa na rezervno možnost. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) Napake -32601, -32602, -32000 in rezultat, ki ne potrjuje odkrivanja, vse sprožijo preklop na rezervno možnost, zato ta ni vezan na eno samo kodo napake. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Če vbrizgana časovna omejitev poteče brez odgovora, se ob dovoljenem preklopu uporabi rezervna možnost, sicer pa se preklop zavrne. |
| `test_dead_peer_fails_within_the_bound` | Vrstnik, ki ne odgovori niti na preizkusno zahtevo niti na `initialize` se ne odzove v določenem času, sled pa ostane nedokazana. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tiha vrnitev na starejšo različico ni dovoljena: odjemalec, ki zahteva 2026-07-28, sproži izjemo `DowngradeRefusedError`, in `require_modern` sproži izjemo `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ne pošlje preizkusne zahteve. Stari vrstnik zažene `tools/call`, SDK nato zavrne odgovor, varovalo sledi pa to zazna. |
| `test_permission_error_on_the_probe_never_falls_back` | Napaka dovoljenj -32010 pri preizkusni zahtevi nikoli ne sproži `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Zavrnjen klic je v obdobju sodobne različice neuspeh, ne razlog za vrnitev na starejšo različico. Z žetonom isti klic uspe. |
| `test_http_401_and_403_never_trigger_downgrade` | Odgovora HTTP 401 in 403 na preizkusno zahtevo sprožita izjemo `PermissionDeniedError` tudi, kadar je uporaba starejše različice dovoljena. |
| `test_http_empty_400_falls_back_only_when_allowed` | Prazen odgovor HTTP 400 je dokaz za starejšo različico, zato se nanjo preklopi samo, kadar je to dovoljeno. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Pojasnjuje, zakaj je pravilnik laboratorija strožji: SDK 2.3.0 `mode="auto"` preklopi na starejšo različico že ob samostojnem odgovoru 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` preverja skladnost z oglaševano različico `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativni primer. Vsebina, ki ne ustreza shemi, je zavrnjena v obeh obdobjih. |
| `test_unsupported_feature_is_reported_not_failed` | Manjkajoča zmožnost ali orodje se sporoči kot `unsupported` in ne pošlje se ničesar. |
| `test_committed_traces_prove_old_and_new` | Shranjene sledi dokazujejo različico 2025-11-25 (pred), 2026-07-28 (po)in nameren preklop na rezervno možnost. |
| `test_fresh_captures_match_the_committed_traces` | Svež zajem se ujema s shranjeno sledjo, zato CI zazna tudi tiho spremembo prometa. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` za `float` parameter sproži izjemo `InvalidSignature` ob registraciji orodja. |
| `test_observer_refuses_legacy_without_sending_initialize` | Neuspešno sodobno opazovanje ne začne poti rokovanja s starejšo različico potihem. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Ločena izrecna odobritev starejše različice zabeleži dogovorjeno različico in izpiše stran kataloga, ne da bi izvedla orodje. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | Odgovora HTTP 401 in 403 ostaneta napaki, ne uspešni opazovanji združljivosti. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Če izpustite `--live` postopek se konča z napako, še preden vzpostavi omrežno povezavo ali ustvari izhodno datoteko. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Zajemi Learn z določenim datumom ne prestanejo julijskega preverjanja dokazov o prometu. |

Mapo preverite glede napak pri prevajanju z ukazom `python -m compileall -q .`.

Nazaj na [pregled lekcije](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->