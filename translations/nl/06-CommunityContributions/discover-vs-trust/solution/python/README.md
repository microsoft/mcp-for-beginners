# Ontdekken is niet hetzelfde als vertrouwen in Python

> Deze les richt zich op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valideer een lokale registervermelding, leg de tooldefinities vast die iemand heeft goedgekeurd,
en houd tooluitvoer als geciteerde gegevens. Lees eerst het [laboverzicht](../../README.md)
door.

## Vereisten en configuratie

Gebruik Python 3.13.17. In deze map:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS/Linux activeer je met `source .venv/bin/activate` in plaats daarvan. De enige
vastlegging is MCP SDK 2.3.0. De schemacontrole gebruikt `jsonschema`, die de SDK
al installeert.

## Voer uit

```powershell
python -W error client.py
```

De client valideert de drie vermeldingen in `fixtures`, start `server.py` via
stdio drie keer en drukt een JSON-rapport af. Vergelijk het met de
[verwachte uitvoer](../../README.md#run-the-lab).

De keuzeoptie is Beta en optioneel. Elke uitvoering start de fixture op een vrije
`127.0.0.1` poort en stopt deze daarna:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Bestanden

| Bestand | Doel |
| --- | --- |
| `trust_gate.py` | Validatie van vermeldingen, afstemming van pakketten, de allowlist op basis van de oorsprong, het hashen van definities, de toolcontrole en geciteerde uitvoer |
| `server.py` | De `MCPServer` fixture. Voer deze uit met `--variant trusted` of `--variant changed` via stdio. Voor de keuzeoptie `loopback_http` wordt deze beschikbaar gesteld op `127.0.0.1` met een AI Catalog en een Server Card. |
| `client.py` | De walkthrough met drie uitvoeringen |
| `server_card.py` | Het ophalen en valideren van de kaart voor de Beta-keuzeoptie, en de vergelijking met `server/discover` |
| `server_card_elective.py` | Voert de keuzeoptie uit voor één kaartvariant |
| `skill_gate.py` | De controle aan de hostzijde voor de Skills-keuzeoptie: manifestcontroles, aan de oorsprong gebonden goedkeuringen, lazy geverifieerde leesbewerkingen en `allowed-tools` toekenningen |
| `fixtures/skills.json` | Drie vastgelegde `skills/list` momentopnamen: vertrouwd, met een toegevoegd bestand en met een gewijzigde beschrijving |
| `test_discover_vs_trust.py` | De 37 offline tests |
| `fixtures/` | Een geldige vermelding, een ongeldige vermelding, een vermelding met een verkeerde namespace en lokale pakketmetadata met de bijbehorende `mcp-name` markering |
| `schema/` | De vastgelegde schema's voor het register en de Server Card, hun licenties en [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) met URL's, commits en SHA-256-hashes |

## Verifiëren

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Verwacht 37 geslaagde tests. Je kunt ze ook uitvoeren met
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

De tests gebruiken geen netwerk behalve `127.0.0.1` en geen inloggegevens, en de fixture
schrijft nergens naartoe. De meeste tests maken verbinding met een server in hetzelfde proces. De keuzeoptie
tests starten de HTTP-fixture op een vrije loopbackpoort, en de tests voor de gedocumenteerde scripts voeren
en `client.py` uit `server_card_elective.py` als subprocessen, met
waarschuwingen behandeld als fouten.

| Testklasse | Wat deze aantoont |
| --- | --- |
| `ListingTests` | De geldige vermelding slaagt. De ongeldige vermelding voldoet niet aan het vastgelegde schema en de vermelding met de verkeerde namespace faalt op namespace en eigenaarschap. Op gelijkende namespaces, niet-overeenkomende pakketten, verkeerde npm- of OCI-markeringen, versiebereiken en gewijzigde schema-bytes wordt de uitvoering geweigerd. |
| `DiscoveryIsNotPermissionTests` | Een ontdekt tool kan pas worden aangeroepen als het op de allowlist staat. `readOnlyHint` verleent geen goedkeuring. Goedkeuring volgt de geconfigureerde oorsprong, niet `serverInfo`. |
| `ToolPoisoningTests` | Een ongewijzigde definitie slaagt. Een gewijzigde beschrijving, een nieuw tool of een wijziging die alleen annotaties betreft, wordt geblokkeerd totdat iemand deze goedkeurt. Gewijzigde uitvoer en geïnjecteerde tekst blijven geciteerde gegevens met hun oorsprong. |
| `ServerCardElectiveTests` | Beta-keuzeoptie: een correcte kaart komt overeen met `server/discover` en verleent niets; een afwijkende kaart verliest van `server/discover`, een ongeldige kaart voldoet niet aan het schema, gewone HTTP buiten loopback wordt geweigerd en een catalogusvermelding vereist precies één van `url` of `data`. |
| `DocumentedScriptsTests` | Beide scripts worden uitgevoerd met `-W error`, schrijven niets naar stderr en drukken de belangrijkste resultaten af. |

Keer terug naar het [laboverzicht](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->