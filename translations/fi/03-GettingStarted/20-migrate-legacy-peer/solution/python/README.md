# Siirrä marraskuun vertaispalvelin Pythonissa

> Tämä oppitunti käsittelee [MCP-määritystä 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Testaa jäädytettyjä vanhoja ja uusia MCP-vertaisohjelmia ja käytä varaversiota 2025-11-25 vain, jos sallit
sen, ja todista verkkoliikenteestä, mitä versiota käytettiin. Lue ensin
[oppitunnin yleiskatsaus](../../README.md) .

## Edellytykset ja käyttöönotto

Käytä Python 3.13.17:ää. Tässä hakemistossa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS:ssä/Linuxissa aktivoi ympäristö komennolla `source .venv/bin/activate` sen sijaan. Ainoa
kiinnitetty riippuvuus on MCP SDK 2.3.0. Testeissä käytetään myös `jsonschema`, joka sisältyy jo SDK:n riippuvuuksiin
. Jos haluat suorittaa testit pytestillä, asenna myös `"pytest>=9.2.0,<10"` .

## Tämän hakemiston sisältö

| Tiedosto | Rooli |
| --- | --- |
| `modern_peer.py` | Siirretty palvelin. `MCPServer` SDK 2.3.0:n palvelin tarjoaa version 2026-07-28 ja hyväksyy edelleen `initialize` kättelyn. |
| `legacy_peer.py` | Jäädytetty 2025-11-25-palvelin. `--discover-error` määrittää, miten se vastaa `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, tai `silent`. |
| `broken_peer.py` | Vertaisohjelma, joka ei koskaan vastaa (`--mode silent`) tai kirjoita virheellistä JSON-dataa (`--mode garbage`). |
| `auth_error_peer.py` | Tiukka 2026-07-28-vertaisohjelma, joka hylkää kutsut virheellä -32010, ellei `WEATHER_TOKEN=let-me-in` ole asetettu. `--guard-discover` hylkää myös kokeilun. |
| `http_peer.py` | Paikallinen Streamable HTTP -vertaisohjelma, joka vastaa kokeiluun tilakoodilla 401, 403 tai tyhjällä 400-vastauksella. Vain testeihin. |
| `frozen_wire.py` | Vakiokirjastoon perustuvat JSON-RPC-apufunktiot jäädytetyille vertaisohjelmille. Ne eivät tuo SDK:ta, joten päivitys ei voi muuttaa niiden lähettämiä tavuja. |
| `probe_client.py` | Asiakas: tallentava siirtokerros, varaversiokäytäntö ja `prove_revision`. |
| `observe_learn.py` | Valinnainen, eksplisiittinen `--live` julkisen Learn-päätepisteen tarkkailu: etsintä tai erikseen valitun vanhan luettelon listaus, ei koskaan työkalukutsu. |
| `traces/*.jsonl` | Tallennetut ennen-, jälkeen- ja varaversiojäljet. |
| `test_migration.py` | 25 verkkoyhteydetöntä testiä, mukaan lukien päivätyn etänäytön tulkinta. |

## Suorita

Kokeile kutakin vertaisohjelmaa. Kokeilun aikakatkaisun oletusarvo on 10 sekuntia, koska käynnistymiseen voi mennä muutama sekunti, kun
`MCPServer` käynnistyy kylmästä.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Odotettu tuloste järjestyksessä:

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

Toinen ja neljäs komento päättyvät koodiin 1. Lisää `--trace my-run.jsonl` komentoon
niin saat sen tulostamaan JSON Lines -jäljensä.

Jos haluat kirjoittaa tallennetut jäljet uudelleen, suorita `python -W error probe_client.py --record-traces`.
Tuloste on tavutasolla vakaa, joten `git diff traces` pysyy tyhjänä, ellei SDK tai jokin
vertaisohjelma muuta verkkoliikennettä.

Valinnainen [etätarkkailu](../../remote-observations/README.md) vertaa
jäädytettyjä vertaisohjelmia päivättyyn julkiseen päätepisteeseen. Sen verkkokomennot edellyttävät
`--live`; mikään alla olevista testeistä ei ota yhteyttä kyseiseen palveluun.

## Varmista

```powershell
python -W error -m unittest -v test_migration
```

Tai, jos pytest on asennettu, `python -m pytest -q`. Odotettavissa on
`Ran 25 tests` ja `OK`.
Testikokonaisuuden suorittaminen kestää noin 20–60 sekuntia, pääasiassa vertaisprosessien käynnistymisen vuoksi. Kaikki vertaisohjelmat
suoritetaan paikallisesti, joten verkkoyhteyttä ei tarvita. Hiljaista vertaisohjelmaa odottavissa testeissä käytetään
0,5 sekunnin aikakatkaisua, jonka testi välittää, eikä mitään jäädä odottamaan.

| Testi | Mitä se todistaa |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Valitsee `DiscoverResult` version 2026-07-28, ja ainoa pyyntö ennen työkalun käyttöä on `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Tunnistettu `-32022` ja `data.supported` yrittää kerran uudelleen yhteisellä versiolla eikä koskaan lähetä `initialize`. Testi suoritetaan SDK-vertaisohjelmaa ja tiukkaa vertaisohjelmaa vasten. |
| `test_no_mutual_version_never_falls_back` | (b) Ei `-32022` yhteistä versiota: nostaa poikkeuksen `NoMutualVersionError`, ei käytä varaversiota. |
| `test_other_modern_errors_never_fall_back` | `-32020` ja `-32021` todistavat vertaisohjelman olevan nykyaikainen, joten ne eivät koskaan käynnistä varaversiota. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 ja tulos, joka ei ole etsintätulos, johtavat kaikki varaversioon, joten varaversio ei määräydy yhden virhekoodin perusteella. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Jos vastausta ei saada annetun aikakatkaisun kuluessa, käytetään varaversiota sen ollessa sallittu; muussa tapauksessa se hylätään. |
| `test_dead_peer_fails_within_the_bound` | Vertaisohjelma, joka ei vastaa kokeiluun eikä `initialize` epäonnistuu aikarajan puitteissa, ja jälki jää todentamatta. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Hiljainen versioon alentaminen epäonnistuu: asiakas, joka edellyttää versiota 2026-07-28, nostaa poikkeuksen `DowngradeRefusedError`, ja `require_modern` nostaa poikkeuksen `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` eikä lähetä kokeilupyyntöä. Vanha vertaisohjelma suoritetaan `tools/call`, minkä jälkeen SDK hylkää vastauksen ja jäljen tarkistin havaitsee ongelman. |
| `test_permission_error_on_the_probe_never_falls_back` | Kokeilun aikainen -32010-käyttöoikeusvirhe ei koskaan käynnistä `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Kielletty kutsu on virhe nykyaikaisessa versiossa, ei syy siirtyä vanhempaan versioon. Tunnisteen kanssa sama kutsu onnistuu. |
| `test_http_401_and_403_never_trigger_downgrade` | Kokeilun aikaiset HTTP 401- ja 403-vastaukset nostavat poikkeuksen `PermissionDeniedError` silloinkin, kun vanha versio on sallittu. |
| `test_http_empty_400_falls_back_only_when_allowed` | Tyhjä HTTP 400 -vastaus on merkki vanhasta versiosta, joten varaversiota käytetään vain, jos se on sallittu. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Dokumentoi, miksi laboratorion käytäntö on tiukempi: SDK 2.3.0 `mode="auto"` siirtyy vanhempaan versioon pelkän 401-vastauksen perusteella. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` varmistaa ilmoitettua `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Virhetilanne. Skeemaa rikkova sisältö hylätään molemmilla aikakausilla. |
| `test_unsupported_feature_is_reported_not_failed` | Puuttuvasta ominaisuudesta tai työkalusta ilmoitetaan muodossa `unsupported` eikä mitään lähetetä. |
| `test_committed_traces_prove_old_and_new` | Tallennetut jäljet todistavat version 2025-11-25 (ennen), 2026-07-28 (jälkeen)sekä tarkoituksellisen siirtymisen varaversioon. |
| `test_fresh_captures_match_the_committed_traces` | Tuore tallenne vastaa tallennettua jälkeä, joten huomaamaton muutos verkkoliikenteessä rikkoo CI:n. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` rekisteröidyn `float` parametrin kohdalla nostaa poikkeuksen `InvalidSignature` työkalua rekisteröitäessä. |
| `test_observer_refuses_legacy_without_sending_initialize` | Epäonnistunut nykyaikaisen version tarkkailu ei koskaan käynnistä huomaamatta vanhan version kättelyä. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Erillinen vanhan version käyttöönotto tallentaa neuvotellun version ja listaa luettelosivun suorittamatta työkaluja. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401- ja 403-vastaukset ovat edelleen virheitä, eivät onnistuneita yhteensopivuushavaintoja. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Jos `--live` jätetään pois, suoritus epäonnistuu ennen verkkoyhteyden muodostamista tai tulostiedoston luomista. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | Päivätyt Learn-tallenteet eivät läpäise heinäkuun verkkoliikennetodisteiden tarkistusta. |

Voit tarkistaa hakemiston käännöskelpoisuuden suorittamalla `python -m compileall -q .`.

Palaa [oppitunnin yleiskatsaukseen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->