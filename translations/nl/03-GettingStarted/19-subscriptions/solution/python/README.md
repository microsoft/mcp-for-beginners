# Abonnementen in Python

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Luister naar wijzigingen in het bord, haal bij elke gebeurtenis opnieuw gegevens op en herstel nadat de server
de stream sluit. Lees het [lesoverzicht](../../README.md) eerst.

## Vereisten en installatie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS//Linux activeer je met `source .venv/bin/activate` in plaats daarvan.
De enige vastgezette versie is MCP SDK 2.3.0.

## Uitvoeren

```powershell
python -W error client.py
```

De client start `server.py` via stdio, doorloopt één levenscyclus van een abonnement
en drukt een JSON-rapport af. Vergelijk dit met de
[verwachte uitvoer](../../README.md#run-the-lab).

## Controleren

```powershell
python -W error -m unittest -v test_subscriptions
```

Verwacht 14 geslaagde tests. De meeste maken rechtstreeks verbinding met een server binnen hetzelfde proces.
De test voor transportverlies voert daarentegen de JSON-RPC-dispatcher van de SDK uit over geheugenstreams, sluit de uitvoer van de server zonder voltooiingsresultaat en opent een
nieuwe verbinding. Er wordt gecontroleerd op
Dit controleert `SubscriptionLost`, opnieuw luisteren, een nieuwe momentopname
na een gemiste wijziging, het niet opnieuw afspelen van gebeurtenissen en de bezorging van nieuwe gebeurtenissen.
De retrytests leiden de server om via `recording_relay` van
`wire_recorder.py`, laat het eerste `add_task` antwoord vallen en probeer opnieuw, met en zonder
een `operation_key`. De test met de gedocumenteerde client voert de stdio-client uit als
subproces met `--record`en controleert vervolgens het vastgelegde spoor.

## Een wiretrace vastleggen

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Als je een stdio-server in welke taal dan ook wilt vastleggen, plaats je de recorder vóór de
opdracht: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Zie [Onderscheid de luisterstream van de aanroepstream](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->