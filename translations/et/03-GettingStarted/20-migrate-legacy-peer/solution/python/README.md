# Migreeri novembrikuu partner Pythonis

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sondi külmutatud vanu ja uusi MCP-partnereid ning kasuta 2025-11-25 versiooni varuvariandina ainult siis, kui lubad
seda, ja tõesta võrguliiklusest, milline versioon käivitati. Loe kõigepealt
[õppetunni ülevaade](../../README.md) läbi.

## Eeldused ja seadistus

Kasuta Python 3.13.17. Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-is/Linuxis aktiveeri käsuga `source .venv/bin/activate` selle asemel. Ainus
lukustatud sõltuvus on MCP SDK 2.3.0. Testides kasutatakse ka `jsonschema`, mis on SDK-l juba
sõltuvusena olemas. Nende käivitamiseks pytestiga installi ka `"pytest>=9.2.0,<10"` .

## Selle kataloogi sisu

| Fail | Roll |
| --- | --- |
| `modern_peer.py` | Migreeritud server. `MCPServer` SDK 2.3.0-st pakub versiooni 2026-07-28 ja aktsepteerib endiselt `initialize` käepigistust. |
| `legacy_peer.py` | Külmutatud server versioonile 2025-11-25. `--discover-error` valib, kuidas vastata `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`või `silent`. |
| `broken_peer.py` | Partner, mis ei vasta (`--mode silent`) ega kirjuta mitte-JSON-vormingus andmeid (`--mode garbage`). |
| `auth_error_peer.py` | Range 2026-07-28 partner, mis keeldub päringutest veaga -32010, kui `WEATHER_TOKEN=let-me-in` pole määratud. `--guard-discover` keeldub ka sondist. |
| `http_peer.py` | Kohalik Streamable HTTP partner, mis vastab sondile olekuga 401, 403 või tühja vastusega 400. Ainult testide jaoks. |
| `frozen_wire.py` | Standardteegi JSON-RPC abifunktsioonid külmutatud partnerite jaoks. Need ei impordi SDK-d, nii et uuendus ei saa nende saadetavaid baite muuta. |
| `probe_client.py` | Klient: päringuid salvestav transport, varuvariandi kasutamise reegel ja `prove_revision`. |
| `observe_learn.py` | Valikuline, selgesõnaline `--live` avaliku Learni lõpp-punkti vaatlus: avastamine või eraldi valitud pärandkataloogi loend, mitte kunagi tööriistakutse. |
| `traces/*.jsonl` | Enne, pärast ja varuvariandi kasutamisel salvestatud jäljed. |
| `test_migration.py` | 25 võrguta testi, sealhulgas dateeritud kaugvaatluse tõlgendamine. |

## Käivitamine

Proovi iga partnerit. Sondi vaikimisi ajalõpp on 10 sekundit, sest külma
`MCPServer` käivitamine võib võtta mõne sekundi.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Oodatav väljund järjekorras:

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

Teine ja neljas käsk lõpevad koodiga 1. Lisa `--trace my-run.jsonl` käsule
kui tahad, et selle JSON Linesi jälg säiliks.

Salvestatud jälgede uuesti loomiseks käivita `python -W error probe_client.py --record-traces`.
Väljund on bait-baidilt sama, seega `git diff traces` jääb tühjaks, välja arvatud juhul, kui SDK või mõni
partner muudab võrguliiklust.

Valikuline [kaugvaatlus](../../remote-observations/README.md) võrdleb
külmutatud partnereid dateeritud avaliku lõpp-punktiga. Selle võrgukäsud vajavad
`--live`; ükski alltoodud testidest selle teenusega ühendust ei võta.

## Kontrollimine

```powershell
python -W error -m unittest -v test_migration
```

Või kui pytest on installitud, `python -m pytest -q`. Eelda
`Ran 25 tests` ja `OK`. Testikomplekt
kestab umbes 20–60 sekundit, peamiselt partneriprotsesside käivitamise tõttu. Iga partner
töötab kohalikult, seega pole võrku vaja. Vaikse partneri järele ootavad testid kasutavad
0,5-sekundilist ajalõppu, mille test kaasa annab; ootamiseks ei kasutata sleep-käsku.

| Test | Mida see tõestab |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Valib `DiscoverResult` versiooni 2026-07-28 ning ainus päring enne tööriista kasutamist on `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Tuvastatud `-32022` versiooniga `data.supported` proovib ühe korra uuesti vastastikku toetatud versiooniga ega saada kunagi `initialize`. Seda testitakse nii SDK partneri kui ka range partneriga. |
| `test_no_mutual_version_never_falls_back` | (b) Kui `-32022` versioonidega pole ühist versiooni, tekitab vea `NoMutualVersionError`, mitte ei kasuta varuvarianti. |
| `test_other_modern_errors_never_fall_back` | `-32020` ja `-32021` tõestavad, et partner on kaasaegne, seega ei käivita need kunagi varuvarianti. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ja tulemus, mis ei ole avastamistulemus, käivitavad kõik varuvariandi, seega ei sõltu selle kasutamine ühest veakoodist. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Kui määratud ajalõpu jooksul vastust ei tule, kasutatakse varuvarianti, kui see on lubatud; vastasel juhul keeldutakse. |
| `test_dead_peer_fails_within_the_bound` | Partner, mis ei vasta sondile ega `initialize` ebaõnnestub tähtaja jooksul ning jälg jääb tõendamata. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Vaikne versioonilangetus ebaõnnestub: klient, mis nõuab versiooni 2026-07-28, tekitab vea `DowngradeRefusedError`, ja `require_modern` tekitab vea `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` ei saada sondi. Vana partner käivitab `tools/call`, SDK lükkab vastuse seejärel tagasi ja jälje kontrollija märgib selle veaks. |
| `test_permission_error_on_the_probe_never_falls_back` | Sondile antud -32010 õiguste viga ei käivita kunagi `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Keeldutud päring on tänapäevases versioonis tõrge, mitte põhjus vanemale versioonile üle minna. Tokeniga õnnestub sama päring. |
| `test_http_401_and_403_never_trigger_downgrade` | Sondi HTTP 401 ja 403 tekitavad vea `PermissionDeniedError` isegi siis, kui pärandversioon on lubatud. |
| `test_http_empty_400_falls_back_only_when_allowed` | Tühi HTTP 400 on tõend pärandversiooni kohta, seega kasutatakse varuvarianti ainult siis, kui see on lubatud. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Selgitab, miks labori reegel on rangem: SDK 2.3.0 `mode="auto"` läheb palja 401 vastuse peale üle vanemale versioonile. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` valideerib reklaamitud `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatiivne juhtum. Skeemi rikkuv sisu lükatakse tagasi mõlemal ajastul. |
| `test_unsupported_feature_is_reported_not_failed` | Puuduvast võimekusest või tööriistast antakse teada kui `unsupported` ning midagi ei saadeta. |
| `test_committed_traces_prove_old_and_new` | Salvestatud jäljed tõestavad, et versioon 2025-11-25 käivitati (enne), 2026-07-28 (pärast)ning kasutati tahtlikult varuvarianti. |
| `test_fresh_captures_match_the_committed_traces` | Uus salvestus kattub salvestatud jäljega, nii et märkamatu muudatus võrguliikluses paneb CI läbi kukkuma. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` tüüpi `float` parameeter tekitab vea `InvalidSignature` tööriista registreerimisel. |
| `test_observer_refuses_legacy_without_sending_initialize` | Ebaõnnestunud kaasaegne vaatlus ei alusta kunagi vaikselt pärandversiooni käepigistust. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Eraldi pärandversiooni lubamine salvestab läbiräägitud versiooni ja loetleb kataloogilehe ilma tööriista käivitamata. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 ja 403 jäävad vigadeks, mitte edukateks ühilduvusvaatlusteks. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Jättes välja `--live` ebaõnnestub enne võrguühenduse loomist või väljundfaili kirjutamist. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Dateeritud Learni salvestused ei läbi juulikuu võrguliikluse tõendamise kontrolli. |

Kataloogi kompileerimise kontrollimiseks käivita `python -m compileall -q .`.

Tagasi [õppetunni ülevaate juurde](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->