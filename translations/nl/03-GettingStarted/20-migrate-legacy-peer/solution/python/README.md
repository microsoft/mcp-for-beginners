# Migreer een peer van november in Python

> Deze les richt zich op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Test bevroren oude en nieuwe MCP-peers, val alleen terug op 2025-11-25 als je dat toestaat
en bewijs aan de hand van de wiregegevens welke revisie is gebruikt. Lees eerst het
[overzicht van de les](../../README.md) .

## Vereisten en installatie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS/Linux activeer je met `source .venv/bin/activate` in plaats daarvan. De enige
vastgepinde afhankelijkheid is MCP SDK 2.3.0. De tests gebruiken ook `jsonschema`, waar de SDK al van
afhankelijk is. Installeer ook `"pytest>=9.2.0,<10"` om ze met pytest uit te voeren.

## Wat staat er in deze map

| Bestand | Rol |
| --- | --- |
| `modern_peer.py` | De gemigreerde server. `MCPServer` uit SDK 2.3.0 levert 2026-07-28 en accepteert nog steeds een `initialize` handshake. |
| `legacy_peer.py` | Een bevroren server voor 2025-11-25. `--discover-error` bepaalt hoe deze antwoordt `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`, of `silent`. |
| `broken_peer.py` | Een peer die nooit antwoordt (`--mode silent`) of niet-JSON schrijft (`--mode garbage`). |
| `auth_error_peer.py` | Een strikte peer voor 2026-07-28 die oproepen weigert met -32010 tenzij `WEATHER_TOKEN=let-me-in` is ingesteld. `--guard-discover` weigert ook de probe. |
| `http_peer.py` | Een lokale Streamable HTTP-peer die de probe beantwoordt met 401, 403 of een lege 400. Alleen voor tests. |
| `frozen_wire.py` | JSON-RPC-helpers uit de standaardbibliotheek voor de bevroren peers. Ze importeren de SDK niet, zodat een upgrade hun bytes niet kan veranderen. |
| `probe_client.py` | De client: een transport dat registraties vastlegt, het fallbackbeleid en `prove_revision`. |
| `observe_learn.py` | Optionele, expliciete `--live` observatie van het openbare Learn-eindpunt: ontdekking of een onafhankelijk geselecteerde legacy-catalogusvermelding, nooit een toolaanroep. |
| `traces/*.jsonl` | Vastgelegde traces van voor, na en de fallback. |
| `test_migration.py` | 25 offline tests, inclusief de interpretatie van gedateerd bewijs op afstand. |

## Uitvoeren

Probeer elke peer. De standaardtime-out voor de probe is 10 seconden, omdat een koude
`MCPServer` een paar seconden nodig kan hebben om te starten.

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

Verwachte uitvoer, in volgorde:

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

De tweede en vierde opdracht eindigen met code 1. Voeg `--trace my-run.jsonl` toe aan
elke opdracht om de JSON Lines-trace te behouden.

Voer uit om de vastgelegde traces opnieuw te schrijven: `python -W error probe_client.py --record-traces`.
De uitvoer is byte voor byte stabiel, dus `git diff traces` blijft leeg tenzij de SDK of een
peer verandert wat er over de wire wordt verzonden.

De optionele [observatie op afstand](../../remote-observations/README.md) zet
de bevroren peers af tegen een gedateerd openbaar eindpunt. Voor de netwerkopdrachten is
`--live`vereist; geen van de onderstaande tests maakt contact met die service.

## Verifiëren

```powershell
python -W error -m unittest -v test_migration
```

Of, als pytest is geïnstalleerd, `python -m pytest -q`. Verwacht
`Ran 25 tests` en `OK`. De
suite duurt ongeveer 20–60 seconden, voornamelijk doordat peerprocessen worden gestart. Elke peer
draait lokaal en heeft dus geen netwerk nodig. Tests die op een stille peer wachten, gebruiken een
time-out van 0,5 seconde die de test meegeeft; er wordt nergens geslapen.

| Test | Wat deze bewijst |
| --- | --- |
| `test_discover_success_runs_modern` | (a) Een `DiscoverResult` selecteert 2026-07-28, en het enige verzoek vóór toolgebruik is `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) Een herkende `-32022` met `data.supported` probeert het eenmaal opnieuw met een wederzijdse versie en verzendt nooit `initialize`. Deze test wordt uitgevoerd tegen de SDK-peer en de strikte peer. |
| `test_no_mutual_version_never_falls_back` | (b) Een `-32022` zonder wederzijdse versie veroorzaakt `NoMutualVersionError`, geen fallback. |
| `test_other_modern_errors_never_fall_back` | `-32020` en `-32021` bewijzen dat de peer modern is, dus ze leiden nooit tot een fallback. |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 en een resultaat dat geen ontdekking is, leiden allemaal tot een fallback; de fallback is dus niet gekoppeld aan één foutcode. |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) Als er binnen de ingestelde time-out geen antwoord komt, volgt een fallback als dat is toegestaan; anders wordt deze geweigerd. |
| `test_dead_peer_fails_within_the_bound` | Een peer die noch op de probe noch op `initialize` antwoordt, loopt binnen de tijdslimiet vast en de trace blijft onbewezen. |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | Een stille downgrade mislukt: een client die 2026-07-28 vereist, veroorzaakt `DowngradeRefusedError`, en `require_modern` veroorzaakt `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` verzendt geen probe. De oude peer voert `tools/call`uit, waarna de SDK het antwoord afwijst en de tracebewaking dit signaleert. |
| `test_permission_error_on_the_probe_never_falls_back` | Een machtigingsfout -32010 op de probe leidt nooit tot `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | Een geweigerde oproep is een fout in het moderne tijdperk, geen reden om te downgraden. Met het token slaagt dezelfde oproep. |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 en 403 op de probe veroorzaken `PermissionDeniedError` zelfs wanneer legacy is toegestaan. |
| `test_http_empty_400_falls_back_only_when_allowed` | Een lege HTTP 400 is bewijs voor legacy, dus er volgt alleen een fallback als dat is toegestaan. |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | Legt uit waarom het beleid van het lab strikter is: SDK 2.3.0 `mode="auto"` downgradet bij een kale 401. |
| `test_structured_content_matches_the_output_schema` | `structuredContent` valideert tegen de aangekondigde `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | Negatief geval. Inhoud die het schema schendt, wordt in beide tijdperken afgewezen. |
| `test_unsupported_feature_is_reported_not_failed` | Een ontbrekende mogelijkheid of tool wordt gemeld als `unsupported` en er wordt niets verzonden. |
| `test_committed_traces_prove_old_and_new` | De vastgelegde traces bewijzen 2025-11-25 (voor), 2026-07-28 (na), en een opzettelijke fallback. |
| `test_fresh_captures_match_the_committed_traces` | Een nieuwe registratie komt overeen met de vastgelegde trace, zodat een stille wijziging aan de wire CI laat mislukken. |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` op een `float` parameter veroorzaakt `InvalidSignature` wanneer je de tool registreert. |
| `test_observer_refuses_legacy_without_sending_initialize` | Een mislukte moderne observatie start nooit stilzwijgend een legacy-handshake. |
| `test_explicit_legacy_observer_lists_without_calling_tools` | Een afzonderlijke legacy-opt-in legt de overeengekomen revisie vast en toont een cataloguspagina zonder tooluitvoering. |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 en 403 blijven fouten en gelden niet als geslaagde compatibiliteitsobservaties. |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | Weglaten van `--live` laat de opdracht mislukken voordat er een netwerkverbinding wordt gemaakt of een uitvoerbestand wordt aangemaakt. |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | De gedateerde Learn-registraties kunnen niet voldoen aan de drempel voor wirebewijs van juli. |

Voer uit om de map te controleren op compileerfouten: `python -m compileall -q .`.

Ga terug naar het [overzicht van de les](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->