# Taken in Python

Deze les richt zich op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Schakel de `io.modelcontextprotocol/tasks` extensie in, sla een taakhandle op,
start opnieuw op en vraag de status van dezelfde handle op totdat het resultaat beschikbaar is. Lees eerst het
[overzicht van de les](../../README.md) eerst.

## Vereisten en installatie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS//Linux activeer je met `source .venv/bin/activate` in plaats daarvan.
De enige afhankelijkheid met een vastgezette versie is MCP SDK 2.3.0. SQLite wordt meegeleverd met Python.

## Bestanden

| Bestand | Wat het doet |
| --- | --- |
| `server.py` | De rapportserver. `TasksExtension` biedt het Tasks-wirecontract en slaat taken op in SQLite. |
| `client.py` | De Tasks-modellen, `TaskClient`, `TasksClientExtension`, en een stdio-demo die halverwege een taak opnieuw opstart. |
| `wire_trace.py` | Voert de server uit via Streamable HTTP in het geheugen, met twee demo-aanroepers, en legt het wireverkeer vast. |
| `fixtures/wire-trace-2026-07-28.json` | De vastgelegde wiretrace. |
| `test_tasks.py` | 21 tests, één voor elk gedrag in de [les](../../README.md#verify-the-behavior). |

## Uitvoeren

```powershell
python -W error client.py
```

De client start `server.py` drie keer via stdio. Elk serverproces
deelt één SQLite-bestand, zodat het derde proces een taak kan hervatten die het tweede
heeft aangemaakt. De client drukt een JSON-rapport af. Vergelijk dit met de
[verwachte uitvoer](../../README.md#run-the-lab).

De client verwijdert zijn statusmap (`.task-state`) wanneer deze afsluit. Als je
`tasks.db` en `handle.json` wilt behouden zodat je ze kunt inspecteren, voer je
`python -W error client.py --keep-state`.

## Controleer de wiretrace

```powershell
python -W error wire_trace.py --check
```

Verwacht een regel die begint met `Checked 8 exchanges` en eindigt op
`every request sent 2026-07-28.` De controle bevestigt ook dat elk
`tasks/*` verzoek zijn taak-ID meegaf in de `Mcp-Name` header.

De fixture legt de eigen clientnaam en -versie van de SDK vast. Nadat je een upgrade hebt uitgevoerd
van de SDK, genereer je deze opnieuw met `python -W error wire_trace.py` en controleer je de
diff voordat je deze commit.

## Verifiëren

```powershell
python -W error -m unittest -v test_tasks
```

Verwacht 21 geslaagde tests. De meeste draaien tegen een Streamable HTTP-server in het geheugen
met een gesimuleerde klok, dus er wordt nergens gewacht en er luistert niets op een poort. De
herstarttest sluit één server en client af en start vervolgens een nieuwe server en client
met hetzelfde SQLite-bestand. De test van de gedocumenteerde client wordt uitgevoerd `client.py` als een
subproces.

Je kunt dezelfde tests ook uitvoeren met pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Verwacht `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->