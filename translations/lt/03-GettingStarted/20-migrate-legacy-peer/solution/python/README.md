# Perkelkite lapkričio versijos lygiavertį mazgą į Python

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Išbandykite užfiksuotus senus ir naujus MCP lygiaverčius mazgus, grįžkite prie 2025-11-25 tik jei leidžiate
tai ir pagal perduodamus duomenis įrodykite, kuri versija veikė. Pirmiausia perskaitykite
[pamokos apžvalgą](../../README.md) pamokos apžvalgą.

## Būtinosios sąlygos ir paruošimas

Naudokite Python 3.13.17. Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

„macOS“/„Linux“ aplinkoje suaktyvinkite naudodami `source .venv/bin/activate` vietoj to. Vienintelė
fiksuota versija yra MCP SDK 2.3.0. Testuose taip pat naudojamas `jsonschema`, kurį SDK jau
naudoja kaip priklausomybę. Norėdami vykdyti testus su pytest, įdiekite ir `"pytest>=9.2.0,<10"` jį.

## Kas yra šiame aplanke

| Failas | Paskirtis |
| --- | --- |
| `modern_peer.py` | Perkeltas serveris. `MCPServer` iš SDK 2.3.0 aptarnauja 2026-07-28 ir vis dar priima `initialize` rankos paspaudimą. |
| `legacy_peer.py` | Užfiksuotas 2025-11-25 serveris. `--discover-error` nustato, kaip atsako `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, arba `silent`. |
| `broken_peer.py` | Lygiavertis mazgas, kuris niekada neatsako (`--mode silent`) arba pateikia ne JSON duomenis (`--mode garbage`). |
| `auth_error_peer.py` | Griežtas 2026-07-28 lygiavertis mazgas, kuris atsisako vykdyti iškvietimus su -32010, nebent `WEATHER_TOKEN=let-me-in` nustatyta. `--guard-discover` taip pat atmeta zondavimo užklausą. |
| `http_peer.py` | Vietinis „Streamable HTTP“ lygiavertis mazgas, atsakantis į zondavimo užklausą su 401, 403 arba tuščiu 400. Tik testams. |
| `frozen_wire.py` | Standartinės bibliotekos JSON-RPC pagalbinės priemonės užfiksuotiems lygiaverčiams mazgams. Jos neimportuoja SDK, todėl atnaujinus SDK jų perduodami duomenys nepasikeis. |
| `probe_client.py` | Klientas: įrašantis transportas, atsarginio veikimo politika ir `prove_revision`. |
| `observe_learn.py` | Pasirinktinis, aiškiai įjungiamas `--live` viešojo „Learn“ galinio punkto stebėjimas: aptikimas arba atskirai pasirinktas senojo katalogo įrašų sąrašas, bet ne įrankio iškvietimas. |
| `traces/*.jsonl` | Išsaugoti prieš pakeitimą, po jo ir atsarginio veikimo metu gauti pėdsakai. |
| `test_migration.py` | 25 testai be tinklo, įskaitant datuotų nuotolinių duomenų interpretavimą. |

## Vykdymas

Išbandykite kiekvieną lygiavertį mazgą. Numatytoji zondavimo užklausos skirtojo laiko riba yra 10 sekundžių, nes ką tik paleistas
`MCPServer` gali būti paleidžiamas kelias sekundes.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Laukiama išvestis eilės tvarka:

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

Antroji ir ketvirtoji komandos baigiamos kodu 1. Pridėkite `--trace my-run.jsonl` prie
bet kurios komandos, kad būtų išsaugotas JSON Lines pėdsakas.

Norėdami perrašyti išsaugotus pėdsakus, vykdykite `python -W error probe_client.py --record-traces`.
Išvestis yra stabili baitų lygmeniu, todėl `git diff traces` lieka tuščias, nebent pasikeičia SDK arba
lygiavertis mazgas pakeičia perduodamus duomenis.

Pasirinktinis [nuotolinis stebėjimas](../../remote-observations/README.md) palygina
užfiksuotus lygiaverčius mazgus su datuotu viešuoju galiniu punktu. Jo tinklo komandoms reikia
`--live`; nė vienas toliau pateiktas testas nesijungia prie šios paslaugos.

## Tikrinimas

```powershell
python -W error -m unittest -v test_migration
```

Arba, jei įdiegtas pytest, `python -m pytest -q`. Tikėkitės
`Ran 25 tests` ir `OK`.
Testų rinkinys vykdomas apie 20–60 sekundžių, daugiausia dėl lygiaverčių mazgų procesų paleidimo. Visi lygiaverčiai mazgai veikia
vietoje, todėl tinklo nereikia. Testuose, kuriuose laukiama tylinčio lygiaverčio mazgo, naudojama perduota
0,5 sekundės skirtojo laiko riba ir niekur nelaukiama tyčia.

| Testas | Ką jis įrodo |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Užklausa `DiscoverResult` pasirenka 2026-07-28, o vienintelė užklausa prieš naudojant įrankį yra `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Atpažintas `-32022` su `data.supported` pakartojamas vieną kartą, pasirenkant abiem pusėms tinkamą versiją, ir niekada nesiunčiamas `initialize`. Testas vykdomas su SDK ir griežtuoju lygiaverčiu mazgu. |
| `test_no_mutual_version_never_falls_back` | (b) Užklausa `-32022` neradus abiem pusėms tinkamos versijos, sukelia `NoMutualVersionError`, o ne atsarginį veikimą. |
| `test_other_modern_errors_never_fall_back` | `-32020` ir `-32021` įrodo, kad lygiavertis mazgas yra naujas, todėl niekada nesukelia atsarginio veikimo. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ir atsakymas, reiškiantis, kad aptikimas nepavyko, visi sukelia atsarginį veikimą, taigi jis nepriklauso nuo vieno klaidos kodo. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Jei per perduotą skirtąjį laiką negaunama atsakymo, leidus įjungiamas atsarginis veikimas, kitu atveju jis atmetamas. |
| `test_dead_peer_fails_within_the_bound` | Lygiavertis mazgas, kuris neatsako nei į zondavimo užklausą, nei į `initialize` užklausą, neviršija nustatytos laiko ribos, o pėdsakas lieka neįrodytas. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Tylus versijos pažeminimas neįvyksta: klientas, kuriam būtina 2026-07-28 versija, sukelia `DowngradeRefusedError`, o `require_modern` sukelia `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` neišsiunčia zondavimo užklausos. Senasis lygiavertis mazgas veikia `tools/call`, tada SDK atmeta atsakymą, o pėdsako tikrinimo priemonė tai pažymi. |
| `test_permission_error_on_the_probe_never_falls_back` | -32010 leidimo klaida, gauta atsakant į zondavimo užklausą, niekada nesukelia `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Atsisakytas iškvietimas naujų versijų aplinkoje laikomas klaida, o ne priežastimi grįžti prie senesnės versijos. Naudojant prieigos raktą tas pats iškvietimas pavyksta. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 ir 403, gauti atsakant į zondavimo užklausą, sukelia `PermissionDeniedError` net jei leidžiama naudoti senesnę versiją. |
| `test_http_empty_400_falls_back_only_when_allowed` | Tuščias HTTP 400 laikomas senos versijos įrodymu, todėl atsarginis veikimas įjungiamas tik tada, kai jis leidžiamas. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Paaiškinama, kodėl laboratorijos politika griežtesnė: SDK 2.3.0 `mode="auto"` grįžta prie senesnės versijos gavusi vien 401 atsakymą. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` tikrina pagal skelbiamą `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Neigiamas atvejis. Schemos neatitinkantis turinys atmetamas abiem atvejais. |
| `test_unsupported_feature_is_reported_not_failed` | Pranešama, kad trūksta galimybės arba įrankio, kaip apie `unsupported` ir nieko nesiunčiama. |
| `test_committed_traces_prove_old_and_new` | Išsaugoti pėdsakai įrodo 2025-11-25 versiją (prieš), 2026-07-28 (po)ir tyčinį grįžimą prie senesnės versijos. |
| `test_fresh_captures_match_the_committed_traces` | Naujas įrašas sutampa su išsaugotu pėdsaku, todėl dėl nepastebėto perduodamų duomenų pakeitimo CI nepavyks. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` su `float` parametru sukelia `InvalidSignature` registruojant įrankį. |
| `test_observer_refuses_legacy_without_sending_initialize` | Nepavykus stebėti naujos versijos, senasis rankos paspaudimas niekada nepradedamas tyliai. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Atskiras senos versijos pasirinkimas išsaugo suderėtą versiją ir pateikia katalogo puslapio sąrašą nevykdydamas įrankių. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ir 403 lieka klaidomis, o ne sėkmingais suderinamumo stebėjimais. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Praleidus `--live` nepavyksta dar prieš užmezgant tinklo ryšį ar sukuriant išvesties failą. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Datuoti „Learn“ įrašai negali atitikti liepos mėnesio perduodamų duomenų įrodymo reikalavimo. |

Norėdami patikrinti, ar aplanką galima kompiliuoti, vykdykite `python -m compileall -q .`.

Grįžti į [pamokos apžvalgą](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->