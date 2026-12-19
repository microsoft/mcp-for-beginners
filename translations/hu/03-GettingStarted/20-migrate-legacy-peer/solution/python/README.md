# Novemberi peer migrálása Pythonban

> Ez a lecke a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vizsgáld meg a befagyasztott régi és új MCP-peereket, és csak akkor térj vissza a 2025-11-25-ös verzióra, ha ezt engedélyezed
és a hálózati forgalomból bizonyítsd, melyik verzió futott. Először olvasd el a
[lecke áttekintőjét](../../README.md) először.

## Előfeltételek és beállítás

Használd a Python 3.13.17-et. Ebben a könyvtárban:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-en/Linuxon ezzel aktiváld `source .venv/bin/activate` helyette. Az egyetlen
rögzített verzió az MCP SDK 2.3.0. A tesztek ezt is használják `jsonschema`, amelytől az SDK már
függ. A pytesttel való futtatáshoz ezt is telepítsd `"pytest>=9.2.0,<10"` is.

## Mi található ebben a mappában

| Fájl | Szerep |
| --- | --- |
| `modern_peer.py` | A migrált szerver. `MCPServer` A 2.3.0-s SDK 2026-07-28-as verziót szolgál ki, és továbbra is elfogad egy `initialize` kézfogást. |
| `legacy_peer.py` | Egy befagyasztott 2025-11-25-ös szerver. `--discover-error` meghatározza, hogyan válaszol `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, vagy `silent`. |
| `broken_peer.py` | Egy peer, amely soha nem válaszol (`--mode silent`) vagy nem JSON-adatot ír ki (`--mode garbage`). |
| `auth_error_peer.py` | Egy szigorú, 2026-07-28-as peer, amely -32010 hibával elutasítja a hívásokat, kivéve ha `WEATHER_TOKEN=let-me-in` be van állítva. `--guard-discover` a próbát is elutasítja. |
| `http_peer.py` | Egy helyi Streamable HTTP peer, amely 401-es, 403-as vagy üres 400-as válasszal felel a próbára. Csak tesztekhez. |
| `frozen_wire.py` | Szabványkönyvtári JSON-RPC-segédprogramok a befagyasztott peerekhez. Nem importálják az SDK-t, így egy frissítés nem változtathatja meg a bájtjaikat. |
| `probe_client.py` | A kliens: egy rögzítő transport, a visszalépési szabályzat és a `prove_revision`. |
| `observe_learn.py` | Opcionális, kifejezett `--live` a nyilvános Learn-végpont megfigyelése: felderítés vagy egy külön kiválasztott régi katalóguslista, soha nem eszközhívás. |
| `traces/*.jsonl` | A korábbi, utáni és visszalépési nyomkövetések rögzítve. |
| `test_migration.py` | 25 offline teszt, beleértve a dátumozott távoli bizonyítékok értelmezését. |

## Futtatás

Próbáld ki mindegyik peert. Az alapértelmezett próbálkozási időkorlát 10 másodperc, mert egy hideg
`MCPServer` elindulása néhány másodpercig tarthat.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

A várt kimenet sorrendben:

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

A második és a negyedik parancs 1-es kilépési kóddal áll le. Add hozzá `--trace my-run.jsonl` a
bármelyik parancshoz, hogy megőrizd annak JSON Lines-nyomkövetését.

A rögzített nyomkövetések újraírásához futtasd `python -W error probe_client.py --record-traces`.
A kimenet bájtról bájtra stabil, ezért a `git diff traces` üres marad, hacsak az SDK vagy valamelyik
peer nem változtat azon, hogy mi kerül a hálózatra.

Az opcionális [távoli megfigyelés](../../remote-observations/README.md) összeveti
a befagyasztott peereket egy dátumozott nyilvános végponttal. A hálózati parancsaihoz szükséges
`--live`; az alábbi tesztek egyike sem lép kapcsolatba ezzel a szolgáltatással.

## Ellenőrzés

```powershell
python -W error -m unittest -v test_migration
```

Vagy telepített pytesttel futtasd, `python -m pytest -q`. A várt eredmény
`Ran 25 tests` és `OK`. A
tesztcsomag körülbelül 20–60 másodpercig fut, főként a peer-folyamatok elindítása miatt. Minden peer
helyben fut, így nincs szükség hálózatra. A néma peerre váró tesztek
0,5 másodperces időkorlátot használnak, amelyet a teszt ad át, és nincs várakozási szünet.

| Teszt | Mit bizonyít |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Egy `DiscoverResult` a 2026-07-28-as verziót választja, és az eszköz használata előtt egyetlen kérésként csak ezt küldi: `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Egy felismert `-32022` -t tartalmazó `data.supported` egyszer újrapróbálkozik egy kölcsönösen támogatott verzióval, és soha nem küld `initialize`. Az SDK-peeren és a szigorú peeren fut. |
| `test_no_mutual_version_never_falls_back` | (b) Egy `-32022` kölcsönösen támogatott verzió hiányában kivételt dob `NoMutualVersionError`, nem pedig visszalép. |
| `test_other_modern_errors_never_fall_back` | `-32020` és `-32021` bizonyítják, hogy a peer modern, ezért soha nem váltanak vissza. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) A -32601, -32602, -32000 hibakód, valamint a nem felderítési eredmény is visszalépést vált ki, tehát a visszalépés nem egyetlen hibakódhoz kötődik. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Ha a beillesztett időkorláton belül nem érkezik válasz, a kliens engedélyezett visszalépés esetén visszalép, egyébként elutasítja azt. |
| `test_dead_peer_fails_within_the_bound` | Egy peer, amely sem a próbára, sem a `initialize` kérésre nem válaszol, az időkorláton belül hibát jelez, a nyomkövetés pedig bizonyítatlan marad. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | A csendes visszaminősítés hibát okoz: a 2026-07-28-as verziót megkövetelő kliens kivételt dob `DowngradeRefusedError`, és `require_modern` is kivételt dob `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` nem küld próbát. A régi peer lefuttatja a `tools/call`kérést, az SDK ezután elutasítja a választ, a nyomkövetés ellenőrzése pedig ezt jelzi. |
| `test_permission_error_on_the_probe_never_falls_back` | A próbára érkező -32010-es jogosultsági hiba soha nem vált ki `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | A modern korszakban az elutasított hívás hiba, nem pedig a visszalépés oka. A tokennel ugyanez a hívás sikeres. |
| `test_http_401_and_403_never_trigger_downgrade` | A próbára érkező HTTP 401-es és 403-as válasz kiváltja a `PermissionDeniedError` hibát, még akkor is, ha a régi verzió engedélyezett. |
| `test_http_empty_400_falls_back_only_when_allowed` | Az üres HTTP 400-as válasz a régi verzióra utaló bizonyíték, ezért csak akkor vált vissza, ha ez engedélyezett. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Bemutatja, miért szigorúbb a labor szabályzata: az SDK 2.3.0 `mode="auto"` egy önmagában álló 401-es válasznál visszaminősít. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` a meghirdetett `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatív eset. A sémát sértő tartalmat mindkét korszakban elutasítja. |
| `test_unsupported_feature_is_reported_not_failed` | A hiányzó képességet vagy eszközt `unsupported` hibaként jelenti, és semmit sem küld. |
| `test_committed_traces_prove_old_and_new` | A rögzített nyomkövetések bizonyítják, hogy a 2025-11-25-ös verzió futott (előtte), 2026-07-28 (utána), továbbá egy szándékos visszalépést is. |
| `test_fresh_captures_match_the_committed_traces` | Az új rögzítés megegyezik a rögzített nyomkövetéssel, így a hálózati forgalom észrevétlen változása megbuktatja a CI-t. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` egy `float` paraméteren kivételt dob `InvalidSignature` az eszköz regisztrálásakor. |
| `test_observer_refuses_legacy_without_sending_initialize` | A sikertelen modern megfigyelés soha nem indít el észrevétlenül egy régi kézfogást. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Egy külön, régi verzióra vonatkozó engedélyezés rögzíti a kialkudott verziót, és eszközvégrehajtás nélkül listáz egy katalógusoldalt. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | A HTTP 401-es és 403-as válaszok továbbra is hibának számítanak, nem sikeres kompatibilitási megfigyelésnek. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | A(z) `--live` elhagyása még bármilyen hálózati kapcsolat létrejötte vagy kimeneti fájl készítése előtt hibát okoz. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | A dátumozott Learn-rögzítések nem teljesítik a júliusi hálózati bizonyítékokra vonatkozó feltételt. |

A mappa fordítási ellenőrzéséhez futtasd `python -m compileall -q .`.

Térj vissza a [lecke áttekintőjéhez](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->