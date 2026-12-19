# Opdagelse er ikke det samme som tillid i Python

> Denne lektion er rettet mod [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validér en lokal registeroversigt, fastlås de værktøjsdefinitioner, som en person har godkendt,
og behold værktøjsoutput som citerede data. Læs [laboratorieoversigten](../../README.md)
først.

## Forudsætninger og opsætning

Brug Python 3.13.17. I denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux skal du aktivere med `source .venv/bin/activate` i stedet. Den eneste
fastlåsning er MCP SDK 2.3.0. Skemakontrollen bruger `jsonschema`, som SDK'et
allerede installerer.

## Kør

```powershell
python -W error client.py
```

Klienten validerer de tre lister i `fixtures`, starter `server.py` via
stdio tre gange og udskriver en JSON-rapport. Sammenlign den med det
[forventede output](../../README.md#run-the-lab).

Det valgfrie modul er Beta. Hver kørsel starter fixturen på en ledig
`127.0.0.1` port og stopper den derefter:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Filer

| Fil | Formål |
| --- | --- |
| `trust_gate.py` | Validering af lister, afstemning af pakker, den oprindelsesbaserede tilladelsesliste, hashing af definitioner, værktøjsgaten og citeret output |
| `server.py` | Fixturen `MCPServer` fixture. Kør den med `--variant trusted` eller `--variant changed` via stdio. For det valgfrie modul `loopback_http` serverer den på `127.0.0.1` med et AI Catalog og et Server Card. |
| `client.py` | Gennemgang af tre kørsler |
| `server_card.py` | Hentning og validering af Beta-modulets kort samt sammenligning med `server/discover` |
| `server_card_elective.py` | Kører Beta-modulet for én kortvariant |
| `skill_gate.py` | Skills-modulets gate på værtsiden: manifestkontroller, oprindelsesbundne godkendelser, dovne verificerede læsninger og `allowed-tools` tildelinger |
| `fixtures/skills.json` | Tre optagede `skills/list` øjebliksbilleder: betroet, en tilføjet fil og en ændret beskrivelse |
| `test_discover_vs_trust.py` | De 37 offline-tests |
| `fixtures/` | En gyldig liste, en ugyldig liste, en liste med forkert navneområde og lokale pakkemetadata med dens `mcp-name` markør |
| `schema/` | De fastlåste register- og Server Card-skemaer, deres licenser samt [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) med URL'er, commits og SHA-256-hashes |

## Verificér

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Forvent 37 beståede tests. Du kan også køre dem med
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testene bruger intet netværk ud over `127.0.0.1` og ingen legitimationsoplysninger, og fixturen
skriver aldrig noget nogen steder. De fleste opretter forbindelse til en server i processen. Testene for det valgfrie modul
starter HTTP-fixturen på en ledig loopback-port, og testene af det dokumenterede script
kører `client.py` og `server_card_elective.py` som underprocesser med
advarsler behandlet som fejl.

| Testklasse | Hvad den beviser |
| --- | --- |
| `ListingTests` | Den gyldige liste består. Den ugyldige liste består ikke det fastlåste skema, og listen med forkert navneområde fejler på navneområde og ejerskab. Lignende navneområder, uoverensstemmelser i pakker, forkerte npm- eller OCI-markører, versionsintervaller og ændrede skemabyte afvises. |
| `DiscoveryIsNotPermissionTests` | Et opdaget værktøj kan ikke kaldes, før det er på tilladelseslisten. `readOnlyHint` giver ikke godkendelse. Godkendelsen følger den konfigurerede oprindelse, ikke `serverInfo`. |
| `ToolPoisoningTests` | En uændret definition består. En ændret beskrivelse, et nyt værktøj eller en ændring af kun en annotering blokeres, indtil en person godkender den. Ændret output og injiceret tekst forbliver citerede data med deres oprindelse. |
| `ServerCardElectiveTests` | Beta-modulet: Et nøjagtigt kort stemmer overens med `server/discover` og giver ingen tilladelser, mens et kort med afvigelser taber til `server/discover`, et ugyldigt kort består ikke skemakontrollen, almindelig HTTP uden for loopback afvises, og en katalogpost skal indeholde præcis én af `url` eller `data`. |
| `DocumentedScriptsTests` | Begge scripts kører med `-W error`, skriver intet til stderr og udskriver de vigtigste resultater. |

Vend tilbage til [laboratorieoversigten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->