# Migracija peer-a iz studenoga u Pythonu

> Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ispitajte zamrznute stare i nove MCP peerove, vratite se na 2025-11-25 samo ako to dopustite
i na temelju komunikacije dokažite koja je revizija korištena. Najprije pročitajte
[pregled lekcije](../../README.md) .

## Preduvjeti i postavljanje

Upotrijebite Python 3.13.17. U ovom direktoriju:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Na macOS-u/Linuxu aktivirajte okruženje pomoću `source .venv/bin/activate` umjesto toga. Jedina
fiksirana je verzija MCP SDK-a 2.3.0. Testovi također koriste `jsonschema`, o kojem SDK već ovisi.
Da biste ih pokrenuli pomoću pytesta, instalirajte `"pytest>=9.2.0,<10"` i njega.

## Sadržaj ove mape

| Datoteka | Uloga |
| --- | --- |
| `modern_peer.py` | Migrirani poslužitelj. `MCPServer` iz SDK-a 2.3.0 poslužuje verziju 2026-07-28 i još uvijek prihvaća rukovanje `initialize` . |
| `legacy_peer.py` | Zamrznuti poslužitelj za 2025-11-25. `--discover-error` odabire način odgovaranja `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, odnosno `silent`. |
| `broken_peer.py` | Peer koji nikad ne odgovara (`--mode silent`) niti zapisuje ne-JSON sadržaj (`--mode garbage`). |
| `auth_error_peer.py` | Strogi peer za 2026-07-28 koji odbija pozive s kodom -32010 osim ako nije postavljen `WEATHER_TOKEN=let-me-in` je postavljen. `--guard-discover` također odbija ispitivanje. |
| `http_peer.py` | Lokalni peer koji upotrebljava Streamable HTTP i odgovara na ispitivanje statusom 401, 403 ili praznim odgovorom 400. Samo za testove. |
| `frozen_wire.py` | Pomoćne funkcije za JSON-RPC iz standardne biblioteke namijenjene zamrznutim peerovima. Ne uvoze SDK, pa nadogradnja ne može promijeniti njihove bajtove. |
| `probe_client.py` | Klijent: transport koji bilježi komunikaciju, pravila za povratak na stariju verziju i `prove_revision`. |
| `observe_learn.py` | Neobavezno, izričito `--live` opažanje javne krajnje točke Learn: otkrivanje ili zasebno odabran popis zastarjelog kataloga, nikad poziv alata. |
| `traces/*.jsonl` | Spremljeni zapisi prije, poslije i nakon povratka na stariju verziju. |
| `test_migration.py` | 25 izvanmrežnih testova, uključujući tumačenje datiranih dokaza s udaljenog sustava. |

## Pokretanje

Isprobajte svaki peer. Zadano vremensko ograničenje ispitivanja iznosi 10 sekundi jer hladno pokretanje
`MCPServer` može potrajati nekoliko sekundi.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Očekivani izlaz, redom:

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

Druga i četvrta naredba završavaju s kodom 1. Dodajte `--trace my-run.jsonl` u
bilo koju naredbu da biste zadržali njezin JSON Lines zapis.

Da biste ponovno generirali spremljene zapise, pokrenite `python -W error probe_client.py --record-traces`.
Izlaz je stabilan na razini bajtova, pa `git diff traces` ostaje prazan osim ako SDK ili neki
peer ne promijeni ono što se prenosi.

Neobavezno [opažanje udaljenog sustava](../../remote-observations/README.md) uspoređuje
zamrznute peerove s datiranom javnom krajnjom točkom. Za mrežne naredbe potreban je
`--live`; nijedan od testova u nastavku ne kontaktira tu uslugu.

## Provjera

```powershell
python -W error -m unittest -v test_migration
```

Ili, ako je pytest instaliran, `python -m pytest -q`. Očekujte
`Ran 25 tests` i `OK`. Paket testova
traje oko 20–60 sekundi, uglavnom zbog pokretanja procesa peerova. Svaki peer
radi lokalno, pa mu nije potrebna mreža. Testovi koji čekaju neaktivni peer koriste
vremensko ograničenje od 0,5 sekundi koje test prosljeđuje, bez ikakvog čekanja.

| Test | Što dokazuje |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Odabire se `DiscoverResult` verzija 2026-07-28, a jedini zahtjev prije upotrebe alata jest `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Prepoznata `-32022` s `data.supported` ponavlja se jednom s uzajamno podržanom verzijom i nikad se ne šalje `initialize`. Test se izvodi s peerom SDK-a i strogim peerom. |
| `test_no_mutual_version_never_falls_back` | (b) Ako nema uzajamno podržane verzije, `-32022` izaziva iznimku `NoMutualVersionError`, a ne povratak na stariju verziju. |
| `test_other_modern_errors_never_fall_back` | `-32020` i `-32021` dokazuju da je peer moderan, pa nikad ne pokreću povratak na stariju verziju. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 i rezultat koji ne potvrđuje mogućnost otkrivanja svi uzrokuju povratak na stariju verziju, pa taj postupak ne ovisi o jednom kodu pogreške. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Ako odgovor ne stigne unutar zadanog vremenskog ograničenja, dolazi do povratka na stariju verziju kad je to dopušteno, a inače se zahtjev odbija. |
| `test_dead_peer_fails_within_the_bound` | Peer koji ne odgovara ni na ispitivanje ni na `initialize` ne uspijeva unutar zadanog roka, a zapis ostaje nepotvrđen. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tiho vraćanje na stariju verziju ne prolazi: klijent koji zahtijeva 2026-07-28 izaziva iznimku `DowngradeRefusedError`, a `require_modern` izaziva iznimku `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ne šalje ispitivanje. Stari peer se pokreće `tools/call`, SDK zatim odbacuje odgovor, a provjera zapisa to označava. |
| `test_permission_error_on_the_probe_never_falls_back` | Pogreška dopuštenja -32010 pri ispitivanju nikad ne pokreće `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Odbijeni poziv u modernom razdoblju znači neuspjeh, a ne razlog za povratak na stariju verziju. Uz token isti poziv uspijeva. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 i 403 pri ispitivanju izazivaju `PermissionDeniedError` čak i kada je dopuštena starija verzija. |
| `test_http_empty_400_falls_back_only_when_allowed` | Prazan odgovor HTTP 400 dokaz je podrške za stariju verziju, pa se na nju vraća samo ako je to dopušteno. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Objašnjava zašto su pravila ovog laboratorija stroža: SDK 2.3.0 `mode="auto"` vraća se na stariju verziju nakon samog statusa 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` provjerava valjanost prema oglašenom `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negativni slučaj. Sadržaj koji krši shemu odbacuje se u oba razdoblja. |
| `test_unsupported_feature_is_reported_not_failed` | Nedostajuća mogućnost ili alat prijavljuje se kao `unsupported` i ne šalje ništa. |
| `test_committed_traces_prove_old_and_new` | Spremljeni zapisi dokazuju verziju 2025-11-25 (prije), 2026-07-28 (poslije), kao i namjerni povratak na stariju verziju. |
| `test_fresh_captures_match_the_committed_traces` | Novo snimanje podudara se sa spremljenim zapisom, pa će CI otkriti i neprimjetnu promjenu komunikacije. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` na parametru `float` izaziva iznimku `InvalidSignature` prilikom registracije alata. |
| `test_observer_refuses_legacy_without_sending_initialize` | Neuspjelo opažanje moderne verzije ne pokreće tiho rukovanje za stariju verziju. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Zasebna izričita mogućnost za stariju verziju bilježi dogovorenu reviziju i prikazuje stranicu kataloga bez izvršavanja alata. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 i 403 ostaju pogreške, a ne uspješna opažanja kompatibilnosti. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Izostavljanje `--live` uzrokuje neuspjeh prije uspostave mrežne veze ili stvaranja izlazne datoteke. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Datirana snimanja Learn-a ne mogu proći provjeru dokaza o komunikaciji za srpanj. |

Da biste provjerili može li se mapa prevesti, pokrenite `python -m compileall -q .`.

Vratite se na [pregled lekcije](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->